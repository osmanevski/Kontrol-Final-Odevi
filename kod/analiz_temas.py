"""İkinci tur analizi: temas algılama (gözlemci), empedans modu, kararlılık, çapraz kontroller.

Çalıştırma (Final-Odevi klasöründen):  .venv/bin/python kod/analiz_temas.py
Çıktılar: cikti/07_*.png … cikti/13_*.png ve cikti/sonuclar_temas.json  (pencere açmaz)
Birinci turun analiz.py'si ve çıktıları değişmez.
"""
from __future__ import annotations

import json
import math
from dataclasses import replace, asdict
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import control as ct

from model import Parametreler, PID, kutup_yerlestirme_PID, basamak_olcutleri
from temas import (Duvar, Gozlemci, Empedans, kol_esdegeri, benzet_temas, temas_olcutleri,
                   empedans_katsayilari, routh_empedans, empedans_tf, ayrik_model,
                   ayrik_spektral_yaricap, kararlilik_siniri)

KOK = Path(__file__).resolve().parent.parent
CIKTI = KOK / "cikti"
CIKTI.mkdir(exist_ok=True)
plt.rcParams.update({"figure.dpi": 110, "axes.grid": True, "font.size": 10})

p = Parametreler()
pid1 = kutup_yerlestirme_PID(p, wn=30.0, zeta=0.8, alfa=1.0)
pid = PID(pid1.Kp, pid1.Ki, pid1.Kd, beta=0.0)            # birinci turun önerisi (I-PD)
DUV, GOZ, EMP = Duvar(), Gozlemci(), Empedans()
TS = 1e-3
T_ETKIN = 1.5 * TS          # ZOH (Ts/2) + bir örnek hesap gecikmesi (Ts)
HEDEF = 45.0
es = kol_esdegeri(p)
sonuc: dict = {
    "varsayimlar": {"duvar": asdict(DUV), "gozlemci": asdict(GOZ), "empedans": asdict(EMP),
                    "Ts_s": TS, "T_etkin_gecikme_s": T_ETKIN, "hedef_deg": HEDEF,
                    "PID": {"Kp": pid.Kp, "Ki": pid.Ki, "Kd": pid.Kd, "beta": pid.beta},
                    "kol_esdegeri": es,
                    "duvar_uc_sertligi_N_m": DUV.k_e / p.l_kol ** 2},
}


def yuvarla(d):
    if isinstance(d, np.ndarray):
        return yuvarla(d.tolist())
    if isinstance(d, dict):
        return {k: yuvarla(v) for k, v in d.items()}
    if isinstance(d, (list, tuple)):
        return [yuvarla(v) for v in d]
    if isinstance(d, (np.floating, float)):
        return None if not np.isfinite(d) else float(d)
    if isinstance(d, (np.integer,)):
        return int(d)
    if isinstance(d, np.bool_):
        return bool(d)
    return d


# ================================================================ 0. örneklemeli PID, serbest hareket
s_serbest = benzet_temas(p, pid, replace(DUV, acik=False), GOZ, EMP, ref=HEDEF, t_son=1.0, Ts=TS)
m_s = basamak_olcutleri(s_serbest["t"], s_serbest["theta_deg"], HEDEF)
sonuc["serbest_PID_ornekli"] = {**m_s, "max_gerilim_V": float(np.max(np.abs(s_serbest["u"]))),
                                "algilama_sayisi": len(s_serbest["olaylar"])}

# ================================================================ 1. ana senaryo: empedans vs saf PID
s_emp = benzet_temas(p, pid, DUV, GOZ, EMP, ref=HEDEF, t_son=1.0, Ts=TS)
s_pid = benzet_temas(p, pid, DUV, GOZ, replace(EMP, algila=False), ref=HEDEF, t_son=1.0, Ts=TS)
m_emp, m_pid = temas_olcutleri(s_emp, DUV), temas_olcutleri(s_pid, DUV)
for s_, m_ in [(s_emp, m_emp), (s_pid, m_pid)]:
    m_["1Nm_ustu_sure_s"] = float(np.sum(s_["tau_e"] > 1.0) * (s_["t"][1] - s_["t"][0]))
    m_["ortalama_temas_0.1_1s_Nm"] = float(np.mean(s_["tau_e"][(s_["t"] >= 0.2)]))
sonuc["ana_senaryo"] = {"empedans": m_emp, "saf_PID": m_pid, "olaylar": s_emp["olaylar"],
                        "kalici_azalma_yuzde": 100 * (1 - m_emp["kalici_temas_Nm"] / m_pid["kalici_temas_Nm"])}
