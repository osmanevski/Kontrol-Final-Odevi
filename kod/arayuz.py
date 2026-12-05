"""Tek eklemli temas reaksiyonlu robot kol: parametreli arayüz (ikinci tur).

Çalıştırma:   python arayuz.py
Gerekenler:   numpy, matplotlib  (python-control ve scipy GEREKMEZ; hocanın bilgisayarında az kurulum)
              pip install numpy matplotlib

Birinci turun PID sürgüleri (Kp, Ki, Kd, β, hedef açı, dişli, kol kütlesi, gerilim sınırı) aynen
duruyor; "Duvar var" kapalıyken arayüz serbest hareketi gösterir. İkinci turda eklenenler:
duvar açısı ve sertliği, gözlemci bant genişliği, eşik ve en kısa süre, empedans K_d / B_d, moment
sınırı ve itme payı. Hesabın tamamı model.py ve temas.py'dedir; bu dosya yalnız ekrandır.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider, CheckButtons, Button

sys.path.insert(0, str(Path(__file__).resolve().parent))
from model import Parametreler, PID, payda_motor  # noqa: E402
from temas import (Duvar, Gozlemci, Empedans, benzet_temas, temas_olcutleri,  # noqa: E402
                   routh_empedans, ayrik_spektral_yaricap)

TS = 1e-3
# Öneriler: PID → analiz.py (wn=30, ζ=0.8, α=1, β=0); temas → temas.py varsayılanları
ONERI = dict(Kp=64.25, Ki=741.4, Kd=0.746, beta=0.0, hedef=45.0, N=50.0, m=0.10, V=12.0,
             duvar=Duvar().aci_deg, log_ke=math.log10(Duvar().k_e), K_O=Gozlemci().K_O,
             esik=Gozlemci().esik, t_min=Gozlemci().t_min * 1e3, J_hata=Gozlemci().J_hata * 100,
             K_d=Empedans().K_d, B_d=Empedans().B_d, tau_lim=Empedans().tau_lim, itme=Empedans().itme_deg)
KUTU = ["Duvar var", "Algılama + empedans", "Konum moduna dön", "Pürüzsüz geçiş", "Anti-windup", "Ölçüm gürültüsü"]
KUTU_ONERI = [True, True, True, True, True, True]


def kapali_kutuplar(p: Parametreler, c: PID) -> np.ndarray:
    """Serbest hareket (konum modu) PID'li karakteristik denklem kökleri (birinci tur)."""
    d = np.append(payda_motor(p), 0.0)
    d = np.append(d, 0.0)
    d[-3:] += p.K / p.N * np.array([c.Kd, c.Kp, c.Ki])
    return np.roots(d)


