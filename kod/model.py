"""Tek eklemli robot kol — DC motor konum kontrolü: model ve simülasyon çekirdeği.

Bu dosya hem analiz betiğinin (analiz.py) hem de arayüzün (arayuz.py) kullandığı
ortak çekirdektir. Hesap burada bir kez yazılır; arayüz yalnız parametre değiştirir.

Model kaynağı
-------------
Motor parametreleri: University of Michigan / Carnegie Mellon "Control Tutorials for
MATLAB & Simulink" (CTMS), "DC Motor Position: System Modeling" sayfası. Sayfa bu
değerlerin Carnegie Mellon lisans kontrol laboratuvarındaki gerçek bir motordan
deneyle çıkarıldığını yazar. (Arşiv kopyası 23 Oca 2025:
https://web.archive.org/web/20250123112931/https://ctms.engin.umich.edu/CTMS/index.php?example=MotorPosition&section=SystemModeling)

Dişli oranı N, kol kütlesi/boyu ve ±12 V besleme SINIR olarak BİZİM varsayımımızdır;
raporda öyle yazılmalı.

Denklemler (derste 6 Kas vizesinde çıkan armatür kontrollü DC motorun aynısı):
    Va = R i + L di/dt + Kb wm               (Kirchhoff)
    Jeq dwm/dt = Kt i - b wm - tau_d / N     (Newton, yük motor miline indirgenmiş)
    Jeq = Jm + J_kol / N^2                   (dişliden geçen eylemsizlik N^2 ile bölünür)
    theta_kol = theta_m / N
=> Theta_kol(s)/Va(s) = (Kt/N) / ( s [ (Jeq s + b)(L s + R) + Kt Kb ] )
"""
from __future__ import annotations

from dataclasses import dataclass, asdict

import numpy as np


@dataclass
class Parametreler:
    # --- Motor (CTMS, gerçek motordan ölçülmüş) ---
    J_m: float = 3.2284e-6   # rotor eylemsizliği [kg m^2]
    b: float = 3.5077e-6     # viskoz sürtünme [N m s]
    K: float = 0.0274        # Kt = Kb (SI birimlerinde eşit) [N m/A] = [V s/rad]
    R: float = 4.0           # armatür direnci [ohm]
    L: float = 2.75e-6       # armatür endüktansı [H]
    # --- Varsayımlar (bizim seçimimiz, sınırlar) ---
    N: float = 50.0          # dişli oranı (motor N tur → kol 1 tur)
    m_kol: float = 0.10      # kol kütlesi [kg] (ince çubuk)
    l_kol: float = 0.20      # kol boyu [m]
    V_max: float = 12.0      # sürücü gerilim sınırı [V]
    # Kol YATAY düzlemde döner (SCARA gibi): yerçekimi momenti yok.

    @property
    def J_kol(self) -> float:
        """Ucundan dönen ince çubuk: J = m l^2 / 3."""
        return self.m_kol * self.l_kol ** 2 / 3.0

    @property
    def J_eq(self) -> float:
        return self.J_m + self.J_kol / self.N ** 2

    def sozluk(self) -> dict:
        d = asdict(self)
        d.update(J_kol=self.J_kol, J_eq=self.J_eq)
        return d


@dataclass
class PID:
    Kp: float = 28.6
    Ki: float = 220.0
    Kd: float = 0.033
    # Referans ağırlığı beta: u = Kp (beta r − y) + Ki ∫(r − y) dt − Kd dy/dt
    #   beta = 1 → klasik PID'nin oransal kısmı;  beta = 0 → "I-PD" (referans yalnız integralden girer).
    # Türev her durumda ÖLÇÜMDEN alınır: basamakta "türev tekmesi" (sonsuz gerilim darbesi) olmaz.
    beta: float = 1.0
    anti_windup: bool = True


# ---------------------------------------------------------------- doğrusal model
def payda_motor(p: Parametreler) -> np.ndarray:
    """(Jeq s + b)(L s + R) + K^2  →  s^2, s^1, s^0 katsayıları."""
    a2 = p.J_eq * p.L
    a1 = p.J_eq * p.R + p.b * p.L
    a0 = p.b * p.R + p.K ** 2
    return np.array([a2, a1, a0])