# Kalıcı temas momentinin elle beklenen değeri: denge θ_eq = θ_c + Δ; yay seri bağlı
th_c = None
for (tk, ad) in s_emp["olaylar"]:
    if ad == "temas algılandı":
        th_c = float(np.interp(tk, s_emp["t"], s_emp["theta_deg"]))
        break
d_eq = math.radians(th_c + EMP.itme_deg - DUV.aci_deg)
tau_beklenen = min(EMP.K_d * DUV.k_e / (EMP.K_d + DUV.k_e) * d_eq, EMP.tau_lim)
sonuc["ana_senaryo"]["theta_c_deg"] = th_c
i0 = int(np.argmax(s_emp["tau_e"] > 0))
w_carp = float(s_emp["w"][i0])
sonuc["ana_senaryo"]["carpma_hizi_rad_s"] = w_carp
# yalnız kinetik enerjiden beklenen tepe (sönüm ve motor yok): ½ J ω² = ½ k_e δ²  →  τ = ω √(J k_e)
sonuc["ana_senaryo"]["kinetik_tepe_tahmini_Nm"] = w_carp * math.sqrt(es["J_a"] * DUV.k_e)
sonuc["ana_senaryo"]["kalici_beklenen_Nm"] = tau_beklenen

fig, ax = plt.subplots(4, 1, figsize=(10, 10), sharex=True, gridspec_kw={"height_ratios": [3, 3, 1, 2]})
for s_, ad, ls in [(s_pid, "yalnız PID (algılama yok)", "--"), (s_emp, "PID + algılama + empedans", "-")]:
    ax[0].plot(s_["t"], s_["theta_deg"], ls, label=ad)
    ax[1].plot(s_["t"], s_["tau_e"], ls, label=f"gerçek τ_e — {ad}")
    ax[3].plot(s_["t"], s_["u"], ls, label=ad)
ax[1].plot(s_emp["tk"], s_emp["r_hat"], color="C3", lw=1, label="gözlemci tahmini r̂ (empedans koşusu)")
ax[1].axhline(GOZ.esik, color="C3", ls=":", lw=0.8, label=f"eşik {GOZ.esik} N·m")
t_alg = m_emp["t_algilama_s"]
for a in ax:
    a.axvline(t_alg, color="k", lw=0.7, ls="-.")
ax[0].axhline(DUV.aci_deg, color="gray", ls=":", lw=1, label=f"duvar θ_w = {DUV.aci_deg}°")
ax[0].axhline(HEDEF, color="k", ls=":", lw=0.6, label="hedef")
ax[0].set(ylabel="açı [°]", title=f"45° komut, duvar 30°, k_e = {DUV.k_e:g} N·m/rad — algılama t = {t_alg*1e3:.0f} ms "
                                    f"(gecikme {m_emp['algilama_gecikmesi_ms']:.1f} ms)")
ax[1].set(ylabel="moment [N·m]")
ax[2].step(s_emp["tk"], s_emp["mod"], where="post", color="C1")
ax[2].set(ylabel="mod", yticks=[0, 1], yticklabels=["konum", "empedans"], ylim=(-0.2, 1.2))
ax[3].set(ylabel="Va [V]", xlabel="t [s]")
for a in (ax[0], ax[1], ax[3]):
    a.legend(fontsize=7, loc="right")
fig.tight_layout(); fig.savefig(CIKTI / "07_temas_ana_senaryo.png"); plt.close(fig)

# yakın plan: çarpma anı
fig, ax = plt.subplots(1, 2, figsize=(11, 4))
m = (s_emp["t"] > m_emp["t_temas_s"] - 0.01) & (s_emp["t"] < m_emp["t_temas_s"] + 0.06)
mk = (s_emp["tk"] > m_emp["t_temas_s"] - 0.01) & (s_emp["tk"] < m_emp["t_temas_s"] + 0.06)
ax[0].plot(s_emp["t"][m] * 1e3, s_emp["tau_e"][m], label="gerçek τ_e (empedans)")
ax[0].plot(s_pid["t"][m] * 1e3, s_pid["tau_e"][m], "--", label="gerçek τ_e (yalnız PID)")
ax[0].plot(s_emp["tk"][mk] * 1e3, s_emp["r_hat"][mk], ".-", ms=3, label="r̂")
ax[0].axhline(GOZ.esik, color="C3", ls=":", lw=0.8)
ax[0].axvline(m_emp["t_temas_s"] * 1e3, color="gray", lw=0.7, label="temas başlar")
ax[0].axvline(t_alg * 1e3, color="k", lw=0.7, ls="-.", label="algılama")
ax[0].set(xlabel="t [ms]", ylabel="N·m", title="Çarpma anı (yakın plan)"); ax[0].legend(fontsize=7)
ax[1].plot(s_emp["t"][m] * 1e3, s_emp["u"][m], label="Va (empedans)")
ax[1].plot(s_pid["t"][m] * 1e3, s_pid["u"][m], "--", label="Va (yalnız PID)")
ax[1].axvline(t_alg * 1e3, color="k", lw=0.7, ls="-.")
ax[1].set(xlabel="t [ms]", ylabel="V", title="Motor gerilimi"); ax[1].legend(fontsize=7)
fig.tight_layout(); fig.savefig(CIKTI / "07b_carpma_yakin_plan.png"); plt.close(fig)