class Arayuz:
    def __init__(self):
        self.fig = plt.figure(figsize=(15, 9.5))
        if getattr(self.fig.canvas, "manager", None):
            self.fig.canvas.manager.set_window_title("Tek eklemli temas reaksiyonlu robot kol")
        gs = self.fig.add_gridspec(4, 2, left=0.06, right=0.98, top=0.96, bottom=0.36,
                                   width_ratios=[2.6, 1], height_ratios=[3, 3, 1.2, 2], hspace=0.35, wspace=0.12)
        self.ax_aci = self.fig.add_subplot(gs[0, 0])
        self.ax_tau = self.fig.add_subplot(gs[1, 0], sharex=self.ax_aci)
        self.ax_mod = self.fig.add_subplot(gs[2, 0], sharex=self.ax_aci)
        self.ax_u = self.fig.add_subplot(gs[3, 0], sharex=self.ax_aci)
        self.ax_metin = self.fig.add_subplot(gs[:, 1]); self.ax_metin.axis("off")

        tanim = [  # (ad, etiket, min, max)
            ("Kp", "Kp [V/rad]", 0.0, 200.0), ("Ki", "Ki [V/(rad·s)]", 0.0, 2000.0),
            ("Kd", "Kd [V·s/rad]", 0.0, 3.0), ("beta", "β (ref. ağırlığı)", 0.0, 1.0),
            ("hedef", "Hedef açı [°]", 5.0, 120.0), ("N", "Dişli oranı N", 10.0, 200.0),
            ("m", "Kol kütlesi [kg]", 0.02, 1.0), ("V", "Gerilim sınırı [V]", 3.0, 24.0),
            ("duvar", "Duvar açısı θ_w [°]", 5.0, 110.0), ("log_ke", "Duvar sertliği k_e [N·m/rad]", 1.0, 5.0),
            ("K_O", "Gözlemci K_O [rad/s]", 10.0, 500.0), ("esik", "Algılama eşiği [N·m]", 0.1, 3.0),
            ("t_min", "En kısa süre t_min [ms]", 0.0, 20.0), ("J_hata", "Gözlemci Ĵ hatası [%]", -30.0, 30.0),
            ("K_d", "K_d [N·m/rad]", 0.5, 50.0), ("B_d", "B_d [N·m·s/rad]", 0.0, 15.0),
            ("tau_lim", "Moment sınırı τ_lim [N·m]", 0.1, 5.0), ("itme", "İtme payı Δ [°]", 0.0, 15.0),
        ]
        self.s: dict[str, Slider] = {}
        for i, (ad, etiket, a, b) in enumerate(tanim):
            sutun, satir = divmod(i, 6)
            ax = self.fig.add_axes([0.12 + sutun * 0.28, 0.285 - satir * 0.044, 0.13, 0.024])
            self.s[ad] = Slider(ax, etiket, a, b, valinit=ONERI[ad])
            self.s[ad].label.set_fontsize(8); self.s[ad].valtext.set_fontsize(8)
            self.s[ad].on_changed(self.guncelle)
        ax_c = self.fig.add_axes([0.86, 0.08, 0.13, 0.21])
        self.chk = CheckButtons(ax_c, KUTU, KUTU_ONERI)
        for t in self.chk.labels:
            t.set_fontsize(8)
        self.chk.on_clicked(self.guncelle)
        ax_b = self.fig.add_axes([0.86, 0.02, 0.13, 0.045])
        self.btn = Button(ax_b, "Önerilen değerlere dön")
        self.btn.label.set_fontsize(8)
        self.btn.on_clicked(self.oneriye_don)
        self.son = None
        self._toplu = False
        self.guncelle()

    # ------------------------------------------------------------ olaylar
    def oneriye_don(self, _=None):
        self._toplu = True          # her sürgü için ayrı benzetim koşmasın
        for k, v in ONERI.items():
            self.s[k].set_val(v)
        for i, (durum, istenen) in enumerate(zip(self.chk.get_status(), KUTU_ONERI)):
            if durum != istenen:
                self.chk.set_active(i)
        self._toplu = False
        self.guncelle()

    def degerler(self):
        v = {k: s.val for k, s in self.s.items()}
        kutu = dict(zip(KUTU, self.chk.get_status()))
        p = Parametreler(N=v["N"], m_kol=v["m"], V_max=v["V"])
        c = PID(Kp=v["Kp"], Ki=v["Ki"], Kd=v["Kd"], beta=v["beta"], anti_windup=kutu["Anti-windup"])
        d = Duvar(acik=kutu["Duvar var"], aci_deg=v["duvar"], k_e=10 ** v["log_ke"])
        g = Gozlemci(K_O=v["K_O"], esik=v["esik"], t_min=v["t_min"] / 1e3, J_hata=v["J_hata"] / 100)
        e = Empedans(algila=kutu["Algılama + empedans"], K_d=v["K_d"], B_d=v["B_d"], tau_lim=v["tau_lim"],
                     itme_deg=v["itme"], geri_don=kutu["Konum moduna dön"], puruzsuz=kutu["Pürüzsüz geçiş"])
        return p, c, d, g, e, v["hedef"], kutu["Ölçüm gürültüsü"]

    def guncelle(self, _=None):
        if self._toplu:
            return
        self.s["log_ke"].valtext.set_text(f"{10 ** self.s['log_ke'].val:.0f}")
        p, c, d, g, e, hedef, gurultu = self.degerler()
        s = benzet_temas(p, c, d, g, e, ref=hedef, t_son=1.0, Ts=TS, gurultu=gurultu)
        m = temas_olcutleri(s, d)
        kutup = kapali_kutuplar(p, c)
        serbest_kararli = bool(np.all(kutup.real < 0))
        rr = routh_empedans(p, d, e, 1.5 * TS)
        rho = ayrik_spektral_yaricap(p, d, e, TS)
        self.son = {"s": s, "m": m, "routh": rr, "rho": rho, "serbest_kararli": serbest_kararli}
        t_alg = [o[0] for o in s["olaylar"] if o[1] == "temas algılandı"]
        t_bit = [o[0] for o in s["olaylar"] if o[1] == "temas bitti"]

        a = self.ax_aci; a.clear()
        a.plot(s["t"], s["theta_deg"], lw=1.6, label="kol açısı")
        a.axhline(hedef, color="k", ls=":", lw=0.8, label="hedef")
        if d.acik:
            a.axhline(d.aci_deg, color="C3", ls="--", lw=1, label="duvar θ_w")
        a.set(ylabel="açı [°]", title="Kol açısı"); a.legend(loc="lower right", fontsize=7)
        a = self.ax_tau; a.clear()
        a.plot(s["t"], s["tau_e"], lw=1.4, label="gerçek temas momenti τ_e")
        a.plot(s["tk"], s["r_hat"], lw=0.9, color="C3", label="gözlemci tahmini r̂")
        a.axhline(g.esik, color="C3", ls=":", lw=0.8, label="eşik")
        for t_ in t_alg:
            a.axvline(t_, color="k", ls="-.", lw=0.9)
        if t_alg:
            a.plot([], [], "k-.", lw=0.9, label="algılama anı")
        a.set(ylabel="moment [N·m]", title="Tahmin edilen ve gerçek temas momenti")
        a.legend(loc="upper right", fontsize=7)
        a = self.ax_mod; a.clear()
        a.step(s["tk"], s["mod"], where="post", color="C1")
        a.set(ylabel="mod", yticks=[0, 1], yticklabels=["konum", "empedans"], ylim=(-0.3, 1.3))
        a = self.ax_u; a.clear()
        a.plot(s["t"], s["u"], color="C2"); a.set(xlabel="t [s]", ylabel="Va [V]")
        for ax_ in (self.ax_aci, self.ax_tau, self.ax_mod, self.ax_u):
            ax_.grid(True)
        for ax_ in (self.ax_aci, self.ax_tau, self.ax_mod):
            plt.setp(ax_.get_xticklabels(), visible=False)

        def f(x, fmt="{:.2f}", yok="—"):
            return yok if x is None or not np.isfinite(x) else fmt.format(x)
        temas_kararli = rr["kararli"] and rho < 1
        satirlar = [
            "SERBEST HAREKET (konum modu)",
            "  PID kutupları: " + ("KARARLI" if serbest_kararli else "KARARSIZ"),
            "",
            "TEMAS",
            f"  temas başlangıcı  : {f(m['t_temas_s'] * 1e3, '{:.1f} ms')}",
            f"  algılama          : {f(m['t_algilama_s'] * 1e3, '{:.1f} ms')}",
            f"  algılama gecikmesi: {f(m['algilama_gecikmesi_ms'], '{:.1f} ms')}",
            f"  algılama sayısı   : {m['algilama_sayisi']}" + ("  (YANLIŞ ALARM)" if m["yanlis_alarm"] else ""),
            f"  tepe τ_e          : {m['tepe_temas_Nm']:.2f} N·m",
            f"  son 0.1 s ort. τ_e: {m['kalici_temas_Nm']:.2f} N·m",
            f"  en büyük |r̂|      : {m['tepe_r_hat_Nm']:.2f} N·m",
            f"  en büyük |Va|, |i|: {m['max_gerilim_V']:.1f} V, {m['max_akim_A']:.2f} A",
            "",
            "EMPEDANS MODU KARARLILIĞI",
            "(temasta, doğrusal model)",
            f"  Routh (Padé, T = 1.5 ms): {'KARARLI' if rr['kararli'] else 'KARARSIZ'}",
            f"    K_d sınırı: {rr['Kd_max']:.0f} N·m/rad",
            f"    B_d sınırı: {rr['Bd_max_a2']:.2f} N·m·s/rad",
            f"    k_e sınırı: {f(rr['ke_max'], '{:.3g} N·m/rad', 'yok (B_d ≤ b_t)')}",
            f"  Ayrık kesin model |z|max: {rho:.3f}",
            "  → " + ("KARARLI" if temas_kararli else "KARARSIZ"),
        ]
        if t_bit:
            satirlar.insert(8, f"  temas bitti       : {t_bit[0] * 1e3:.0f} ms")
        t = self.ax_metin; t.clear(); t.axis("off")
        t.text(0, 1, "\n".join(satirlar), va="top", fontsize=8.5, family="monospace",
               color="C2" if (serbest_kararli and temas_kararli) else "C3")
        self.fig.canvas.draw_idle()


def main():
    Arayuz()
    plt.show()


if __name__ == "__main__":
    main()
