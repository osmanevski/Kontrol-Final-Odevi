"""Tek eklemli temas reaksiyonlu robot kol — ikinci tur çekirdeği.

Birinci turun modeli (model.py) ve PID'si serbest hareket modu olarak aynen kalır. Bu dosya
şunları ekler:

1. Duvar (engel) modeli: θ > θ_w iken kola sert yay-sönümleyici momenti
       τ_e = max(0, k_e (θ − θ_w) + b_e θ̇)         (tek yönlü: duvar iter, çekmez)
2. Kuvvet sensörsüz temas algılama: momentum tabanlı bozucu moment gözlemcisi
       r = K_O [ ∫ (τ_m − b̂ ω − r) dt − Ĵ ω ]        →   ṙ = K_O (τ_e − r)  (model doğruysa)
   τ_m = N K i  (ölçülen motor akımından motor momenti, kol miline indirgenmiş).
   |r| eşiği en az t_min süre aşarsa "temas" kararı verilir.
3. Tepki: empedans modu. Temas anındaki açı θ_c etrafında sanal yay-sönümleyici
       τ_kom = sat_{τ_lim}( K_d (θ_eq − θ) − B_d ω + τ_0 e^{−(t−t_s)/T_b} ),  θ_eq = θ_c + Δ
   ve gerilim Va = R τ_kom / (N K). Geçiş pürüzsüz (bumpless): girişte τ_0 ofseti, çıkışta
   PID integrali yeniden kurulur.
4. Doğrusal analiz (temasta, empedans modu): transfer fonksiyonu, Routh, kök-yer, ayrık
   zamanlı kesin kararlılık sınırı.

Kol miline indirgenmiş büyüklükler (hepsi model.py parametrelerinden):
    J_a = J_eq N²,   b_a = b N²,   b_emk = K² N² / R  (zıt EMK'nın getirdiği elektriksel sönüm)
    J_a θ̈ = N K i − b_a θ̇ − τ_e ,   i = (Va − K N θ̇)/R   (L ≈ 0, birinci turda gösterildi)

Denetleyici sayısaldır: örnekleme periyodu Ts (varsayılan 1 ms), hesaplanan komut bir sonraki
örnekte uygulanır (bir örnek hesap gecikmesi). Fiziksel kısım RK4 ile dt = 0.1 ms adımla
çözülür. Bu gecikme, aşağıdaki kararlılık analizinin asıl konusudur.
"""
from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np

from model import Parametreler, PID


# ---------------------------------------------------------------- parametre kümeleri
@dataclass
class Duvar:
    acik: bool = True
    aci_deg: float = 30.0      # θ_w
    k_e: float = 300.0         # [N·m/rad] kol milinde; uçta (l = 0.2 m) k_e / l² = 7.5 kN/m
    b_e: float = 0.5           # [N·m·s/rad]
    t_kalk: float = math.inf   # duvar bu anda kaldırılır (temasın bitişini denemek için)

    def moment(self, th: float, w: float, t: float) -> float:
        if not self.acik or t >= self.t_kalk:
            return 0.0
        d = th - math.radians(self.aci_deg)
        if d <= 0.0:
            return 0.0
        return max(0.0, self.k_e * d + self.b_e * w)


@dataclass
class Gozlemci:
    K_O: float = 150.0         # gözlemci bant genişliği [rad/s]
    esik: float = 0.8          # algılama eşiği [N·m]
    t_min: float = 0.004       # eşik en az bu kadar aşılmalı [s]
    J_hata: float = 0.10       # gözlemcinin kullandığı Ĵ = (1 + J_hata) J_gerçek  (model hatası)
    sigma_i: float = 0.02      # akım ölçüm gürültüsü (std) [A]
    sigma_w: float = 0.02      # kol hızı ölçüm gürültüsü (std) [rad/s]
    tohum: int = 1             # gürültü üreteci tohumu (tekrarlanabilirlik)


