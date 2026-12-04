"""Robot kol eklemi — DC motor konum kontrolü: parametreli arayüz (İSKELET, ilk sürüm).

Çalıştırma:   python arayuz.py
Gerekenler:   numpy, matplotlib  (python-control GEREKMEZ; hocanın bilgisayarında az kurulum)
              pip install numpy matplotlib

Sürgülerle PID kazançları, referans ağırlığı beta, hedef açı, dişli oranı, kol kütlesi,
gerilim sınırı ve bozucu moment değiştirilir; grafikler ve ölçütler anında yenilenir.
Hesabın tamamı model.py'dedir; bu dosya yalnız ekrandır.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider, CheckButtons, Button

sys.path.insert(0, str(Path(__file__).resolve().parent))
from model import Parametreler, PID, benzet, basamak_olcutleri, payda_motor  # noqa: E402

ONERI = dict(Kp=64.25, Ki=741.4, Kd=0.746, beta=0.0)  # analiz.py: wn=30, zeta=0.8, alfa=1


def kapali_kutuplar(p: Parametreler, c: PID) -> np.ndarray:
    """s·[s·payda_motor] + (K/N)(Kd s^2 + Kp s + Ki) = 0  (PID'li karakteristik denklem)."""
    d = np.append(payda_motor(p), 0.0)          # s·[(Jeq s+b)(Ls+R)+K^2]
    d = np.append(d, 0.0)                        # × s (integral)
    kn = p.K / p.N
    d[-3:] += kn * np.array([c.Kd, c.Kp, c.Ki])
    return np.roots(d)


class Arayuz:
    def __init__(self):
        self.fig = plt.figure(figsize=(13, 8))
        self.fig.canvas.manager.set_window_title("Robot kol eklemi — DC motor PID konum kontrolü") \
            if hasattr(self.fig.canvas, "manager") and self.fig.canvas.manager else None
        gs = self.fig.add_gridspec(3, 2, left=0.06, right=0.97, top=0.91, bottom=0.42,
                                   width_ratios=[2.2, 1], hspace=0.45, wspace=0.18)
        self.ax_aci = self.fig.add_subplot(gs[0:2, 0])
        self.ax_u = self.fig.add_subplot(gs[2, 0], sharex=self.ax_aci)
        self.ax_kutup = self.fig.add_subplot(gs[0:2, 1])
        self.ax_metin = self.fig.add_subplot(gs[2, 1]); self.ax_metin.axis("off")

        tanim = [  # (ad, etiket, min, max, başlangıç)
            ("Kp", "Kp [V/rad]", 0.0, 200.0, ONERI["Kp"]),
            ("Ki", "Ki [V/(rad·s)]", 0.0, 2000.0, ONERI["Ki"]),
            ("Kd", "Kd [V·s/rad]", 0.0, 3.0, ONERI["Kd"]),
            ("beta", "β (ref. ağırlığı)", 0.0, 1.0, ONERI["beta"]),
            ("hedef", "Hedef açı [°]", 5.0, 180.0, 45.0),
            ("N", "Dişli oranı N", 5.0, 200.0, 50.0),
            ("m", "Kol kütlesi [kg]", 0.02, 1.0, 0.10),
            ("V", "Gerilim sınırı [V]", 3.0, 24.0, 12.0),
            ("bozucu", "Bozucu moment [N·m]", 0.0, 3.0, 0.5),
        ]
        self.s: dict[str, Slider] = {}
        for i, (ad, etiket, a, b, v0) in enumerate(tanim):
            sutun, satir = divmod(i, 5)
            ax = self.fig.add_axes([0.13 + sutun * 0.47, 0.32 - satir * 0.055, 0.25, 0.03])
            self.s[ad] = Slider(ax, etiket, a, b, valinit=v0)
            self.s[ad].on_changed(self.guncelle)
        ax_c = self.fig.add_axes([0.55, 0.03, 0.17, 0.09])
        self.chk = CheckButtons(ax_c, ["Gerilim doyması", "Anti-windup"], [True, True])
        self.chk.on_clicked(self.guncelle)
        ax_b = self.fig.add_axes([0.78, 0.05, 0.17, 0.05])
        self.btn = Button(ax_b, "Önerilen PID'ye dön")
        self.btn.on_clicked(self.oneriye_don)
        self.son = None
        self.guncelle()

    def oneriye_don(self, _=None):
        for k, v in ONERI.items():
            self.s[k].set_val(v)

    def guncelle(self, _=None):
        p = Parametreler(N=self.s["N"].val, m_kol=self.s["m"].val, V_max=self.s["V"].val)
        doyma, aw = self.chk.get_status()
        c = PID(Kp=self.s["Kp"].val, Ki=self.s["Ki"].val, Kd=self.s["Kd"].val,
                beta=self.s["beta"].val, anti_windup=aw)
        hedef = self.s["hedef"].val
        kutup = kapali_kutuplar(p, c)
        kararli = bool(np.all(kutup.real < 0))
        r = benzet(p, c, hedef_derece=hedef, t_son=2.0, dt=1e-4,
                   bozucu_Nm=self.s["bozucu"].val, bozucu_t=1.0, doyma=doyma)
        m = basamak_olcutleri(r["t"], r["theta_deg"], hedef, t_bitis=1.0)
        self.son = {"r": r, "m": m, "kutup": kutup, "kararli": kararli}

        a = self.ax_aci; a.clear()
        a.plot(r["t"], r["theta_deg"], lw=1.8, label="kol açısı")
        a.axhline(hedef, color="k", ls=":", lw=0.8, label="hedef")
        a.axvline(1.0, color="gray", ls="--", lw=0.8, label="bozucu başlar")
        a.set(ylabel="açı [°]", title="Basamak yanıtı (t=1 s'de bozucu moment)")
        a.grid(True); a.legend(loc="lower right", fontsize=8)
        u = self.ax_u; u.clear()
        u.plot(r["t"], r["u"], color="C1"); u.set(xlabel="t [s]", ylabel="Va [V]"); u.grid(True)
        k = self.ax_kutup; k.clear()
        yakin = kutup[np.abs(kutup) < 1e4]
        k.plot(yakin.real, yakin.imag, "x", ms=10, mew=2, color="C3" if not kararli else "C2")
        k.axvline(0, color="k", lw=0.8); k.axhline(0, color="k", lw=0.8)
        k.set(xlabel="Re", ylabel="Im", title="Kapalı çevrim kutupları\n(≈−1.45·10⁶ elektriksel kutup gösterilmiyor)")
        k.grid(True)
        t = self.ax_metin; t.clear(); t.axis("off")

        def bicim(x, birim):
            return "yerleşmedi" if not np.isfinite(x) else f"{x:.3f} {birim}"
        satirlar = [
            "KARARLI" if kararli else "KARARSIZ (sağ yarı düzlemde kutup var)",
            f"Aşım: %{m['asim_yuzde']:.1f}",
            f"Yükselme (%10–90): {bicim(m['yukselme_s'], 's')}",
            f"Yerleşme (±%2): {bicim(m['yerlesme_s'], 's')}",
            f"Bozucu sonrası hata: {hedef - r['theta_deg'][-1]:.3f}°",
            f"En büyük akım: {np.max(np.abs(r['i'])):.2f} A",
        ]
        t.text(0, 1, "\n".join(satirlar), va="top", fontsize=10, family="monospace",
               color="C2" if kararli else "C3")
        self.fig.canvas.draw_idle()


def main():
    Arayuz()
    plt.show()


if __name__ == "__main__":
    main()
