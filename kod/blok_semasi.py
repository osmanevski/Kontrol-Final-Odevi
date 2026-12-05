"""Bütün sistemin blok şeması: cikti/14_blok_semasi.png (matplotlib ile çizilir, pencere açmaz).

Çalıştırma: .venv/bin/python kod/blok_semasi.py
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle

KOK = Path(__file__).resolve().parent.parent
fig, ax = plt.subplots(figsize=(15, 8.2))
ax.set_xlim(0, 150); ax.set_ylim(0, 82); ax.axis("off")


def kutu(x, y, w, h, metin, renk="#eef3fb", kenar="#2b4c7e", fs=8.5):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.4", fc=renk, ec=kenar, lw=1.3))
    ax.text(x + w / 2, y + h / 2, metin, ha="center", va="center", fontsize=fs)
    return (x, y, w, h)


def ok(x1, y1, x2, y2, metin=None, dx=0, dy=1.2, renk="k", fs=8):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="-|>", color=renk, lw=1.1, shrinkA=0, shrinkB=0))
    if metin:
        ax.text((x1 + x2) / 2 + dx, (y1 + y2) / 2 + dy, metin, ha="center", va="bottom", fontsize=fs, color=renk)


def cizgi(noktalar, renk="k", ls="-"):
    xs, ys = zip(*noktalar)
    ax.plot(xs, ys, color=renk, lw=1.1, ls=ls)


def toplam(x, y, isaretler):
    ax.add_patch(Circle((x, y), 1.8, fc="white", ec="k", lw=1.1))
    for (dx, dy, s) in isaretler:
        ax.text(x + dx, y + dy, s, fontsize=9, ha="center", va="center")


# ------------------------------------------------ çerçeveler
ax.add_patch(FancyBboxPatch((1, 30), 64, 50, boxstyle="round,pad=0.3", fc="none", ec="#999", ls="--"))
ax.text(3, 78, "Sayısal denetleyici (Ts = 1 ms)", fontsize=9, color="#555")
ax.add_patch(FancyBboxPatch((70, 30), 78, 50, boxstyle="round,pad=0.3", fc="none", ec="#999", ls="--"))
ax.text(72, 78, "Fiziksel sistem (RK4, dt = 0.1 ms)", fontsize=9, color="#555")

# ------------------------------------------------ denetleyici
kutu(4, 62, 27, 11, "Konum modu: I-PD\nVa = Kp(β·θ_ref − θ) + Ki∫e dt − Kd·ω\n(anti-windup kenetleme)", fs=8)
kutu(4, 40, 27, 13, "Empedans modu\nτ = K_d(θ_eq − θ) − B_d·ω + τ₀e^(−t/T_b)\n|τ| ≤ τ_lim,  Va = R·τ/(N·K)\nθ_eq = θ_c + Δ", fs=8)
# anahtar
kutu(37, 52, 8, 10, "Anahtar\nS\n(mod)", renk="#fff4e0", kenar="#b36b00")
kutu(50, 52, 10, 10, "Doyma\n±V_max\n+ z⁻¹\n(1 örnek)", fs=8)
ax.text(1.5, 67.5, "θ_ref", fontsize=9)
ok(1.5, 66, 4, 66)
ok(31.4, 67.5, 37, 60.5, "0", dx=1, dy=0.5)
ok(31.4, 46.5, 37, 53.5, "1", dx=1.5, dy=-2.5)
ok(45.4, 57, 50, 57)
ok(60.4, 57, 72, 57, "Va", dx=0, dy=0.8)

# ------------------------------------------------ fiziksel sistem
kutu(72, 52, 18, 10, "Motor (L ≈ 0)\ni = (Va − K·N·ω)/R\nτ_m = N·K·i", fs=8)
toplam(97, 57, [(-2.6, 1.6, "+"), (1.2, -3.2, "−")])
ok(90.4, 57, 95.2, 57, "τ_m", dy=0.8)
kutu(103, 52, 15, 10, "1 / (J_a s + b_a)\nkol + dişli\n(kol miline indirgenmiş)", fs=8)
ok(98.8, 57, 103, 57)
kutu(126, 52, 8, 10, "1/s", fs=10)
ok(118.4, 57, 126, 57, "ω", dy=0.8)
ok(134.4, 57, 147, 57, "θ", dy=0.8)
# duvar
kutu(112, 34, 24, 10, "Duvar (θ > θ_w iken)\nτ_e = max(0, k_e(θ − θ_w) + b_e·ω)", renk="#fde9e7", kenar="#a33")
cizgi([(141, 57), (141, 39), (136.4, 39)])
ok(112, 39, 97, 39); ok(97, 39, 97, 55.2, "τ_e", dx=2.5, dy=-6)
ax.plot(141, 57, "ko", ms=3)
# zıt EMK (motor bloğunun içinde) — ω motor bloğuna
cizgi([(122, 57), (122, 66), (81, 66)], renk="#555")
ok(81, 66, 81, 62.4, renk="#555")
ax.text(101, 67, "ω (zıt EMK)", fontsize=8, color="#555")
ax.plot(122, 57, "o", color="#555", ms=3)

# ------------------------------------------------ ölçüm ve gözlemci
ax.text(92, 25.5, "ölçüm: θ, ω + gürültü (σ_ω),  i + gürültü (σ_i)", fontsize=8, color="#1b5e20")
cizgi([(141, 39), (141, 22), (66, 22)], renk="#1b5e20")
cizgi([(81, 52), (81, 20), (66, 20)], renk="#1b5e20", ls="--")
ax.text(82, 46, "i", fontsize=9, color="#1b5e20")
kutu(38, 14, 26, 12, "Momentum gözlemcisi\nr̂ = K_O[∫(τ_m − b̂ω − r̂)dt − Ĵω]\n⇒ r̂ = K_O/(s+K_O)·τ_e  (model doğruysa)",
     renk="#e8f5e9", kenar="#1b5e20", fs=8)
ok(66, 21, 64.4, 21, renk="#1b5e20")
kutu(6, 14, 26, 12, "Algılama mantığı\n|r̂| > eşik, en az t_min → mod = 1, θ_c = θ\n|r̂| < 0.4·eşik, t_min (t_bekle sonra) → mod = 0\nintegral yeniden kurulur (pürüzsüz)",
     renk="#fff4e0", kenar="#b36b00", fs=7.5)
ok(38, 20, 32.4, 20, "r̂", dy=0.8, renk="#1b5e20")
cizgi([(22, 26.4), (22, 36.5), (41, 36.5)], renk="#b36b00")
ok(41, 36.5, 41, 51.6, renk="#b36b00")
ax.text(42, 43, "mod", fontsize=8, color="#b36b00")
ok(10, 26.4, 10, 39.6, "θ_c", dx=-2.5, dy=0, renk="#b36b00")
# geri beslemeler θ, ω denetleyiciye
cizgi([(66, 22), (66, 33), (27, 33)], renk="#1b5e20")
ok(27, 33, 27, 39.6, renk="#1b5e20")
cizgi([(66, 34), (66, 75), (16, 75)], renk="#1b5e20")
ok(16, 75, 16, 73.4, renk="#1b5e20")
ax.text(40, 76, "θ, ω (ölçülen)", fontsize=8, color="#1b5e20")

ax.text(75, 5, "Gösterim: kalın kutular blok; yeşil çizgiler ölçüm; turuncu mantık. Bütün büyüklükler kol miline indirgenmiş:\n"
        "J_a = J_eq·N², b_a = b·N²; zıt EMK sönümü b_emk = K²N²/R motor bloğunun içinde.", fontsize=8, color="#444", ha="center")
fig.tight_layout()
out = KOK / "cikti" / "14_blok_semasi.png"
fig.savefig(out, dpi=140); print(out)