@dataclass
class Empedans:
    algila: bool = True        # False → saf PID (algılama ve tepki yok)
    K_d: float = 5.0           # sanal yay [N·m/rad]
    B_d: float = 1.0           # sanal sönüm [N·m·s/rad]
    tau_lim: float = 1.0       # moment sınırı [N·m]  (≤ 0 → sınırsız)
    itme_deg: float = 5.0      # Δ: denge noktası temas açısının bu kadar ötesinde [°]
    puruzsuz: bool = True      # pürüzsüz geçiş: girişte τ_0 ofseti, dönüşte integrali yeniden kur
    T_b: float = 0.01          # τ_0 ofsetinin sönüm zaman sabiti [s]
    geri_don: bool = True      # temas bitince konum moduna dön
    esik_birak_oran: float = 0.4   # |r| < oran·esik süre boyunca → temas bitti
    t_bekle: float = 0.10      # empedans modunda en az bu kadar kal [s]


def kol_esdegeri(p: Parametreler) -> dict:
    """Kol miline indirgenmiş eylemsizlik ve sönümler."""
    J_a = p.J_eq * p.N ** 2
    b_a = p.b * p.N ** 2
    b_emk = p.K ** 2 * p.N ** 2 / p.R
    return {"J_a": J_a, "b_a": b_a, "b_emk": b_emk,
            "tau_durma_V": p.N * p.K * p.V_max / p.R}   # Vmax'ta duran motorun momenti


# ---------------------------------------------------------------- doğrusal olmayan benzetim
def _referans(ref, t: float) -> float:
    """ref: sayı (derece, t=0'da basamak) ya da [(t_i, derece_i), ...] parça parça sabit."""
    if isinstance(ref, (int, float)):
        return math.radians(ref)
    v = ref[0][1]
    for ti, di in ref:
        if t >= ti:
            v = di
    return math.radians(v)