# ================================================================ 2. serbest harekette yanlış alarm
manevralar = {
    "45° adım": 45.0,
    "90° adım": 90.0,
    "0→90→−60→30° (hızlı dönüşler)": [(0.0, 90.0), (0.6, -60.0), (1.2, 30.0)],
}
J_hatalari = [-0.10, 0.0, 0.10, 0.20]
tohumlar = [1, 2, 3, 4, 5]
yanlis = {}
for ad, ref in manevralar.items():
    for Jh in J_hatalari:
        tepe, alarm = [], 0
        for tohum in tohumlar:
            s_ = benzet_temas(p, pid, replace(DUV, acik=False), replace(GOZ, J_hata=Jh, tohum=tohum),
                              EMP, ref=ref, t_son=1.8, Ts=TS)
            tepe.append(float(np.max(np.abs(s_["r_hat"]))))
            alarm += sum(1 for o in s_["olaylar"] if o[1] == "temas algılandı")
        yanlis[f"{ad} | Ĵ hatası {Jh:+.0%}"] = {"tepe_r_hat_Nm": max(tepe), "yanlis_alarm_sayisi": alarm,
                                               "kosu": len(tohumlar)}
sonuc["serbest_yanlis_alarm"] = yanlis
# çizim: en zorlu manevra, dört J hatası
fig, ax = plt.subplots(2, 1, figsize=(10, 7), sharex=True)
ref3 = manevralar["0→90→−60→30° (hızlı dönüşler)"]
for Jh in J_hatalari:
    s_ = benzet_temas(p, pid, replace(DUV, acik=False), replace(GOZ, J_hata=Jh), EMP, ref=ref3, t_son=1.8, Ts=TS)
    ax[1].plot(s_["tk"], s_["r_hat"], lw=0.9, label=f"Ĵ hatası {Jh:+.0%}")
    if Jh == 0.10:
        ax[0].plot(s_["t"], s_["theta_deg"], label="açı")
        ax[0].step(s_["tk"], s_["ref_deg"], where="post", ls=":", color="k", label="komut")
for sgn in (1, -1):
    ax[1].axhline(sgn * GOZ.esik, color="C3", ls=":", lw=1)
ax[0].set(ylabel="açı [°]", title="Serbest hareket (duvar yok), hızlı dönüşler"); ax[0].legend(fontsize=8)
ax[1].set(ylabel="r̂ [N·m]", xlabel="t [s]",
          title=f"Gözlemci tahmini: gerçek dış moment 0; eşik ±{GOZ.esik} N·m, t_min = {GOZ.t_min*1e3:g} ms, "
                f"gürültü σ_i = {GOZ.sigma_i} A, σ_ω = {GOZ.sigma_w} rad/s")
ax[1].legend(fontsize=8, ncol=4)
fig.tight_layout(); fig.savefig(CIKTI / "08_serbest_yanlis_alarm.png"); plt.close(fig)

# ================================================================ 3. eşik / t_min taraması
tarama = []
for esik in [0.3, 0.5, 0.8, 1.2]:
    for tmin in [0.0, 0.002, 0.004, 0.008]:
        g = replace(GOZ, esik=esik, t_min=tmin)
        s_ = benzet_temas(p, pid, DUV, g, EMP, ref=HEDEF, t_son=0.4, Ts=TS)
        mm = temas_olcutleri(s_, DUV)
        alarm = {}
        for Jh in [0.10, 0.20]:
            alarm[Jh] = 0
            for tohum in tohumlar:
                s2 = benzet_temas(p, pid, replace(DUV, acik=False), replace(g, J_hata=Jh, tohum=tohum), EMP,
                                  ref=ref3, t_son=1.8, Ts=TS)
                alarm[Jh] += sum(1 for o in s2["olaylar"] if o[1] == "temas algılandı")
        tarama.append({"esik_Nm": esik, "t_min_ms": tmin * 1e3, "gecikme_ms": mm["algilama_gecikmesi_ms"],
                       "tepe_temas_Nm": mm["tepe_temas_Nm"], "yanlis_alarm_J+10": alarm[0.10],
                       "yanlis_alarm_J+20": alarm[0.20], "kosu_sayisi": len(tohumlar)})