def acik_cevrim_tf(p: Parametreler):
    """G(s) = Theta_kol / Va  (3. mertebe, tam model)."""
    import control as ct
    pay = [p.K / p.N]
    payda = np.append(payda_motor(p), 0.0)  # × s
    return ct.tf(pay, payda)


def indirgenmis_tf(p: Parametreler):
    """L ≈ 0 (elektriksel zaman sabiti L/R ≪ mekanik): G ≈ a / (s (s + pm))."""
    import control as ct
    a = p.K / p.N / (p.R * p.J_eq)
    pm = (p.R * p.b + p.K ** 2) / (p.R * p.J_eq)
    return ct.tf([a], [1.0, pm, 0.0]), a, pm


def kapali_cevrim(p: Parametreler, c: PID):
    """Referans → açı ve bozucu moment → açı transfer fonksiyonları.

    Yapı: u = (beta Kp + Ki/s) r − (Kp + Ki/s + Kd s) y.
    Karakteristik denklem (kutuplar) standart PID ile aynıdır; yalnız referans yolundaki
    sıfırlar farklıdır. beta küçüldükçe sıfır −Ki/(beta Kp) sola kayar, aşım azalır.
    """
    import control as ct
    s = ct.tf("s")
    G = acik_cevrim_tf(p)
    C_r = c.beta * c.Kp + c.Ki / s   # referansa uygulanan kısım
    C_y = c.Kp + c.Ki / s + c.Kd * s  # ölçüme uygulanan kısım
    T_r = ct.minreal(G * C_r / (1 + G * C_y), verbose=False)
    # Bozucu: kol milindeki moment tau_d → motor miline tau_d/N, mekanik denklemin içine girer.
    # theta_kol / tau_d = -(1/N^2) (L s + R) / ( s [ (Jeq s + b)(L s + R) + K^2 ] ) açık çevrimde.
    G_d = ct.tf([-p.L / p.N ** 2, -p.R / p.N ** 2], np.append(payda_motor(p), 0.0))
    T_d = ct.minreal(G_d / (1 + G * C_y), verbose=False)
    return T_r, T_d


def routh_P(p: Parametreler) -> dict:
    """Yalnız P denetleyicide karakteristik denklem: a3 s^3 + a2 s^2 + a1 s + (K/N) Kp = 0.

    Routh tablosu:  s^3 | a3  a1
                    s^2 | a2  (K/N)Kp
                    s^1 | (a2 a1 − a3 (K/N) Kp)/a2
                    s^0 | (K/N)Kp
    Kararlılık: 0 < Kp < a2 a1 / (a3 K/N).  Sınırda salınım frekansı w = sqrt(a1/a3).
    """
    a3, a2, a1 = payda_motor(p)
    kn = p.K / p.N
    Kp_kr = a2 * a1 / (a3 * kn)
    w_kr = np.sqrt(a1 / a3)
    return {"a3": a3, "a2": a2, "a1": a1, "Kp_kritik": Kp_kr, "w_kritik": w_kr}


def kutup_yerlestirme_PID(p: Parametreler, wn: float, zeta: float, alfa: float) -> PID:
    """İndirgenmiş model a/(s(s+pm)) için PID'yi kutup yerleştirmeyle bul.

    Kapalı çevrim: s^3 + (pm + a Kd) s^2 + a Kp s + a Ki = 0
    İstenen:      (s^2 + 2 zeta wn s + wn^2)(s + alfa wn)
    Katsayıları eşitle → Kd, Kp, Ki.
    """
    _, a, pm = indirgenmis_tf(p)
    c2 = 2 * zeta * wn + alfa * wn
    c1 = wn ** 2 + 2 * zeta * alfa * wn ** 2
    c0 = alfa * wn ** 3
    return PID(Kp=c1 / a, Ki=c0 / a, Kd=(c2 - pm) / a)