def benzet_temas(p: Parametreler, c: PID, duvar: Duvar, goz: Gozlemci, emp: Empedans, *,
                 ref=45.0, t_son: float = 1.5, Ts: float = 1e-3, dt: float = 1e-4,
                 gecikme: int = 1, gurultu: bool = True, bas_mod: str = "konum",
                 theta0_deg: float = 0.0, theta_eq_deg: float | None = None,
                 dis_moment=None) -> dict:
    """Konum (PID) ↔ empedans anahtarlamalı, gözlemcili, örneklemeli benzetim.

    Fiziksel kısım RK4 (dt), denetleyici + gözlemci her Ts'de bir. gecikme = 1: komut bir
    sonraki örnekte uygulanır. bas_mod="empedans": benzetim doğrudan empedans modunda,
    θ_eq = theta_eq_deg ile başlar (doğrusal çapraz kontrol için; algılama kapalı).
    dis_moment(t): duvardan başka dış moment (ör. birinci turdaki itme), isteğe bağlı.
    """
    J_a = p.J_eq * p.N ** 2
    b_a = p.b * p.N ** 2
    NK, R, KN = p.N * p.K, p.R, p.K * p.N
    Jh = (1.0 + goz.J_hata) * J_a              # gözlemcinin bildiği eylemsizlik
    bh = b_a
    rng = np.random.default_rng(goz.tohum)
    n_alt = int(round(Ts / dt))
    n_ornek = int(round(t_son / Ts))
    n = n_ornek * n_alt + 1

    t_arr = np.zeros(n); th_arr = np.zeros(n); w_arr = np.zeros(n); te_arr = np.zeros(n)
    va_arr = np.zeros(n); i_arr = np.zeros(n)
    tk_arr = np.zeros(n_ornek); r_arr = np.zeros(n_ornek); mod_arr = np.zeros(n_ornek, dtype=int)
    ref_arr = np.zeros(n_ornek); tkom_arr = np.full(n_ornek, np.nan)

    th, w = math.radians(theta0_deg), 0.0
    z = 0.0                    # PID integrali
    I_g = Jh * w               # gözlemci integrali (r(0) = 0)
    r_g = 0.0
    mod = 1 if bas_mod == "empedans" else 0
    th_eq = math.radians(theta_eq_deg) if theta_eq_deg is not None else th
    t_s = 0.0; tau0 = 0.0
    sayac = 0; sayac_b = 0
    va_uygula = 0.0            # bu aralıkta uygulanan gerilim
    va_bekleyen = 0.0          # bir sonraki aralıkta uygulanacak (gecikme)
    va_son = 0.0               # en son hesaplanan komut
    olaylar = []               # (t, "temas algılandı"/"temas bitti")
    n_min = max(1, int(math.ceil(goz.t_min / Ts - 1e-9)))
    lim = emp.tau_lim if emp.tau_lim > 0 else math.inf

    def turev(ti, x_th, x_w, va):
        i = (va - KN * x_w) / R
        tau_e = duvar.moment(x_th, x_w, ti)
        tau_d = dis_moment(ti) if dis_moment else 0.0
        return x_w, (NK * i - b_a * x_w - tau_e - tau_d) / J_a

    j = 0
    for k in range(n_ornek):
        tk = k * Ts
        r_ref = _referans(ref, tk)
        # ---- ölçümler (örnek anında)
        th_m = th
        w_m = w + (rng.normal(0.0, goz.sigma_w) if gurultu else 0.0)
        i_m = (va_uygula - KN * w) / R + (rng.normal(0.0, goz.sigma_i) if gurultu else 0.0)
        # ---- momentum gözlemcisi (ileri Euler, Ts)
        tau_m = NK * i_m
        r_g = goz.K_O * (I_g - Jh * w_m)
        I_g += Ts * (tau_m - bh * w_m - r_g)
        # ---- algılama / bırakma mantığı
        if emp.algila and mod == 0:
            sayac = sayac + 1 if abs(r_g) > goz.esik else 0
            if sayac >= n_min:
                mod = 1; t_s = tk; sayac = 0; sayac_b = 0
                th_eq = th_m + math.copysign(math.radians(emp.itme_deg), r_g)
                tau_ham = emp.K_d * (th_eq - th_m) - emp.B_d * w_m
                tau0 = (va_son * NK / R - tau_ham) if emp.puruzsuz else 0.0
                olaylar.append((tk, "temas algılandı"))
        elif emp.algila and mod == 1 and emp.geri_don and tk - t_s >= emp.t_bekle:
            sayac_b = sayac_b + 1 if abs(r_g) < emp.esik_birak_oran * goz.esik else 0
            if sayac_b >= n_min:
                mod = 0; sayac = 0; sayac_b = 0
                # pürüzsüz dönüş: integrali, PID çıkışı son komuta eşit olacak biçimde kur
                # (puruzsuz=False: integral temas öncesindeki donmuş değeriyle devam eder)
                if c.Ki > 0 and emp.puruzsuz:
                    z = (va_son - c.Kp * (c.beta * r_ref - th_m) + c.Kd * w_m) / c.Ki
                olaylar.append((tk, "temas bitti"))
        # ---- denetim yasası
        if mod == 0:
            e = r_ref - th_m
            u_id = c.Kp * (c.beta * r_ref - th_m) + c.Ki * z - c.Kd * w_m
            va = min(max(u_id, -p.V_max), p.V_max)
            if not (c.anti_windup and abs(u_id) > p.V_max and math.copysign(1, e) == math.copysign(1, u_id)):
                z += Ts * e
            tkom_arr[k] = va * NK / R
        else:
            tau = emp.K_d * (th_eq - th_m) - emp.B_d * w_m + tau0 * math.exp(-(tk - t_s) / emp.T_b)
            tau = min(max(tau, -lim), lim)
            tkom_arr[k] = tau
            va = min(max(R * tau / NK, -p.V_max), p.V_max)
        va_son = va
        if gecikme:
            va_uygula, va_bekleyen = va_bekleyen, va
        else:
            va_uygula = va
        tk_arr[k], r_arr[k], mod_arr[k], ref_arr[k] = tk, r_g, mod, math.degrees(r_ref)
        # ---- fiziksel kısım: Ts boyunca RK4 (Va sabit)
        for _ in range(n_alt):
            ti = tk + (_ * dt)
            t_arr[j], th_arr[j], w_arr[j] = ti, th, w
            te_arr[j] = duvar.moment(th, w, ti)
            va_arr[j] = va_uygula
            i_arr[j] = (va_uygula - KN * w) / R
            j += 1
            k1t, k1w = turev(ti, th, w, va_uygula)
            k2t, k2w = turev(ti + dt / 2, th + dt / 2 * k1t, w + dt / 2 * k1w, va_uygula)
            k3t, k3w = turev(ti + dt / 2, th + dt / 2 * k2t, w + dt / 2 * k2w, va_uygula)
            k4t, k4w = turev(ti + dt, th + dt * k3t, w + dt * k3w, va_uygula)
            th += dt / 6 * (k1t + 2 * k2t + 2 * k3t + k4t)
            w += dt / 6 * (k1w + 2 * k2w + 2 * k3w + k4w)
    tson = n_ornek * Ts
    t_arr[j], th_arr[j], w_arr[j] = tson, th, w
    te_arr[j] = duvar.moment(th, w, tson); va_arr[j] = va_uygula
    i_arr[j] = (va_uygula - KN * w) / R

    return {"t": t_arr, "theta_deg": np.rad2deg(th_arr), "w": w_arr, "tau_e": te_arr,
            "u": va_arr, "i": i_arr, "tk": tk_arr, "r_hat": r_arr, "mod": mod_arr,
            "ref_deg": ref_arr, "tau_kom": tkom_arr, "olaylar": olaylar, "Ts": Ts}