sonuc["esik_tarama"] = tarama

# ================================================================ 4. gözlemci çapraz kontrolü (RK4 ↔ python-control)
t_d = 0.2
s_g = benzet_temas(p, pid, replace(DUV, acik=False), replace(GOZ, J_hata=0.0), replace(EMP, algila=False),
                   ref=0.0, t_son=0.4, Ts=TS, gurultu=False, dis_moment=lambda t: 0.5 if t >= t_d else 0.0)
Gobs = ct.tf([GOZ.K_O], [1, GOZ.K_O])
mk = s_g["tk"] >= t_d
_, y_ct = ct.step_response(0.5 * Gobs, s_g["tk"][mk] - t_d)
fark_g = float(np.max(np.abs(s_g["r_hat"][mk] - y_ct)))
sonuc["gozlemci_capraz"] = {"dis_moment_Nm": 0.5, "max_fark_Nm": fark_g,
                            "max_fark_yuzde": 100 * fark_g / 0.5,
                            "r_hat_once_max_Nm": float(np.max(np.abs(s_g["r_hat"][~mk])))}
fig, ax = plt.subplots(figsize=(8, 3.6))
ax.plot(s_g["tk"], s_g["r_hat"], label="r̂ — RK4 benzetimi (ayrık gözlemci, Ts = 1 ms)")
ax.plot(s_g["tk"][mk], y_ct, "--", label=f"python-control: 0.5·K_O/(s+K_O), K_O = {GOZ.K_O:g}")
ax.plot(s_g["t"], np.where(s_g["t"] >= t_d, 0.5, 0.0), ":", color="k", label="gerçek dış moment")
ax.set(xlim=(0.15, 0.3), xlabel="t [s]", ylabel="N·m",
       title=f"Gözlemci doğrulaması (model hatası ve gürültü yok): en büyük fark {fark_g*1e3:.1f} mN·m")
ax.legend(fontsize=8)
fig.tight_layout(); fig.savefig(CIKTI / "09_gozlemci_capraz_kontrol.png"); plt.close(fig)

# ================================================================ 5. empedans modu: TF, basamak yanıtları, çapraz kontrol
T_d0, T_tau0 = empedans_tf(p, DUV, EMP, T_ETKIN)
T_d_gec0, T_tau_gec0 = empedans_tf(p, DUV, EMP, 0.0)
k0 = empedans_katsayilari(p, DUV, EMP, T_ETKIN)
sonuc["empedans_tf"] = {
    "pade": {"pay": [float(v) for v in np.atleast_1d(T_d0.num[0][0])],
             "payda": [float(v) for v in np.atleast_1d(T_d0.den[0][0])],
             "kutuplar": [str(complex(v)) for v in T_d0.poles()]},
    "gecikmesiz": {"pay": [float(v) for v in np.atleast_1d(T_d_gec0.num[0][0])],
                   "payda": [float(v) for v in np.atleast_1d(T_d_gec0.den[0][0])],
                   "kutuplar": [str(complex(v)) for v in T_d_gec0.poles()]},
    "katsayilar": k0,
    "dc_kazanc_tau_per_rad": float(ct.dcgain(T_tau0)),
    "dc_kazanc_beklenen": EMP.K_d * DUV.k_e / (EMP.K_d + DUV.k_e),
}

# çapraz kontrol: benzetim doğrudan empedans modunda, θ_eq = θ_w + 2°
ADIM = 2.0
s_l = benzet_temas(p, pid, DUV, replace(GOZ, J_hata=0.0), replace(EMP, geri_don=False, tau_lim=0.0),
                   ref=HEDEF, t_son=0.3, Ts=TS, gurultu=False, bas_mod="empedans",
                   theta0_deg=DUV.aci_deg, theta_eq_deg=DUV.aci_deg + ADIM)
