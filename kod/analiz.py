"""İlk analiz turu: açık çevrim, Routh, kök-yer, P/PD/PID karşılaştırması, doyma + bozucu benzetimi.

Çalıştırma (Final-Odevi klasöründen):  .venv/bin/python kod/analiz.py
Çıktılar: cikti/*.png ve cikti/sonuclar.json  (pencere açmaz)
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")  # ekrana pencere açma
import matplotlib.pyplot as plt
import numpy as np
import control as ct

from model import (Parametreler, PID, acik_cevrim_tf, indirgenmis_tf, kapali_cevrim,
                   routh_P, kutup_yerlestirme_PID, benzet, basamak_olcutleri)

KOK = Path(__file__).resolve().parent.parent
CIKTI = KOK / "cikti"
CIKTI.mkdir(exist_ok=True)
plt.rcParams.update({"figure.dpi": 110, "axes.grid": True, "font.size": 10})

p = Parametreler()
G = acik_cevrim_tf(p)
Gr, a, pm = indirgenmis_tf(p)
sonuc: dict = {"parametreler": p.sozluk()}

# ------------------------------------------------ 1. açık çevrim
kutuplar = np.sort(G.poles().real)
sonuc["acik_cevrim"] = {
    "pay": [float(v) for v in np.atleast_1d(G.num[0][0])],
    "payda": [float(v) for v in np.atleast_1d(G.den[0][0])],
    "kutuplar": [float(v) for v in kutuplar],
    "tau_elektrik_s": p.L / p.R,
    "tau_mekanik_s": p.R * p.J_eq / (p.R * p.b + p.K ** 2),
    "indirgenmis": {"a": a, "pm": pm},
}
t = np.linspace(0, 0.5, 2001)
_, y_tam = ct.step_response(G, t)
_, y_ind = ct.step_response(Gr, t)
fig, ax = plt.subplots(1, 2, figsize=(11, 4))
ax[0].plot(t, np.rad2deg(y_tam), label="tam model (3. mertebe)")
ax[0].plot(t, np.rad2deg(y_ind), "--", label="indirgenmiş (L≈0)")
ax[0].set(xlabel="t [s]", ylabel="kol açısı [°]", title="Açık çevrim: Va = 1 V basamak")
ax[0].legend()
ax[1].plot(t, np.rad2deg(y_tam - y_ind))
ax[1].set(xlabel="t [s]", ylabel="fark [°]", title="Tam − indirgenmiş model farkı")
fig.tight_layout(); fig.savefig(CIKTI / "01_acik_cevrim.png"); plt.close(fig)
sonuc["acik_cevrim"]["model_farki_max_derece"] = float(np.max(np.abs(np.rad2deg(y_tam - y_ind))))
sonuc["acik_cevrim"]["egim_derece_s_1V"] = float(np.rad2deg(p.K / p.N / (p.R * p.b + p.K ** 2)))

# ------------------------------------------------ 2. Routh (P) ve kök-yer
rP = routh_P(p)
sonuc["routh_P"] = {k: float(v) for k, v in rP.items()}
fig, ax = plt.subplots(1, 2, figsize=(11, 4.2))
Ks = np.concatenate([np.linspace(0, 5, 200), np.logspace(np.log10(5), 3, 400)])
kokler = np.array([np.roots(np.polyadd(np.atleast_1d(G.den[0][0]), k * np.atleast_1d(G.num[0][0]))) for k in Ks])
for j in range(kokler.shape[1]):
    ax[0].plot(kokler[:, j].real, kokler[:, j].imag, ".", ms=2)
ax[0].plot([0, -pm], [0, 0], "kx", ms=9)
ax[0].set(xlim=(-80, 5), ylim=(-200, 200), xlabel="Re", ylabel="Im",
          title="Kök-yer (P denetleyici, Kp 0→1000)\nyakın bölge; 3. kutup ≈ −1.45·10⁶'da")
for Kp in [5, 17.7, 50, 200]:
    r = np.roots(np.polyadd(np.atleast_1d(G.den[0][0]), Kp * np.atleast_1d(G.num[0][0])))
    r = r[np.abs(r) < 1e4]
    ax[0].plot(r.real, r.imag, "o", mfc="none", label=f"Kp={Kp:g}")
ax[0].legend(fontsize=8)
tt = np.linspace(0, 0.6, 3001)
P_sonuclari = {}
for Kp in [5, 17.7, 50, 200]:
    T = ct.feedback(Kp * G, 1)
    _, y = ct.step_response(T, tt)
    ax[1].plot(tt, y, label=f"Kp={Kp:g}")
    P_sonuclari[str(Kp)] = basamak_olcutleri(tt, y, 1.0)
ax[1].set(xlabel="t [s]", ylabel="θ / θ_ref", title="P denetleyici: birim basamak (doğrusal)")
ax[1].legend()
fig.tight_layout(); fig.savefig(CIKTI / "02_routh_kokyer_P.png"); plt.close(fig)
sonuc["P_basamak"] = P_sonuclari

# ------------------------------------------------ 3. P / PD / PID karşılaştırması (doğrusal)
# P: zeta = 0.7 olacak Kp (indirgenmiş: s^2 + pm s + a Kp)
Kp_P = (pm / (2 * 0.7)) ** 2 / a
# PD: wn = 40, zeta = 0.8 → a Kd = 2 zeta wn − pm,  a Kp = wn^2
Kd_PD = (2 * 0.8 * 40 - pm) / a
Kp_PD = 40 ** 2 / a
# PID: kutup yerleştirme (wn = 30 rad/s, zeta = 0.8, üçüncü kutup −30)
# Tasarım ölçütleri (ilk öneri, grupça değiştirilebilir): aşım ≤ %5, yerleşme (±%2) ≤ 0.25 s,
# basamak bozucuda kalıcı hata 0, 45° harekette |Va| ≤ 12 V.
pid1 = kutup_yerlestirme_PID(p, wn=30.0, zeta=0.8, alfa=1.0)          # beta = 1: klasik
pid = PID(pid1.Kp, pid1.Ki, pid1.Kd, beta=0.0)                          # beta = 0: I-PD (öneri)
tasarimlar = {
    "P": PID(Kp=Kp_P, Ki=0.0, Kd=0.0),
    "PD": PID(Kp=Kp_PD, Ki=0.0, Kd=Kd_PD),
    "PID (β=1)": pid1,
    "PID (β=0, I-PD)": pid,
}
fig, ax = plt.subplots(1, 2, figsize=(11, 4))
tt = np.linspace(0, 1.0, 4001)
karsilastirma = {}
for ad, c in tasarimlar.items():
    T_r, T_d = kapali_cevrim(p, c)
    _, y = ct.step_response(T_r, tt)
    _, yd = ct.step_response(T_d, tt)
    ax[0].plot(tt, y, label=ad)
    ax[1].plot(tt, np.rad2deg(yd * 0.5), label=ad)
    m = basamak_olcutleri(tt, y, 1.0)
    m.update(Kp=c.Kp, Ki=c.Ki, Kd=c.Kd, beta=c.beta,
             kapali_kutuplar=[complex(v) for v in T_r.poles() if abs(v) < 1e4],
             bozucu_kalici_sapma_derece=float(np.rad2deg(yd[-1] * 0.5)))
    karsilastirma[ad] = m
ax[0].set(xlabel="t [s]", ylabel="θ / θ_ref", title="Referans basamağı (doğrusal, doyma yok)")
ax[1].set(xlabel="t [s]", ylabel="sapma [°]", title="Kol miline 0.5 N·m basamak bozucu moment")
ax[0].legend(); ax[1].legend()
fig.tight_layout(); fig.savefig(CIKTI / "03_P_PD_PID_karsilastirma.png"); plt.close(fig)
sonuc["karsilastirma_dogrusal"] = {
    k: {kk: ([str(x) for x in vv] if kk == "kapali_kutuplar" else float(vv)) for kk, vv in v.items()}
    for k, v in karsilastirma.items()}

# ------------------------------------------------ 4. doğrusal olmayan: ±12 V doyma + bozucu
fig, ax = plt.subplots(3, 1, figsize=(10, 9), sharex=True)
benzetimler = {}
senaryolar = [
    ("PID β=0 (öneri), ±12 V", pid, dict(doyma=True)),
    ("P, ±12 V", tasarimlar["P"], dict(doyma=True)),
    ("PID β=1, ±12 V, anti-windup YOK", PID(pid1.Kp, pid1.Ki, pid1.Kd, beta=1.0, anti_windup=False), dict(doyma=True)),
    ("PID β=1, ±12 V, anti-windup VAR", pid1, dict(doyma=True)),
    ("PID β=1, doyma yok (ideal)", pid1, dict(doyma=False)),
]
for ad, c, kw in senaryolar:
    r = benzet(p, c, hedef_derece=45.0, t_son=2.0, bozucu_Nm=0.5, bozucu_t=1.0, **kw)
    ax[0].plot(r["t"], r["theta_deg"], label=ad)
    ax[1].plot(r["t"], r["u"], label=ad)
    ax[2].plot(r["t"], r["i"], label=ad)
    m = basamak_olcutleri(r["t"], r["theta_deg"], 45.0, t_bitis=1.0)
    m["bozucu_sonrasi_son_hata_derece"] = float(45.0 - r["theta_deg"][-1])
    m["max_akim_A"] = float(np.max(np.abs(r["i"])))
    m["max_gerilim_V"] = float(np.max(np.abs(r["u"])))
    benzetimler[ad] = {k: float(v) for k, v in m.items()}
ax[0].axhline(45, color="k", lw=0.6, ls=":")
ax[0].axvline(1.0, color="gray", lw=0.6, ls="--")
ax[0].set(ylabel="kol açısı [°]", title="45° adım + t=1 s'de 0.5 N·m bozucu (RK4, dt=0.1 ms)")
ax[1].set(ylabel="Va [V]", ylim=(-30, 60)); ax[2].set(ylabel="i [A]", xlabel="t [s]")
ax[0].legend(fontsize=8)
fig.tight_layout(); fig.savefig(CIKTI / "04_doyma_bozucu_benzetim.png"); plt.close(fig)
sonuc["benzetim_45derece"] = benzetimler

(CIKTI / "sonuclar.json").write_text(json.dumps(sonuc, indent=2, ensure_ascii=False, default=str),
                                     encoding="utf-8")
print(json.dumps({k: sonuc[k] for k in ["acik_cevrim", "routh_P", "karsilastirma_dogrusal",
                                        "benzetim_45derece", "P_basamak"]},
                 indent=1, ensure_ascii=False, default=str))