def temas_olcutleri(s: dict, duvar: Duvar) -> dict:
    """Algılama gecikmesi, tepe ve kalıcı temas momenti, yanlış alarm."""
    t, te = s["t"], s["tau_e"]
    temas_var = te > 0
    t_temas = float(t[np.argmax(temas_var)]) if np.any(temas_var) else math.nan
    algi = [o[0] for o in s["olaylar"] if o[1] == "temas algılandı"]
    t_algi = algi[0] if algi else math.nan
    son = t >= t[-1] - 0.1                       # son 0.1 s
    sonuc = {
        "t_temas_s": t_temas,
        "t_algilama_s": t_algi,
        "algilama_gecikmesi_ms": (t_algi - t_temas) * 1e3 if np.isfinite(t_temas) and np.isfinite(t_algi) else math.nan,
        "tepe_temas_Nm": float(np.max(te)),
        "kalici_temas_Nm": float(np.mean(te[son])),
        "tepe_r_hat_Nm": float(np.max(np.abs(s["r_hat"]))),
        "yanlis_alarm": bool(algi and (not np.isfinite(t_temas) or t_algi < t_temas)),
        "algilama_sayisi": len(algi),
        "max_gerilim_V": float(np.max(np.abs(s["u"]))),
        "max_akim_A": float(np.max(np.abs(s["i"]))),
        "max_aci_deg": float(np.max(s["theta_deg"])),
    }
    if np.isfinite(t_algi):
        m = t >= t_algi
        sonuc["algilama_sonrasi_tepe_Nm"] = float(np.max(te[m]))
        m2 = (t >= t_temas) & (t < t_algi) if np.isfinite(t_temas) else m & False
        sonuc["algilamaya_kadar_tepe_Nm"] = float(np.max(te[m2])) if np.any(m2) else 0.0
    return sonuc