Ad, Bd, Cdel, Ctau = ayrik_model(p, DUV, EMP, TS, gecikme=1)
sys_d = ct.ss(Ad, Bd, Ctau, 0.0, dt=TS)
n_k = len(s_l["tk"])
_, y_d = ct.step_response(sys_d * math.radians(ADIM), T=np.arange(n_k) * TS)
idx = np.searchsorted(s_l["t"], s_l["tk"])  # örnek anlarındaki fiziksel değer
tau_sim_k = s_l["tau_e"][idx]
_, y_c = ct.step_response(T_tau0 * math.radians(ADIM), T=s_l["t"])
_, y_c0 = ct.step_response(T_tau_gec0 * math.radians(ADIM), T=s_l["t"])
tau_ust = float(np.max(s_l["tau_e"]))
sonuc["empedans_capraz"] = {
    "adim_deg": ADIM,
    "ayrik_kesin_max_fark_Nm": float(np.max(np.abs(tau_sim_k - y_d))),
    "pade_surekli_max_fark_Nm": float(np.max(np.abs(s_l["tau_e"] - y_c))),
    "gecikmesiz_max_fark_Nm": float(np.max(np.abs(s_l["tau_e"] - y_c0))),
    "tepe_Nm": tau_ust,
    "son_deger_benzetim_Nm": float(s_l["tau_e"][-1]),
    "son_deger_beklenen_Nm": EMP.K_d * DUV.k_e / (EMP.K_d + DUV.k_e) * math.radians(ADIM),
    "tek_yon_kirpma_oldu_mu": bool(np.any((s_l["theta_deg"] > DUV.aci_deg) & (s_l["tau_e"] == 0) & (s_l["t"] > 0.001))),
}
fig, ax = plt.subplots(figsize=(8, 3.8))
ax.plot(s_l["t"], s_l["tau_e"], label="RK4 benzetimi (örneklemeli denetleyici)")
ax.plot(s_l["tk"], y_d, "--", label="python-control, ayrık kesin model (ZOH + 1 örnek gecikme)")
ax.plot(s_l["t"], y_c, ":", lw=2, label="python-control, sürekli (Padé, T = 1.5 ms)")
ax.plot(s_l["t"], y_c0, "-.", lw=1, label="python-control, gecikmesiz")
ax.set(xlim=(0, 0.15), xlabel="t [s]", ylabel="τ_e [N·m]",
       title=f"Empedans modunda θ_eq'ya {ADIM:g}° basamak: temas momenti (K_d={EMP.K_d:g}, B_d={EMP.B_d:g}, k_e={DUV.k_e:g})")
ax.legend(fontsize=8)
fig.tight_layout(); fig.savefig(CIKTI / "10_empedans_capraz_kontrol.png"); plt.close(fig)

# parametre aileleri (python-control, Padé), "parametreler değişince yanıt eğrileri"
aileler = {
    "K_d [N·m/rad]": ("K_d", [2.0, 5.0, 10.0, 20.0], "emp"),
    "B_d [N·m·s/rad]": ("B_d", [0.0, 0.3, 1.0, 3.0], "emp"),
    "k_e [N·m/rad]": ("k_e", [100.0, 300.0, 1000.0, 3000.0], "duvar"),
}
tt = np.linspace(0, 0.25, 2501)
fig, ax = plt.subplots(2, 3, figsize=(13, 7))
aile_sonuc = {}
for j, (etiket, (alan, degerler, kim)) in enumerate(aileler.items()):
    aile_sonuc[etiket] = {}
    for v in degerler:
        d_ = replace(DUV, **{alan: v}) if kim == "duvar" else DUV
        e_ = replace(EMP, **{alan: v}) if kim == "emp" else EMP
        Td, Tt = empedans_tf(p, d_, e_, T_ETKIN)
        _, yd = ct.step_response(Td * math.radians(1.0), tt)
        _, yt = ct.step_response(Tt * math.radians(1.0), tt)
        ax[0, j].plot(tt, np.rad2deg(yd), label=f"{alan} = {v:g}")
        ax[1, j].plot(tt, yt, label=f"{alan} = {v:g}")
        mm = basamak_olcutleri(tt, yt, float(yt[-1])) if abs(yt[-1]) > 0 else {}
        aile_sonuc[etiket][f"{v:g}"] = {
            "kalici_tau_Nm_per_deg": float(yt[-1]), "tepe_tau_Nm_per_deg": float(np.max(yt)),
            "asim_yuzde": mm.get("asim_yuzde"), "yerlesme_s": mm.get("yerlesme_s"),
            "kalici_delta_deg": float(np.rad2deg(yd[-1])),
            "kutuplar": [str(complex(z)) for z in Td.poles()]}
    ax[0, j].set(title=f"{etiket} değişiyor", xlabel="t [s]", ylabel="δ = θ − θ_w [°]")
    ax[1, j].set(xlabel="t [s]", ylabel="τ_e [N·m]")
    ax[0, j].legend(fontsize=8); ax[1, j].legend(fontsize=8)
fig.suptitle(f"Empedans modu, temasta: θ_eq'ya 1° basamak (diğerleri: K_d={EMP.K_d:g}, B_d={EMP.B_d:g}, "
             f"k_e={DUV.k_e:g}, b_e={DUV.b_e:g}; gecikme Padé T = {T_ETKIN*1e3:g} ms)")