# ---------------------------------------------------------------- doğrusal olmayan benzetim
def benzet(p: Parametreler, c: PID, *, hedef_derece: float = 45.0, t_son: float = 2.0,
           dt: float = 1e-4, bozucu_Nm: float = 0.5, bozucu_t: float = 1.0,
           doyma: bool = True) -> dict:
    """Gerilim doyması (±V_max) ve bozucu moment ile zaman benzetimi (RK4, sabit adım).

    Elektriksel kısım yarı-durağan alınır: i = (Va − K wm)/R. Gerekçe: L/R ≈ 0.7 µs,
    mekanik zaman sabiti ≈ 20 ms; aradaki fark ~30 000 kat. analiz.py bu indirgemenin
    doğrusal yanıtı değiştirmediğini ayrıca gösterir.
    Durumlar: x = [theta_kol, w_kol, integral(e)]
    """
    r = np.deg2rad(hedef_derece)
    Jeq, b, K, R, N = p.J_eq, p.b, p.K, p.R, p.N
    n = int(round(t_son / dt)) + 1
    t = np.linspace(0.0, t_son, n)
    X = np.zeros((n, 3))
    U = np.zeros(n)
    I = np.zeros(n)

    def kontrol(x):
        e = r - x[0]
        u_ideal = c.Kp * (c.beta * r - x[0]) + c.Ki * x[2] - c.Kd * x[1]
        u = float(np.clip(u_ideal, -p.V_max, p.V_max)) if doyma else u_ideal
        return e, u, u_ideal

    def f(ti, x, u):
        th, w, z = x
        wm = w * N
        i = (u - K * wm) / R
        tau_d = bozucu_Nm if ti >= bozucu_t else 0.0
        dwm = (K * i - b * wm - tau_d / N) / Jeq
        return np.array([w, dwm / N, 0.0]), i

    x = np.zeros(3)
    for k in range(n):
        e, u, u_ideal = kontrol(x)
        _, i = f(t[k], x, u)
        X[k], U[k], I[k] = x, u, i
        if k == n - 1:
            break
        # Anti-windup (kenetleme): doymadayken ve hata doymayı büyütecek yöndeyse integrali durdur.
        ent = e
        if c.anti_windup and doyma and abs(u_ideal) > p.V_max and np.sign(e) == np.sign(u_ideal):
            ent = 0.0
        # RK4 (u adım boyunca sabit: sayısal denetleyici gibi, 0.1 ms örnekleme)
        def g(ti, xx):
            d, _ = f(ti, xx, u)
            d[2] = ent
            return d
        k1 = g(t[k], x)
        k2 = g(t[k] + dt / 2, x + dt / 2 * k1)
        k3 = g(t[k] + dt / 2, x + dt / 2 * k2)
        k4 = g(t[k] + dt, x + dt * k3)
        x = x + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)

    return {"t": t, "theta_deg": np.rad2deg(X[:, 0]), "w_kol": X[:, 1], "u": U, "i": I,
            "hedef_derece": hedef_derece, "bozucu_t": bozucu_t, "bozucu_Nm": bozucu_Nm}


def basamak_olcutleri(t: np.ndarray, y: np.ndarray, hedef: float, t_bitis: float | None = None,
                      bant: float = 0.02) -> dict:
    """Aşım, yükselme (%10–90) ve yerleşme (±%2) zamanı; t_bitis'e kadar olan bölümde."""
    if t_bitis is not None:
        m = t < t_bitis
        t, y = t[m], y[m]
    asim = max(0.0, (np.max(y) - hedef) / abs(hedef) * 100.0)
    try:
        t10 = t[np.argmax(y >= 0.1 * hedef)]
        t90 = t[np.argmax(y >= 0.9 * hedef)]
        yukselme = t90 - t10 if np.any(y >= 0.9 * hedef) else float("nan")
    except ValueError:
        yukselme = float("nan")
    disarida = np.abs(y - hedef) > bant * abs(hedef)
    if not np.any(disarida):
        yerlesme = 0.0
    elif disarida[-1]:
        yerlesme = float("nan")  # pencere içinde yerleşmedi
    else:
        yerlesme = t[np.where(disarida)[0][-1] + 1]
    return {"asim_yuzde": asim, "yukselme_s": yukselme, "yerlesme_s": yerlesme,
            "son_hata": hedef - y[-1]}