# ---------------------------------------------------------------- doğrusal analiz (temasta, empedans modu)
def empedans_katsayilari(p: Parametreler, duvar: Duvar, emp: Empedans, T: float) -> dict:
    """Temasta, empedans modunda karakteristik polinom (gecikme e^{-sT} ≈ 1. derece Padé).

    Kol (δ = θ − θ_w):  J_a δ̈ + b_t δ̇ + k_e δ = (K_d (δ_eq − δ) − B_d δ̇) e^{−sT}
    b_t = b_a + b_emk + b_e   (fiziksel sönümler: gecikmesiz)
    Padé: e^{−sT} ≈ (1 − sT/2)/(1 + sT/2)  →
        a3 s³ + a2 s² + a1 s + a0 = 0
        a3 = J_a T/2
        a2 = J_a + (b_t − B_d) T/2
        a1 = b_t + B_d + (k_e − K_d) T/2
        a0 = k_e + K_d
    T = 0 (gecikme yok) → J_a s² + (b_t + B_d) s + (k_e + K_d): her pozitif değerde kararlı.
    """
    e = kol_esdegeri(p)
    J, bt = e["J_a"], e["b_a"] + e["b_emk"] + duvar.b_e
    a3 = J * T / 2
    a2 = J + (bt - emp.B_d) * T / 2
    a1 = bt + emp.B_d + (duvar.k_e - emp.K_d) * T / 2
    a0 = duvar.k_e + emp.K_d
    return {"J_a": J, "b_t": bt, "a3": a3, "a2": a2, "a1": a1, "a0": a0, "T": T}


def routh_empedans(p: Parametreler, duvar: Duvar, emp: Empedans, T: float) -> dict:
    """Routh tablosu ve kapalı biçimli sınırlar (Padé modeliyle).

    s³ | a3  a1
    s² | a2  a0
    s¹ | (a2 a1 − a3 a0)/a2
    s⁰ | a0
    Kararlılık: a2 > 0, a0 > 0, a2 a1 − a3 a0 > 0 (ve a1 > 0, bunlardan çıkar).
      a2 > 0              →  B_d < b_t + 2 J_a / T
      a2 a1 − a3 a0 > 0   →  K_d < [a2 (b_t + B_d + k_e T/2) − a3 k_e] / (a2 T/2 + a3)
                          →  k_e'nin katsayısı (a2 T/2 − a3) = (b_t − B_d) T²/4:
                             B_d > b_t ise k_e < [a2 (b_t + B_d − K_d T/2) − a3 K_d] / ((B_d − b_t) T²/4)
                             B_d ≤ b_t ise bu modelde k_e sınırı yok.
    """
    k = empedans_katsayilari(p, duvar, emp, T)
    a3, a2, a1, a0, J, bt = k["a3"], k["a2"], k["a1"], k["a0"], k["J_a"], k["b_t"]
    s1 = (a2 * a1 - a3 * a0) / a2 if a2 != 0 else math.nan
    ilk_sutun = [a3, a2, s1, a0]
    kararli = all(v > 0 for v in ilk_sutun)
    Kd_max = (a2 * (bt + emp.B_d + duvar.k_e * T / 2) - a3 * duvar.k_e) / (a2 * T / 2 + a3)
    Bd_max = bt + 2 * J / T
    if emp.B_d > bt:
        ke_max = (a2 * (bt + emp.B_d - emp.K_d * T / 2) - a3 * emp.K_d) / ((emp.B_d - bt) * T ** 2 / 4)
    else:
        ke_max = math.inf
    return {**k, "ilk_sutun": ilk_sutun, "kararli": kararli,
            "Kd_max": Kd_max, "Bd_max_a2": Bd_max, "ke_max": ke_max}