fig.tight_layout(); fig.savefig(CIKTI / "11_empedans_parametre_aileleri.png"); plt.close(fig)
sonuc["empedans_aileler"] = aile_sonuc

# expm_np (arayüz için numpy) ile scipy'nin karşılaştırması
from scipy.linalg import expm as _expm_sp
from temas import expm_np
_e = kol_esdegeri(p)
_M = np.array([[0, 1, 0], [-DUV.k_e / _e["J_a"], -k0["b_t"] / _e["J_a"], 1 / _e["J_a"]], [0, 0, 0]]) * TS
sonuc["expm_np_scipy_max_fark"] = float(np.max(np.abs(expm_np(_M) - _expm_sp(_M))))

# ================================================================ 6. Routh + kök-yer + ayrık kesin sınırlar
r0 = routh_empedans(p, DUV, EMP, T_ETKIN)
sonuc["routh_varsayilan"] = r0


def ilk_kesisim(fonk, izgara):
    """izgara boyunca |z|max'ın 1'i ilk aştığı aralığı bul, sonra ikiye böl."""
    deg = [fonk(x) for x in izgara]
    for a, b, fa, fb in zip(izgara[:-1], izgara[1:], deg[:-1], deg[1:]):
        if fa < 1 <= fb:
            return kararlilik_siniri(fonk, a, b)
    return math.inf


sinirlar = {}
for Bd in [0.3, 1.0, 3.0]:
    e_ = replace(EMP, B_d=Bd)
    rr = routh_empedans(p, DUV, e_, T_ETKIN)
    fK = lambda K: ayrik_spektral_yaricap(p, DUV, replace(e_, K_d=K), TS)
    fk = lambda k: ayrik_spektral_yaricap(p, replace(DUV, k_e=k), e_, TS)
    sinirlar[f"B_d={Bd:g}"] = {
        "Routh_Pade_Kd_max": rr["Kd_max"], "ayrik_Kd_max": ilk_kesisim(fK, np.logspace(0, 4, 200)),
        "Routh_Pade_ke_max": rr["ke_max"], "ayrik_ke_max": ilk_kesisim(fk, np.logspace(1, 7, 400)),
    }
fB = lambda B: ayrik_spektral_yaricap(p, DUV, replace(EMP, B_d=B), TS)
sinirlar["B_d_max"] = {"Routh_Pade": r0["Bd_max_a2"], "ayrik": ilk_kesisim(fB, np.linspace(0, 20, 401)),
                       "not": "a2 > 0 koşulu: B_d < b_t + 2 J_a / T"}
# k_e için ayrık modelde kararsız bant (B_d = 3)
e3 = replace(EMP, B_d=3.0)
kgrid = np.logspace(1, 7, 600)
rho_k = np.array([ayrik_spektral_yaricap(p, replace(DUV, k_e=k), e3, TS) for k in kgrid])
kars = kgrid[rho_k >= 1]
sinirlar["B_d=3"]["ayrik_kararsiz_bant_ke"] = [float(kars.min()), float(kars.max())] if len(kars) else None
# Routh sınırını kök-yerden de bul (ikinci yol): Padé polinomunun köklerinin sanal ekseni geçtiği K_d
J, bt, T = k0["J_a"], k0["b_t"], T_ETKIN


def pade_kokleri(Kd, ke, Bd):
    a3 = J * T / 2
    a2 = J + (bt - Bd) * T / 2
    a1 = bt + Bd + (ke - Kd) * T / 2
    a0 = ke + Kd
    return np.roots([a3, a2, a1, a0])


Ks = np.logspace(-1, 4, 3000)
maxre = np.array([np.max(pade_kokleri(K, DUV.k_e, EMP.B_d).real) for K in Ks])
sinirlar[f"B_d={EMP.B_d:g}"]["kokyer_Kd_gecis"] = float(Ks[np.argmax(maxre > 0)]) if np.any(maxre > 0) else math.inf
kes = np.logspace(1, 7, 3000)
maxre_k = np.array([np.max(pade_kokleri(EMP.K_d, k, 3.0).real) for k in kes])
sinirlar["B_d=3"]["kokyer_ke_gecis"] = float(kes[np.argmax(maxre_k > 0)]) if np.any(maxre_k > 0) else math.inf
sonuc["kararlilik_sinirlari"] = sinirlar

