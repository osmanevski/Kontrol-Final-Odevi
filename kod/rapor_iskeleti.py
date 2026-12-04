"""Word rapor başlık iskeletini üretir: rapor/Kontrol-Final-Raporu-ISKELET.docx
Her başlığın altında gri italik "ne yazılacak" notu var; metin grubun kendisi tarafından yazılacak."""
from pathlib import Path
from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

KOK = Path(__file__).resolve().parent.parent
d = Document()
st = d.styles["Normal"]; st.font.name = "Times New Roman"; st.font.size = Pt(12)

def not_(metin):
    p = d.add_paragraph(); r = p.add_run(metin); r.italic = True
    r.font.color.rgb = RGBColor(0x80, 0x80, 0x80); r.font.size = Pt(10)

t = d.add_paragraph(); t.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = t.add_run("KONTROL SİSTEMLERİ DÖNEM SONU ÖDEVİ\nDC Motorla Sürülen Tek Eklemli Robot Kolun PID ile Konum Kontrolü")
r.bold = True; r.font.size = Pt(14)
not_("[Kapak: grup üyeleri, numaralar, ders, öğretim üyesi, tarih. Sistem adı hocaya bildirilen adla aynı olmalı.]")

bolumler = [
    ("Özet", "Sistem, amaç, yöntem (model → Routh/kök-yer → PID), ana sayısal sonuç (aşım, yerleşme, bozucu hatası). 150–200 kelime; en son yazılır."),
    ("1. Giriş", "Robot kol eklemlerinde konum kontrolünün önemi; neden DC motor + PID. Literatürden 3–4 kaynakla bağla."),
    ("2. Literatür Taraması", "En az 20 çalışma, her biri 'kim, ne yöntem, ne sonuç' (2–3 cümle) ve [n] numarasıyla. Gruplar: DC motor PID ayarlama; robot manipülatör kontrolü; PID ayarlama yöntemleri; anti-windup/sürtünme/parametre tanılama. Aday liste: kaynakca/Kaynakca-Adaylari.md. HER makale indirilip okunmadan yazılmaz."),
    ("3. Sistemin Tanımı, Amacı ve Sınırları", None),
    ("3.1 Amaç ve tasarım ölçütleri", "Kol 45° adımı aşım ≤ %5, yerleşme (±%2) ≤ 0,25 s ile almalı; basamak bozucu momentte kalıcı hata 0; Va ≤ 12 V. (Ölçütler grubun kararı; değişirse tasarım yeniden yapılır.)"),
    ("3.2 Sınırlar ve varsayımlar", "Kol yatay düzlemde (yerçekimi yok); rijit kol ve mil; viskoz sürtünme; dişli boşluğu yok; ±12 V sürücü; elektriksel dinamik hızlı (L/R ≈ 0,7 µs). Motor değerleri CTMS'ten, dişli/kol bizim varsayımımız."),
    ("4. Matematiksel Model", None),
    ("4.1 Elektriksel ve mekanik denklemler", "Kirchhoff + Newton; vize sorusundaki armatür kontrollü DC motor; Jeq = Jm + J_kol/N²; parametre tablosu ve kaynağı."),
    ("4.2 Transfer fonksiyonu ve blok şeması", "Θ(s)/Va(s) = (K/N) / (s[(Jeq s + b)(Ls + R) + K²]); blok şeması (zıt EMK geri beslemesi); sayısal hâli ve kutuplar: 0, −50,8, −1,45·10⁶."),
    ("4.3 Model indirgeme", "L ≈ 0 yaklaşımı: G ≈ 36,4 / (s(s + 50,8)); tam ve indirgenmiş modelin basamak yanıtı farkı < 10⁻⁴ derece (Şekil 1)."),
    ("5. Açık Çevrim Analizi", "Açık çevrimde açı sınırsız artar (s = 0 kutbu, tip-1): konum için geri besleme şart. Şekil 1."),
    ("6. Denetleyici Tasarımı", None),
    ("6.1 P denetleyici: Routh–Hurwitz ve kök-yer", "Routh: 0 < Kp < 2,03·10⁶ (pratikte gerilim sınırı belirler). Kök-yer: iki kutup −25,4'te buluşup sanal eksene paralel ayrılır. Şekil 2."),
    ("6.2 P, PD, PID karşılaştırması", "Ders notlarındaki P/PD/PI/PID etkileri tablosu üslubunda. P ve PD bozucuda kalıcı hata bırakır (2,3° ve 1,9°); PID sıfırlar. Şekil 3."),
    ("6.3 PID'nin kutup yerleştirme ile tasarımı", "(s² + 2ζωn s + ωn²)(s + αωn), ωn = 30, ζ = 0,8, α = 1 → Kp = 64,25, Ki = 741,4, Kd = 0,746. Neden Ziegler–Nichols salınım yöntemi burada pratik değil (kritik kazanç 2·10⁶ V/rad)."),
    ("6.4 Referans ağırlığı (β) ve türevin ölçümden alınması", "β = 1'de integral sıfırı %30 aşım yaratır; β = 0 (I-PD) aynı kutuplarla aşımı %0,3'e indirir."),
    ("7. Benzetim Sonuçları", "Gerilim doyması, anti-windup, bozucu moment; Şekil 4 ve sonuç tablosu (cikti/sonuclar.json'dan)."),
    ("8. Kullanıcı Arayüzü", "Python + matplotlib; sürgüler, grafikler, kararlılık göstergesi; ekran görüntüleri (Şekil 5–6); kurulum ve çalıştırma adımları."),
    ("9. Yapay Zekâ Kullanımı Beyanı", "Hangi adımda hangi araç, ne yaptırıldı, nasıl kontrol edildi (aşağıdaki tablo). Hoca dürüst beyan istiyor."),
    ("10. Sonuç ve Değerlendirme", "Ölçütler sağlandı mı; sınırlar; gerçek donanımda ne değişir (sürtünme, enkoder çözünürlüğü, örnekleme)."),
    ("Kaynakça", "IEEE biçimi, metindeki [n] sırasıyla. En az 20 gerçek, indirilip okunmuş çalışma."),
    ("Ekler", "Kod listesi (model.py, analiz.py, arayuz.py), çalıştırma talimatı."),
]
for baslik, aciklama in bolumler:
    seviye = 2 if baslik[:3].count(".") == 1 and baslik[2] != " " and baslik[1] == "." and baslik[2].isdigit() else 1
    d.add_heading(baslik, level=seviye)
    if aciklama:
        not_(aciklama)
    if baslik.startswith("9."):
        tb = d.add_table(rows=1, cols=4); tb.style = "Table Grid"
        for i, h in enumerate(["Adım", "Araç", "Yapay zekâya ne yaptırıldı", "Biz nasıl doğruladık"]):
            tb.rows[0].cells[i].text = h
        for satir in [
            ["Model kodu, benzetim, arayüz iskeleti", "Claude (Anthropic)", "İlk sürüm kod ve grafikler", "[Elle türetilen TF ile karşılaştırma; iki bağımsız benzetimin aynı aşımı vermesi]"],
            ["Kaynak adayları", "Claude + Crossref API", "Aday makale listesi", "[Her DOI Crossref'te; makale indirilip okundu mu?]"],
            ["[...]", "", "", ""],
        ]:
            c = tb.add_row().cells
            for i, v in enumerate(satir): c[i].text = v

out = KOK / "rapor" / "Kontrol-Final-Raporu-ISKELET.docx"
d.save(out); print(out)