def empedans_tf(p: Parametreler, duvar: Duvar, emp: Empedans, T: float):
    """δ_eq → δ ve δ_eq → τ_e transfer fonksiyonları (python-control, Padé gecikmeli)."""
    import control as ct
    e = kol_esdegeri(p)
    J, bt = e["J_a"], e["b_a"] + e["b_emk"] + duvar.b_e
    s = ct.tf("s")
    D = (1 - s * T / 2) / (1 + s * T / 2) if T > 0 else ct.tf([1], [1])
    Pl = 1 / (J * s ** 2 + bt * s + duvar.k_e)                   # kol + duvar
    T_d = ct.minreal(emp.K_d * D * Pl / (1 + (emp.K_d + emp.B_d * s) * D * Pl), verbose=False)
    T_tau = ct.minreal((duvar.k_e + duvar.b_e * s) * T_d, verbose=False)
    return T_d, T_tau


def expm_np(M: np.ndarray) -> np.ndarray:
    """Matris üsteli, yalnız numpy ile (ölçekle-kare al + Taylor). Arayüz scipy istemesin diye.
    analiz_temas.py bunu scipy.linalg.expm ile karşılaştırır."""
    nrm = np.max(np.sum(np.abs(M), axis=1))
    s = max(0, int(math.ceil(math.log2(nrm))) + 1) if nrm > 0 else 0
    A = M / (2 ** s)
    E = np.eye(M.shape[0]); terim = np.eye(M.shape[0])
    for k in range(1, 25):
        terim = terim @ A / k
        E = E + terim
    for _ in range(s):
        E = E @ E
    return E


def ayrik_model(p: Parametreler, duvar: Duvar, emp: Empedans, Ts: float, gecikme: int = 1):
    """Örneklemeli kesin model: ZOH'lu kol + bir örnek hesap gecikmesi.

    Durum z_k = [δ_k, ω_k, c_{k−1}] (c: bir önceki örnekte hesaplanmış moment komutu).
    Döner: (Ad, Bd, C_delta, C_tau) — giriş δ_eq.
    Benzetimdeki gerilim → moment dönüşümünde zıt EMK sönümü fiziksel kısımda kalır (b_emk).
    """
    e = kol_esdegeri(p)
    J, bt = e["J_a"], e["b_a"] + e["b_emk"] + duvar.b_e
    A = np.array([[0.0, 1.0], [-duvar.k_e / J, -bt / J]])
    B = np.array([[0.0], [1.0 / J]])
    M = np.zeros((3, 3)); M[:2, :2] = A; M[:2, 2:] = B
    E = expm_np(M * Ts)
    Phi, Gam = E[:2, :2], E[:2, 2:]
    Kfb = np.array([[emp.K_d, emp.B_d]])
    if gecikme:
        Ad = np.zeros((3, 3)); Ad[:2, :2] = Phi; Ad[:2, 2:] = Gam; Ad[2:, :2] = -Kfb
        Bd = np.array([[0.0], [0.0], [emp.K_d]])
        C_delta = np.array([[1.0, 0.0, 0.0]])
        C_tau = np.array([[duvar.k_e, duvar.b_e, 0.0]])
    else:
        Ad = Phi - Gam @ Kfb
        Bd = Gam * emp.K_d
        C_delta = np.array([[1.0, 0.0]])
        C_tau = np.array([[duvar.k_e, duvar.b_e]])
    return Ad, Bd, C_delta, C_tau


def ayrik_spektral_yaricap(p, duvar, emp, Ts, gecikme=1) -> float:
    Ad, *_ = ayrik_model(p, duvar, emp, Ts, gecikme)
    return float(np.max(np.abs(np.linalg.eigvals(Ad))))


def kararlilik_siniri(fonk, a: float, b: float, n_iter: int = 80) -> float:
    """fonk(x) < 1 kararlı varsayımıyla [a, b] arasında |z|max = 1 noktasını ikiye bölmeyle bul.
    a kararlı, b kararsız olmalı; değilse nan."""
    fa, fb = fonk(a) - 1.0, fonk(b) - 1.0
    if not (fa < 0 < fb):
        return math.nan
    for _ in range(n_iter):
        m = math.sqrt(a * b) if a > 0 else 0.5 * (a + b)
        if fonk(m) - 1.0 < 0:
            a = m
        else:
            b = m
    return 0.5 * (a + b)