fig, ax = plt.subplots(2, 2, figsize=(12, 9))
for Bd, renk in [(0.3, "C0"), (1.0, "C2"), (3.0, "C3")]:
    Ks_ = np.logspace(-1, np.log10(5000), 1500)
    R_ = np.array([pade_kokleri(K, DUV.k_e, Bd) for K in Ks_])
    for i in range(3):
        ax[0, 0].plot(R_[:, i].real, R_[:, i].imag, ".", ms=1.5, color=renk)
    ax[0, 0].plot([], [], ".", color=renk, label=f"B_d = {Bd:g}")
    kes_ = np.logspace(1, 6, 1500)
    R2 = np.array([pade_kokleri(EMP.K_d, k, Bd) for k in kes_])
    for i in range(3):
        ax[0, 1].plot(R2[:, i].real, R2[:, i].imag, ".", ms=1.5, color=renk)
    ax[0, 1].plot([], [], ".", color=renk, label=f"B_d = {Bd:g}")
    ax[1, 0].semilogx(Ks_, [ayrik_spektral_yaricap(p, DUV, replace(EMP, K_d=K, B_d=Bd), TS) for K in Ks_], color=renk,
                      label=f"B_d = {Bd:g}")
    ax[1, 1].semilogx(kgrid, [ayrik_spektral_yaricap(p, replace(DUV, k_e=k), replace(EMP, B_d=Bd), TS) for k in kgrid],
                      color=renk, label=f"B_d = {Bd:g}")
# varsayılan değerlerdeki kutuplar ve Routh sınırındaki kutuplar
for Bd, renk in [(0.3, "C0"), (1.0, "C2"), (3.0, "C3")]:
    k_v = pade_kokleri(EMP.K_d, DUV.k_e, Bd)
    for a in ax[0]:
        a.plot(k_v.real, k_v.imag, "x", ms=9, mew=2, color=renk)
    rr = routh_empedans(p, DUV, replace(EMP, B_d=Bd), T_ETKIN)
    k_s = pade_kokleri(rr["Kd_max"], DUV.k_e, Bd)
    ax[0, 0].plot(k_s.real, k_s.imag, "o", mfc="none", ms=9, color=renk)
    if np.isfinite(rr["ke_max"]):
        k_s2 = pade_kokleri(EMP.K_d, rr["ke_max"], Bd)
        ax[0, 1].plot(k_s2.real, k_s2.imag, "o", mfc="none", ms=9, color=renk)
ax[0, 0].plot([], [], "kx", label=f"K_d={EMP.K_d:g}, k_e={DUV.k_e:g}")
ax[0, 0].plot([], [], "ko", mfc="none", label="Routh sınırı")
for a in ax[0]:
    a.axvline(0, color="k", lw=0.8)
    a.set(xlabel="Re", ylabel="Im", xlim=(-2000, 600), ylim=(-2500, 2500))
    a.legend(fontsize=8)
ax[0, 0].set(title=f"Kök-yer: K_d 0.1→5000 (k_e = {DUV.k_e:g}, Padé T = {T_ETKIN*1e3:g} ms)")
ax[0, 1].set(title=f"Kök-yer: k_e 10→10⁶ (K_d = {EMP.K_d:g})")
for a in ax[1]:
    a.axhline(1, color="k", lw=0.8, ls="--")
    a.set(ylabel="ayrık |z|max (1 üstü kararsız)")
ax[1, 0].set(xlabel="K_d [N·m/rad]", title="Ayrık kesin model (Ts = 1 ms, 1 örnek gecikme)")
ax[1, 1].set(xlabel="k_e [N·m/rad]", title="Ayrık kesin model: duvar sertliği")
ax[1, 0].legend(fontsize=8); ax[1, 1].legend(fontsize=8)
fig.tight_layout(); fig.savefig(CIKTI / "12_kokyer_kararlilik.png"); plt.close(fig)

# doğrusal olmayan benzetimde doğrulama: B_d ayrık sınırın altında / üstünde
# (gürültüsüz, moment sınırı kapalı, doğrudan empedans modunda; gerilim doyması açık)
Bd_sin = sinirlar["B_d_max"]["ayrik"]
fig, ax = plt.subplots(2, 1, figsize=(10, 6), sharex=True)
dogrulama = {}
for Bd in [EMP.B_d, round(0.9 * Bd_sin, 1), round(1.1 * Bd_sin, 1)]:
    s_ = benzet_temas(p, pid, DUV, replace(GOZ, J_hata=0.0), replace(EMP, B_d=Bd, tau_lim=0.0, geri_don=False),
                      ref=HEDEF, t_son=0.5, Ts=TS, gurultu=False, bas_mod="empedans",
                      theta0_deg=DUV.aci_deg, theta_eq_deg=DUV.aci_deg + ADIM)
    pen = lambda a, b: float(np.ptp(s_["tau_e"][(s_["t"] >= a) & (s_["t"] < b)]))
    dogrulama[f"B_d={Bd:g}"] = {"rho_ayrik": ayrik_spektral_yaricap(p, DUV, replace(EMP, B_d=Bd), TS),
                                "genlik_0.05_0.10s_Nm": pen(0.05, 0.10), "genlik_0.40_0.50s_Nm": pen(0.40, 0.50),
                                "max_gerilim_V": float(np.max(np.abs(s_["u"])))}
    ax[0].plot(s_["t"], s_["theta_deg"], lw=0.9, label=f"B_d = {Bd:g}")
    ax[1].plot(s_["t"], s_["tau_e"], lw=0.9, label=f"B_d = {Bd:g}")
