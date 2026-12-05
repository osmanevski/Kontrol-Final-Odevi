"""Arayüzü pencere açmadan (Agg) programla sürer, ekran görüntülerini kaydeder ve basit denetimler yapar.

Çalıştırma: .venv/bin/python kod/arayuz_test.py
python-control ve scipy bilerek engellenir: arayüz yalnız numpy + matplotlib ile çalışmalı.
"""
import sys
from pathlib import Path

sys.modules["control"] = None   # import edilirse ImportError
sys.modules["scipy"] = None
import matplotlib
matplotlib.use("Agg")
sys.path.insert(0, str(Path(__file__).resolve().parent))
import arayuz  # noqa: E402

CIKTI = Path(__file__).resolve().parent.parent / "cikti"
a = arayuz.Arayuz()
m = a.son["m"]
assert m["algilama_sayisi"] == 1 and not m["yanlis_alarm"], m
assert a.son["routh"]["kararli"] and a.son["rho"] < 1
a.fig.savefig(CIKTI / "15_arayuz_temas_oneri.png", dpi=90)
print("öneri: gecikme %.1f ms, tepe %.2f N·m, kalıcı %.2f N·m" %
      (m["algilama_gecikmesi_ms"], m["tepe_temas_Nm"], m["kalici_temas_Nm"]))

# saf PID: algılamayı kapat
a.chk.set_active(arayuz.KUTU.index("Algılama + empedans"))
m2 = a.son["m"]
assert m2["algilama_sayisi"] == 0 and m2["kalici_temas_Nm"] > 3 * m["kalici_temas_Nm"]
a.fig.savefig(CIKTI / "16_arayuz_saf_PID.png", dpi=90)
print("saf PID: tepe %.2f N·m, kalıcı %.2f N·m" % (m2["tepe_temas_Nm"], m2["kalici_temas_Nm"]))

# kararsız örnek: B_d ayrık sınırın üstünde
a.oneriye_don()
assert a.son["m"]["algilama_sayisi"] == 1, "öneriye dönüş algılamayı geri açmalı"
a.s["B_d"].set_val(12.0)
assert a.son["rho"] > 1, a.son["rho"]
a.fig.savefig(CIKTI / "17_arayuz_kararsiz_Bd.png", dpi=90)
print("B_d = 12: |z|max = %.3f, Routh %s" % (a.son["rho"], a.son["routh"]["kararli"]))

# serbest hareket: duvar kapalı, yanlış alarm olmamalı
a.oneriye_don()
a.chk.set_active(arayuz.KUTU.index("Duvar var"))
m3 = a.son["m"]
assert m3["algilama_sayisi"] == 0, m3
a.fig.savefig(CIKTI / "18_arayuz_serbest.png", dpi=90)
print("serbest: en büyük |r̂| %.2f N·m, algılama yok" % m3["tepe_r_hat_Nm"])

# öneriye dönüş bütün değerleri geri getirir
a.s["K_d"].set_val(30); a.s["esik"].set_val(2.0)
a.oneriye_don()
for k, v in arayuz.ONERI.items():
    assert abs(a.s[k].val - v) < 1e-9, k
assert list(a.chk.get_status()) == arayuz.KUTU_ONERI
print("arayüz testi geçti")