ax[0].set(ylabel="açı [°]", title=f"Doğrusal olmayan benzetimde sınır denemesi (ayrık sınır B_d ≈ {Bd_sin:.2f}; "
                                  "gürültüsüz, moment sınırı kapalı)")
ax[1].set(ylabel="τ_e [N·m]", xlabel="t [s]")
ax[0].legend(fontsize=8); ax[1].legend(fontsize=8)
fig.tight_layout(); fig.savefig(CIKTI / "12b_sinir_benzetim.png"); plt.close(fig)
sonuc["sinir_benzetim_dogrulama"] = dogrulama
# gürültünün sanal sönümle büyümesi: komuttaki moment gürültüsü ≈ B_d σ_ω
sonuc["sonum_gurultu_Nm"] = {f"B_d={Bd:g}": Bd * GOZ.sigma_w for Bd in [0.3, 1.0, 3.0, 8.0]}

# ================================================================ 7. temasın bitişi ve pürüzsüz geçiş
T_KALK = 0.6
gecis = {}
fig, ax = plt.subplots(3, 1, figsize=(10, 7.5), sharex=True, gridspec_kw={"height_ratios": [3, 1, 2]})
for puruzsuz, ls in [(True, "-"), (False, "--")]:
    s_ = benzet_temas(p, pid, replace(DUV, t_kalk=T_KALK), GOZ, replace(EMP, puruzsuz=puruzsuz),
                      ref=HEDEF, t_son=1.5, Ts=TS)
    ad = "pürüzsüz (integral yeniden kurulur)" if puruzsuz else "pürüzsüz değil (donmuş integral)"
    olay = [o for o in s_["olaylar"] if o[1] == "temas bitti"]
    t_bit = olay[0][0] if olay else math.nan
    kb = int(round(t_bit / TS)) if olay else None
    tk_k = s_["tau_kom"]
    sic = float(abs(tk_k[kb] - tk_k[kb - 1]) * p.R / (p.N * p.K)) if kb else math.nan
    m_ = basamak_olcutleri(s_["t"], s_["theta_deg"], HEDEF)
    gecis[ad] = {"temas_bitti_s": t_bit, "donus_gecikmesi_ms": (t_bit - T_KALK) * 1e3,
                 "donus_anindaki_gerilim_sicramasi_V": sic,
                 "kalkistan_sonra_max_aci_deg": float(np.max(s_["theta_deg"][s_["t"] > T_KALK])),
                 "son_aci_deg": float(s_["theta_deg"][-1]),
                 "olaylar": s_["olaylar"]}
    ax[0].plot(s_["t"], s_["theta_deg"], ls, label=ad)
    ax[1].step(s_["tk"], s_["mod"], ls, where="post", label=ad)
    ax[2].plot(s_["t"], s_["u"], ls, label=ad)
for a in ax:
    a.axvline(T_KALK, color="gray", lw=0.7, ls=":")
ax[0].axhline(HEDEF, color="k", lw=0.6, ls=":")
ax[0].set(ylabel="açı [°]", title=f"Duvar t = {T_KALK} s'de kaldırılıyor: empedans → konum dönüşü")
ax[1].set(ylabel="mod", yticks=[0, 1], yticklabels=["konum", "empedans"], ylim=(-0.2, 1.2))
ax[2].set(ylabel="Va [V]", xlabel="t [s]")
ax[0].legend(fontsize=8); ax[2].legend(fontsize=8)
fig.tight_layout(); fig.savefig(CIKTI / "13_temas_bitisi_puruzsuz_gecis.png"); plt.close(fig)
sonuc["temas_bitisi"] = gecis

(CIKTI / "sonuclar_temas.json").write_text(json.dumps(yuvarla(sonuc), indent=1, ensure_ascii=False, default=str),
                                           encoding="utf-8")
print(json.dumps(yuvarla({k: sonuc[k] for k in sonuc if k not in ("empedans_aileler", "serbest_yanlis_alarm")}),
                 indent=1, ensure_ascii=False, default=str))
print(json.dumps(yuvarla(sonuc["serbest_yanlis_alarm"]), indent=0, ensure_ascii=False))
