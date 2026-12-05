"""Word raporunu üretir: rapor/Kontrol-Final-Raporu.docx

Bütün sayılar cikti/sonuclar.json (birinci tur, analiz.py) ve cikti/sonuclar_temas.json (ikinci tur,
analiz_temas.py) dosyalarından okunur; metne elle sayı yazılmaz. Önce analizleri çalıştırın:
    .venv/bin/python kod/analiz.py
    .venv/bin/python kod/analiz_temas.py
    .venv/bin/python kod/blok_semasi.py
    .venv/bin/python kod/arayuz_test.py
    .venv/bin/python kod/rapor_uret.py
Gri italik "[GRUP: …]" notları grubun dolduracağı/karar vereceği yerlerdir.
"""
from __future__ import annotations

import json
import math
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Pt, RGBColor, Cm

KOK = Path(__file__).resolve().parent.parent
C = KOK / "cikti"
R1 = json.loads((C / "sonuclar.json").read_text(encoding="utf-8"))
R2 = json.loads((C / "sonuclar_temas.json").read_text(encoding="utf-8"))
KAY = json.loads((KOK / "kaynakca" / "Kaynakca-Adaylari.json").read_text(encoding="utf-8"))

V = R2["varsayimlar"]; DU = V["duvar"]; GO = V["gozlemci"]; EM = V["empedans"]; KE = V["kol_esdegeri"]
ANA = R2["ana_senaryo"]; ME, MP = ANA["empedans"], ANA["saf_PID"]


def f(x, n=2):
    """Türkçe ondalık virgül."""
    if x is None or (isinstance(x, float) and not math.isfinite(x)):
        return "—"
    return f"{x:.{n}f}".replace(".", ",")


def g(x, n=3):
    """Anlamlı basamakla (bilimsel gösterim gerekirse ·10^)."""
    if x is None or (isinstance(x, float) and not math.isfinite(x)):
        return "yok"
    s = f"{x:.{n}g}"
    if "e" in s:
        m, e = s.split("e")
        return f"{m.replace('.', ',')}·10^{int(e)}"
    return s.replace(".", ",")


def karmasik(sz, n=1):
    z = complex(sz.replace(" ", ""))
    if abs(z.imag) < 1e-9:
        return f(z.real, n)
    return f"{f(z.real, n)} {'+' if z.imag >= 0 else '−'} j{f(abs(z.imag), n)}"


d = Document()
st = d.styles["Normal"]; st.font.name = "Times New Roman"; st.font.size = Pt(11.5)
sekil_no = [0]; tablo_no = [0]


def p(metin="", kalin=False, italik=False, hiza=None, boyut=None):
    par = d.add_paragraph()
    r = par.add_run(metin); r.bold = kalin; r.italic = italik
    if boyut:
        r.font.size = Pt(boyut)
    if hiza:
        par.alignment = hiza
    return par


def grup_notu(metin):
    par = d.add_paragraph(); r = par.add_run(f"[GRUP: {metin}]"); r.italic = True
    r.font.color.rgb = RGBColor(0x80, 0x80, 0x80); r.font.size = Pt(10)


def denklem(metin):
    par = d.add_paragraph(); par.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = par.add_run(metin); r.font.name = "Cambria Math"; r.font.size = Pt(11)


def madde(metin):
    d.add_paragraph(metin, style="List Bullet")


def sekil(dosya, aciklama, gen=16.0):
    d.add_picture(str(C / dosya), width=Cm(gen))
    d.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    sekil_no[0] += 1
    par = p(f"Şekil {sekil_no[0]}. {aciklama}", italik=True, hiza=WD_ALIGN_PARAGRAPH.CENTER, boyut=10)
    return sekil_no[0]


def tablo(baslik, basliklar, satirlar, boyut=9.5):
    tablo_no[0] += 1
    p(f"Tablo {tablo_no[0]}. {baslik}", kalin=True, boyut=10)
    tb = d.add_table(rows=1, cols=len(basliklar)); tb.style = "Table Grid"
    for i, h in enumerate(basliklar):
        tb.rows[0].cells[i].text = h
        for r in tb.rows[0].cells[i].paragraphs[0].runs:
            r.bold = True; r.font.size = Pt(boyut)
    for s in satirlar:
        c = tb.add_row().cells
        for i, v in enumerate(s):
            c[i].text = str(v)
            for r in c[i].paragraphs[0].runs:
                r.font.size = Pt(boyut)
    d.add_paragraph()
    return tablo_no[0]


# ============================================================ kapak
t = d.add_paragraph(); t.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = t.add_run("KONTROL SİSTEMLERİ DÖNEM SONU ÖDEVİ\n\nTEK EKLEMLİ TEMAS REAKSİYONLU ROBOT KOL\n"
              "Kuvvet sensörsüz temas algılama ve konum kontrolünden empedans kontrolüne geçiş")
r.bold = True; r.font.size = Pt(15)
p()
for ad in ["Osman Çekilmez — 233302006", "Afşın Göktürk Babaoğlu — 233302008", "Adil Atik — 233302072"]:
    p(ad, hiza=WD_ALIGN_PARAGRAPH.CENTER)
p()
grup_notu("Bölüm/üniversite adı, dersin kodu, öğretim üyesinin tam adı ve teslim tarihi eklenecek.")
d.add_page_break()

# ============================================================ özet
d.add_heading("Özet", level=1)
p(f"Bu çalışmada DC motorla dişli üzerinden sürülen, yatay düzlemde dönen tek eklemli bir robot kolun "
  f"konum kontrolü, bir engele (duvara) çarptığında güvenli tepki verecek biçimde genişletilmiştir. Serbest "
  f"harekette kutup yerleştirmeyle tasarlanmış I-PD (β = 0) denetleyicisi kullanılır. Kuvvet sensörü yoktur: "
  f"temas, motor akımı ve hızdan çalışan momentum tabanlı bir bozucu moment gözlemcisiyle algılanır. Tahmin "
  f"edilen dış moment {f(GO['esik'], 1)} N·m eşiğini en az {f(GO['t_min'] * 1e3, 0)} ms aşınca denetleyici "
  f"temas noktası çevresinde sanal yay-sönümleyici (empedans) yasasına pürüzsüz geçer. 45° komutla 30°'deki "
  f"duvara giden kolda temas {f(ME['algilama_gecikmesi_ms'], 1)} ms'de algılanmış, kalıcı temas momenti "
  f"yalnız PID ile {f(MP['kalici_temas_Nm'])} N·m iken empedans modunda {f(ME['kalici_temas_Nm'])} N·m'ye "
  f"(%{f(ANA['kalici_azalma_yuzde'], 0)} daha az) inmiştir. Çarpmanın ilk tepe değeri ise iki durumda da "
  f"yakındır ({f(MP['tepe_temas_Nm'])} ve {f(ME['tepe_temas_Nm'])} N·m): bu tepe, kolun kinetik "
  f"enerjisinden gelir ve algılamadan önce büyük ölçüde oluşur. Empedans modunun temastaki kapalı çevrimi "
  f"Routh–Hurwitz ve kök-yer ile incelenmiş; örnekleme ve hesap gecikmesi yokken her pozitif kazançta kararlı "
  f"olan sistemin, gecikme ile sanal sönüm B_d ve ortam sertliği k_e büyüdükçe kararsızlaştığı gösterilmiştir. "
  f"Sonuçlar elle yazılmış RK4 benzetimiyle python-control hesabı karşılaştırılarak doğrulanmıştır. "
  f"Parametreleri değiştirilebilen bir Python arayüzü hazırlanmıştır.")
grup_notu("Özet en son, grup metni okuyup düzelttikten sonra yeniden gözden geçirilmeli (150–200 kelime).")

# ============================================================ 1 giriş
d.add_heading("1. Giriş", level=1)
p("İnsanla aynı ortamda çalışan ya da belirsiz bir ortamda hareket eden robot kollarda yalnız konumu iyi "
  "izlemek yetmez: kol bir engele çarptığında konum denetleyicisi hatayı kapatmak için daha fazla moment "
  "üretir ve engeli sürücünün verebileceği en büyük momentle iter. Bu çalışmada aynı motor ve denetleyici "
  "donanımıyla, ek bir kuvvet sensörü kullanmadan, temasın algılanması ve denetleyicinin uysal (empedans) "
  "bir davranışa geçirilmesi amaçlanmıştır.")
p("Birinci aşamada (serbest hareket) DC motor modeli türetilmiş, P, PD ve PID denetleyiciler karşılaştırılmış, "
  "PID kutup yerleştirmeyle tasarlanmıştır. İkinci aşamada duvar modeli, temas algılama gözlemcisi, empedans "
  "modu, mod geçiş mantığı ve temas modunun kararlılık analizi eklenmiştir.")
grup_notu("Girişte literatüre atıf yalnız okunmuş makalelerle yapılacak (Bölüm 2). Şu an atıf yok.")

# ============================================================ 2 literatür
d.add_heading("2. Literatür Taraması (yer tutucu)", level=1)
p("Bu bölüm bilerek boş bırakılmıştır. Hocanın şartı gereği atıf yapılan her çalışma indirilip okunmalı ve "
  "\"kim, ne yöntem, ne sonuç\" özeti okuyan kişi tarafından yazılmalıdır. Aşağıdaki liste yalnız Crossref'te "
  "DOI'si doğrulanmış ADAYLARDIR; hiçbiri okunmamıştır ve hiçbirinin içeriği bu raporda kullanılmamıştır. "
  "Ayrıntılı künyeler ve doğrulama yöntemi: kaynakca/Kaynakca-Adaylari.md.", italik=True)
grup_notu("En az 20 makale seçilip indirilecek, okunacak, her biri 2–3 cümleyle özetlenecek; okunmayan satırlar silinecek.")
satirlar = []
for r in KAY["records"]:
    soy = [a.split()[-1] for a in r["authors"]] or ["?"]
    yazar = soy[0] + (" vd." if len(soy) > 2 else (f" ve {soy[1]}" if len(soy) == 2 else ""))
    satirlar.append([r["no"], f"{yazar}, {r['year']}", r["title"], r.get("group", ""), "okunmadı"])
tablo("Kaynak adayları (DOI'leri Crossref'te doğrulandı, hiçbiri okunmadı)",
      ["No", "Yazar, yıl", "Başlık", "Grup", "Durum"], satirlar, boyut=8)

# ============================================================ 3 sistem
d.add_heading("3. Sistemin Tanımı, Amacı ve Sınırları", level=1)
d.add_heading("3.1 Sistem", level=2)
p(f"DC motor, N = {f(R1['parametreler']['N'], 0)} oranlı dişli üzerinden {f(R1['parametreler']['l_kol'], 1)} m "
  f"boyunda, {f(R1['parametreler']['m_kol'], 2)} kg kütleli ince bir kolu yatay düzlemde döndürür. Motor "
  f"değerleri (J_m, b, K, R, L) CTMS \"DC Motor Position\" örneğinden alınmıştır (gerçek bir motordan "
  f"ölçülmüş değerler). Kolun hareket alanında θ_w = {f(DU['aci_deg'], 0)}° açısında bir engel (duvar) vardır. "
  f"Denetleyici sayısaldır: Ts = {f(V['Ts_s'] * 1e3, 0)} ms örnekleme periyoduyla çalışır ve hesapladığı "
  f"gerilimi bir sonraki örnekte uygular.")
d.add_heading("3.2 Amaç ve ölçütler", level=2)
madde("Serbest harekette: 45° komutta aşım ≤ %5, yerleşme (±%2) ≤ 0,25 s, basamak bozucu momentte kalıcı hata 0, |Va| ≤ 12 V (birinci tur ölçütleri).")
madde("Temas algılama: kuvvet sensörü olmadan; serbest harekette (hızlı ivmelenmede bile) yanlış alarm yok; gecikme birkaç milisaniye.")
madde("Tepki: temastan sonra temas momenti sınırlı kalmalı ve yalnız PID ile itmekten çok daha düşük olmalı; geçişte gerilimde sıçrama olmamalı.")
madde("Temas modunun doğrusal modeli kararlı olmalı; parametre sınırları Routh ve kök-yer ile gösterilmeli.")
grup_notu("Ölçütler grubun kararıdır; değişirse kazançlar yeniden seçilir.")
d.add_heading("3.3 Varsayımlar ve sınırlar", level=2)
for m in [
    "Kol yatay düzlemde döner, yerçekimi momenti yoktur. Kol ve dişli rijittir, dişli boşluğu yoktur; sürtünme yalnız viskozdur.",
    "Elektriksel zaman sabiti L/R mekanik zaman sabitinden çok küçük olduğu için akım yarı-durağan alınır: i = (Va − K·N·ω)/R (birinci turda tam modelle farkın ihmal edilebilir olduğu gösterildi).",
    f"Duvar tek yönlü, doğrusal bir yay-sönümleyicidir: k_e = {g(DU['k_e'])} N·m/rad, b_e = {f(DU['b_e'], 1)} N·m·s/rad (kol milinde). Kol ucunda bu, yaklaşık {g(V['duvar_uc_sertligi_N_m'])} N/m sertliğe karşılık gelir. Bu değer bir varsayımdır, ölçülmemiştir.",
    f"Ölçüm gürültüsü (bizim seçimimiz): akımda σ_i = {f(GO['sigma_i'])} A, hızda σ_ω = {f(GO['sigma_w'])} rad/s (beyaz, Gauss, sabit tohumla tekrarlanabilir). Konum gürültüsüz ve nicemsiz alınmıştır.",
    f"Gözlemci kol eylemsizliğini %{f(GO['J_hata'] * 100, 0)} fazla bilir (model hatası). Yanlış alarm testinde −%10 ile +%20 arası da denenmiştir.",
    f"Motor sürücüsü ±{f(R1['parametreler']['V_max'], 0)} V ile sınırlıdır; bu, duran motorda kol milinde en çok {f(KE['tau_durma_V'])} N·m moment demektir.",
]:
    madde(m)

# ============================================================ 4 model
d.add_heading("4. Matematiksel Model", level=1)
d.add_heading("4.1 Motor ve kol (birinci tur)", level=2)
p("Armatür devresinde Kirchhoff, rotorda Newton yasası (motor miline indirgenmiş):")
denklem("Va = R·i + L·di/dt + K·ω_m ,    J_eq·dω_m/dt = K·i − b·ω_m − τ_d / N ,    J_eq = J_m + J_kol / N²")
denklem("Θ(s) / Va(s) = (K/N) / ( s·[(J_eq·s + b)(L·s + R) + K²] )")
ac = R1["acik_cevrim"]
p(f"Açık çevrim kutupları {f(ac['kutuplar'][0] / 1e6, 2)}·10⁶, {f(ac['kutuplar'][1], 1)} ve 0'dır; L ≈ 0 ile "
  f"indirgenmiş model G(s) ≈ {f(ac['indirgenmis']['a'], 1)} / (s(s + {f(ac['indirgenmis']['pm'], 1)})) olur ve "
  f"basamak yanıtı tam modelden en çok {g(ac['model_farki_max_derece'], 2)}° ayrılır.")
d.add_heading("4.2 Kol miline indirgenmiş denklem", level=2)
p("Temas momenti kol milinde etkidiği için ikinci aşamada bütün büyüklükler kol miline taşınmıştır:")
denklem("J_a·θ̈ = N·K·i − b_a·θ̇ − τ_e ,    J_a = J_eq·N² ,  b_a = b·N² ,  i = (Va − K·N·θ̇)/R")
p(f"Sayısal değerler: J_a = {g(KE['J_a'], 4)} kg·m², b_a = {g(KE['b_a'], 3)} N·m·s/rad. Akım ifadesi yerine "
  f"konunca zıt EMK'nın getirdiği elektriksel sönüm b_emk = K²N²/R = {g(KE['b_emk'], 4)} N·m·s/rad ortaya çıkar; "
  f"mekanik sürtünmeden yaklaşık {f(KE['b_emk'] / KE['b_a'], 0)} kat büyüktür.")
d.add_heading("4.3 Duvar (temas) modeli", level=2)
denklem("τ_e = max( 0 , k_e·(θ − θ_w) + b_e·θ̇ )   (θ > θ_w iken),    τ_e = 0   (θ ≤ θ_w)")
p("max(0, ·) terimi duvarın kolu yalnız itebileceğini, çekemeyeceğini ifade eder. Benzetimde duvar açılıp "
  "kapatılabilir ve istenirse belli bir anda kaldırılabilir (temasın bitişini denemek için).")
d.add_heading("4.4 Blok şeması", level=2)
sekil("14_blok_semasi.png", "Bütün sistemin blok şeması: konum ve empedans denetleyicileri, mod anahtarı, "
      "doyma ve bir örnek gecikme, motor–kol–duvar, momentum gözlemcisi ve algılama mantığı.")

# ============================================================ 5 serbest hareket
d.add_heading("5. Serbest Hareket Modu: PID (birinci turun özeti)", level=1)
kd = R1["karsilastirma_dogrusal"]
pid = kd["PID (β=0, I-PD)"]
p(f"PID, indirgenmiş model için kutup yerleştirmeyle bulunmuştur: istenen karakteristik polinom "
  f"(s² + 2ζω_n s + ω_n²)(s + αω_n), ω_n = 30 rad/s, ζ = 0,8, α = 1. Sonuç: Kp = {f(pid['Kp'])}, "
  f"Ki = {f(pid['Ki'], 1)}, Kd = {f(pid['Kd'], 3)}. Referans yalnız integralden girer (β = 0, I-PD) ve türev "
  f"ölçümden alınır; böylece integralin getirdiği sıfırın yarattığı aşım (%{f(kd['PID (β=1)']['asim_yuzde'], 1)}) "
  f"%{f(pid['asim_yuzde'], 1)}'e iner. Yalnız P denetleyicide Routh kararlılık aralığı 0 < Kp < "
  f"{g(R1['routh_P']['Kp_kritik'])} V/rad'dır.")
sp = R2["serbest_PID_ornekli"]; b0 = R1["benzetim_45derece"]["PID β=0 (öneri), ±12 V"]
tablo("Serbest harekette PID β = 0 (45° komut, duvar yok)",
      ["Hesap", "Aşım", "Yerleşme (±%2)", "En büyük |Va|"],
      [["Doğrusal model (python-control)", f"%{f(pid['asim_yuzde'], 2)}", f"{f(pid['yerlesme_s'], 3)} s", "—"],
       ["RK4, sürekli denetleyici, ±12 V (1. tur)", f"%{f(b0['asim_yuzde'], 2)}", f"{f(b0['yerlesme_s'], 3)} s", f"{f(b0['max_gerilim_V'], 2)} V"],
       ["RK4, Ts = 1 ms + 1 örnek gecikme, gürültülü (2. tur)", f"%{f(sp['asim_yuzde'], 2)}", f"{f(sp['yerlesme_s'], 3)} s", f"{f(sp['max_gerilim_V'], 2)} V"]])
p("Örneklemeli gerçekleme serbest hareket başarımını belirgin biçimde değiştirmemektedir; PID'nin bant "
  "genişliği (≈30 rad/s) örnekleme frekansının çok altındadır.")

# ============================================================ 6 gözlemci
d.add_heading("6. Kuvvet Sensörsüz Temas Algılama", level=1)
d.add_heading("6.1 Momentum tabanlı bozucu moment gözlemcisi", level=2)
p("Kolun genelleştirilmiş momentumu p = J_a·θ̇'dir. Motor momenti ölçülen akımdan bilinir: τ_m = N·K·i. "
  "Gözlemci çıktısı r şöyle tanımlanır (Ĵ, b̂ gözlemcinin bildiği değerler):")
denklem("r(t) = K_O · [ ∫₀ᵗ ( τ_m − b̂·θ̇ − r ) dτ − Ĵ·θ̇ ]")
p("Model doğruysa (Ĵ = J_a, b̂ = b_a) türev alınıp kol denklemi yerine konunca:")
denklem("ṙ = K_O·(τ_e − r)    ⇒    R(s) = K_O / (s + K_O) · T_e(s)")
p(f"Yani r, gerçek dış momentin K_O bant genişlikli birinci dereceden süzülmüş hâlidir. Bu, birinci dereceden "
  f"Q(s) = K_O/(s + K_O) süzgeçli bir bozucu gözlemcisiyle (DOB) aynı aktarımdır; momentum biçiminin üstünlüğü "
  f"ivme ölçümü ya da hızın türevini gerektirmemesidir. Kullanılan değer K_O = {f(GO['K_O'], 0)} rad/s "
  f"(zaman sabiti {f(1e3 / GO['K_O'], 1)} ms). Gözlemci Ts = {f(V['Ts_s'] * 1e3, 0)} ms ile ileri Euler "
  f"yöntemiyle ayrık olarak gerçeklenmiştir.")
gc = R2["gozlemci_capraz"]
p(f"Doğrulama (Şekil {sekil_no[0] + 1}): model hatası ve gürültü kapalıyken kola {f(gc['dis_moment_Nm'], 1)} N·m "
  f"basamak dış moment uygulanmış; RK4 benzetimindeki r ile python-control'ün K_O/(s + K_O) basamak yanıtı "
  f"arasındaki en büyük fark {f(gc['max_fark_Nm'] * 1e3, 1)} mN·m (%{f(gc['max_fark_yuzde'], 1)}) çıkmıştır. Fark "
  f"ayrık gerçeklemeden (Euler, örnekleme) gelir.")
sekil("09_gozlemci_capraz_kontrol.png", "Gözlemci doğrulaması: RK4 benzetimi ile python-control.", gen=13)
d.add_heading("6.2 Algılama mantığı", level=2)
p(f"|r| > eşik koşulu en az t_min süre (art arda örnek) sağlanırsa temas kararı verilir. Eşik = "
  f"{f(GO['esik'], 1)} N·m, t_min = {f(GO['t_min'] * 1e3, 0)} ms. t_min, hızlı ivmelenmede model hatasının "
  f"yarattığı kısa tepelerin alarm üretmesini önler. Temas bitişi: empedans modunda en az "
  f"{f(EM['t_bekle'] * 1e3, 0)} ms kalındıktan sonra |r| < {f(EM['esik_birak_oran'], 1)}·eşik koşulu t_min "
  f"boyunca sağlanırsa konum moduna dönülür.")
d.add_heading("6.3 Serbest harekette yanlış alarm", level=2)
satirlar = []
for k, v in R2["serbest_yanlis_alarm"].items():
    man, jh = [x.strip() for x in k.split("|")]
    jh = jh.replace("Ĵ hatası ", ""); jh = jh[0].replace("-", "−") + "%" + jh[1:-1]
    satirlar.append([man, jh, f(v["tepe_r_hat_Nm"]), f"{v['yanlis_alarm_sayisi']} / {v['kosu']}"])
tablo(f"Duvar yokken gözlemci tahmini (gerçek dış moment 0). Her satır {list(R2['serbest_yanlis_alarm'].values())[0]['kosu']} "
      f"farklı gürültü tohumuyla; eşik {f(GO['esik'], 1)} N·m, t_min {f(GO['t_min'] * 1e3, 0)} ms",
      ["Manevra", "Ĵ hatası", "En büyük |r̂| [N·m]", "Yanlış alarm / koşu"], satirlar)
sekil("08_serbest_yanlis_alarm.png", "Serbest hareket, hızlı dönüşler: gözlemci tahmini ve eşik.")
toplam_alarm = sum(v["yanlis_alarm_sayisi"] for v in R2["serbest_yanlis_alarm"].values())
en_buyuk = max(v["tepe_r_hat_Nm"] for v in R2["serbest_yanlis_alarm"].values())
p(f"Bütün manevra ve model hatası durumlarında toplam yanlış alarm sayısı {toplam_alarm}'dır. Gerçek dış moment "
  f"sıfırken tahminin ulaştığı en büyük değer {f(en_buyuk)} N·m'dir (Ĵ hatası +%20, hızlı dönüş); eşikle arasında "
  f"yalnız {f(GO['esik'] - en_buyuk)} N·m pay kalır. +%20'den büyük model hatası denenmemiştir; eşiği aşması beklenir.")
satirlar = [[f(r["esik_Nm"], 1), f(r["t_min_ms"], 0), f(r["gecikme_ms"], 0), f(r["tepe_temas_Nm"]),
             r["yanlis_alarm_J+10"], r["yanlis_alarm_J+20"]] for r in R2["esik_tarama"]]
tablo(f"Eşik ve t_min seçimi: algılama gecikmesi (ana senaryo) ve yanlış alarm sayısı (hızlı dönüş manevrası, "
      f"{R2['esik_tarama'][0]['kosu_sayisi']} gürültü tohumu)",
      ["Eşik [N·m]", "t_min [ms]", "Gecikme [ms]", "Tepe τ_e [N·m]", "Yanlış alarm (Ĵ +%10)", "Yanlış alarm (Ĵ +%20)"], satirlar)
p("Eşik düşürüldükçe algılama hızlanır ama yanlış alarm artar; t_min düşük eşikte yanlış alarmı azaltır, "
  "fakat algılamayı aynı süre kadar geciktirir. Seçilen eşik ve t_min, tablodaki yanlış alarmsız seçenekler "
  "arasından seçilmiştir.")
grup_notu("Eşik/t_min seçimi gruba aittir; gerçek donanımda gürültü ve model hatası ölçülüp yeniden ayarlanmalı.")

# ============================================================ 7 empedans
d.add_heading("7. Tepki: Empedans Modu", level=1)
d.add_heading("7.1 Empedans yasası", level=2)
p("Temas algılandığı anda kolun açısı θ_c kaydedilir. Denetleyici, denge noktası θ_eq = θ_c + Δ olan bir "
  "sanal yay-sönümleyici gibi davranır ve istenen momenti motor gerilimine çevirir:")
denklem("τ_kom = sat_{τ_lim}( K_d·(θ_eq − θ) − B_d·θ̇ + τ₀·e^{−(t − t_s)/T_b} ) ,    Va = R·τ_kom / (N·K)")
p(f"Varsayılan değerler: K_d = {f(EM['K_d'], 0)} N·m/rad, B_d = {f(EM['B_d'], 1)} N·m·s/rad, "
  f"τ_lim = {f(EM['tau_lim'], 1)} N·m, Δ = {f(EM['itme_deg'], 0)}°. Gerilim–moment dönüşümünde zıt EMK telafi "
  f"edilmez; bu yüzden gerçek motor momenti τ_kom − b_emk·θ̇ olur ve b_emk fiziksel bir sönüm olarak modelde "
  f"kalır. Δ > 0 seçilmesinin nedeni: kol duvara hafifçe dayalı kalır ve temas sürdükçe |r| bırakma eşiğinin "
  f"üstünde kalır; duvar kalkınca kol θ_eq'ya doğru ilerler, dış moment sıfıra iner ve konum moduna dönülür.")
d.add_heading("7.2 Pürüzsüz (bumpless) geçiş", level=2)
madde(f"Girişte: konum modunun son gerilim komutuyla empedans yasası arasındaki fark τ₀ ofseti olarak eklenir ve T_b = {f(EM['T_b'] * 1e3, 0)} ms zaman sabitiyle söner. Moment sınırı τ_lim güvenlik için önceliklidir: ofset de sınırın içinde kalır.")
madde("Empedans modunda PID integrali dondurulur (birikmez).")
madde("Dönüşte: integral, PID çıkışı son empedans komutuna eşit olacak biçimde yeniden kurulur: z = (Va_son − Kp(β·θ_ref − θ) + Kd·θ̇)/Ki.")
tb = R2["temas_bitisi"]; tp = tb["pürüzsüz (integral yeniden kurulur)"]; tn = tb["pürüzsüz değil (donmuş integral)"]
tablo("Duvar t = 0,6 s'de kaldırıldığında konum moduna dönüş",
      ["Geçiş", "Dönüş gecikmesi", "Dönüş anında Va sıçraması", "Kalkıştan sonra en büyük açı", "Son açı"],
      [["Pürüzsüz", f"{f(tp['donus_gecikmesi_ms'], 0)} ms", f"{g(tp['donus_anindaki_gerilim_sicramasi_V'], 2)} V",
        f"{f(tp['kalkistan_sonra_max_aci_deg'], 2)}°", f"{f(tp['son_aci_deg'], 2)}°"],
       ["Pürüzsüz değil (donmuş integral)", f"{f(tn['donus_gecikmesi_ms'], 0)} ms", f"{f(tn['donus_anindaki_gerilim_sicramasi_V'], 2)} V",
        f"{f(tn['kalkistan_sonra_max_aci_deg'], 2)}°", f"{f(tn['son_aci_deg'], 2)}°"]])
sekil("13_temas_bitisi_puruzsuz_gecis.png", "Temasın bitişi: empedans → konum dönüşü, pürüzsüz ve pürüzsüz olmayan geçiş.")

d.add_heading("7.3 Sonuç: empedans modu ve yalnız PID", level=2)
p(f"Ana senaryo: 45° komut, duvar {f(DU['aci_deg'], 0)}°'de, k_e = {g(DU['k_e'])} N·m/rad. Kol duvara "
  f"t = {f(ME['t_temas_s'] * 1e3, 0)} ms'de değer; temas t = {f(ME['t_algilama_s'] * 1e3, 0)} ms'de algılanır.")
tablo("Temas: empedans modu ve yalnız PID (algılama yok)",
      ["Büyüklük", "PID + algılama + empedans", "Yalnız PID"],
      [["Algılama gecikmesi", f"{f(ME['algilama_gecikmesi_ms'], 1)} ms", "—"],
       ["Tepe temas momenti", f"{f(ME['tepe_temas_Nm'])} N·m", f"{f(MP['tepe_temas_Nm'])} N·m"],
       ["Algılamaya kadar oluşan tepe", f"{f(ME['algilamaya_kadar_tepe_Nm'])} N·m", "—"],
       ["Kalıcı temas momenti (son 0,1 s)", f"{f(ME['kalici_temas_Nm'])} N·m", f"{f(MP['kalici_temas_Nm'])} N·m"],
       ["1 N·m üstünde kalma süresi", f"{f(ME['1Nm_ustu_sure_s'] * 1e3, 0)} ms", f"{f(MP['1Nm_ustu_sure_s'] * 1e3, 0)} ms"],
       ["En büyük akım", f"{f(ME['max_akim_A'])} A", f"{f(MP['max_akim_A'])} A"],
       ["Yanlış alarm", "yok" if not ME["yanlis_alarm"] else "VAR", "—"]])
p(f"Kalıcı temas momenti %{f(ANA['kalici_azalma_yuzde'], 0)} azalmıştır. Beklenen değer, seri bağlı iki yaydan "
  f"τ = K_d·k_e/(K_d + k_e)·(θ_c + Δ − θ_w) = {f(ANA['kalici_beklenen_Nm'], 3)} N·m'dir (θ_c = "
  f"{f(ANA['theta_c_deg'], 2)}°); benzetim {f(ME['kalici_temas_Nm'], 3)} N·m vermiştir. Yalnız PID ise integral "
  f"nedeniyle sürücüyü doymaya götürür ve duvarı duran motorun verebileceği en büyük momentle "
  f"({f(KE['tau_durma_V'])} N·m) iter.")
p(f"Tepe moment iki durumda yakındır. Kol duvara {f(ANA['carpma_hizi_rad_s'], 2)} rad/s hızla çarpar; yalnız "
  f"kinetik enerjiden (½J_aω² = ½k_eδ²) beklenen tepe ω·√(J_a·k_e) = {f(ANA['kinetik_tepe_tahmini_Nm'])} N·m'dir. "
  f"Yani çarpma tepesini denetleyici değil çarpma hızı belirler; algılama anında tepenin "
  f"{f(ME['algilamaya_kadar_tepe_Nm'])} N·m'lik kısmı zaten oluşmuştur. Tepeyi düşürmek için yaklaşma hızı "
  f"sınırlanmalı ya da duvar daha erken (ör. konum bilgisiyle) beklenmelidir. Bu çalışmanın kapsamı dışındadır.")
sekil("07_temas_ana_senaryo.png", "Ana senaryo: açı, gerçek ve tahmin edilen temas momenti (algılama anı işaretli), mod ve gerilim.")
sekil("07b_carpma_yakin_plan.png", "Çarpma anı yakın plan: tahmin, eşik, algılama ve gerilim.")

# ============================================================ 8 kararlılık
d.add_heading("8. Temas Modunun Kararlılık Analizi", level=1)
d.add_heading("8.1 Kapalı çevrim transfer fonksiyonu", level=2)
p("Temasta, empedans modunda, doymalar devrede değilken sistem doğrusaldır. δ = θ − θ_w ve fiziksel "
  "sönümlerin toplamı b_t = b_a + b_emk + b_e ile:")
denklem("J_a·δ̈ + b_t·δ̇ + k_e·δ = [ K_d·(δ_eq − δ) − B_d·δ̇ ]·e^{−sT}")
p(f"Burada e^{{−sT}} örnekleme ve hesap gecikmesini temsil eder: ZOH yaklaşık Ts/2, bir örnek hesap gecikmesi Ts, "
  f"toplam T ≈ 1,5·Ts = {f(V['T_etkin_gecikme_s'] * 1e3, 1)} ms. Gecikme ihmal edilirse:")
denklem("δ(s) / δ_eq(s) = K_d / ( J_a·s² + (b_t + B_d)·s + (k_e + K_d) )")
tfg = R2["empedans_tf"]["gecikmesiz"]; tfp = R2["empedans_tf"]["pade"]
p(f"Sayısal olarak (varsayılan değerler): δ/δ_eq = {f(tfg['pay'][0], 1)} / (s² + {f(tfg['payda'][1], 1)}·s + "
  f"{f(tfg['payda'][2], 0)}), kutuplar {karmasik(tfg['kutuplar'][0])} ve eşleniği. Bu ikinci dereceden sistem her "
  f"pozitif K_d, B_d, k_e için kararlıdır: Routh tablosunun ilk sütunu J_a, b_t + B_d, k_e + K_d'dir ve hepsi "
  f"pozitiftir. Demek ki kararsızlığın kaynağı gecikmedir.")
p("Gecikme birinci dereceden Padé yaklaşımıyla yazılırsa e^{−sT} ≈ (1 − sT/2)/(1 + sT/2) ve karakteristik "
  "polinom üçüncü derece olur:")
denklem("a₃s³ + a₂s² + a₁s + a₀ = 0 ,   a₃ = J_a·T/2 ,  a₂ = J_a + (b_t − B_d)·T/2 ,  a₁ = b_t + B_d + (k_e − K_d)·T/2 ,  a₀ = k_e + K_d")
p(f"Varsayılan değerlerde δ/δ_eq = ({f(tfp['pay'][0], 1)}·s + {g(tfp['pay'][1], 4)}) / (s³ + "
  f"{f(tfp['payda'][1], 1)}·s² + {g(tfp['payda'][2], 4)}·s + {g(tfp['payda'][3], 4)}); kutuplar "
  f"{karmasik(tfp['kutuplar'][0])}, {karmasik(tfp['kutuplar'][1])} ve eşleniği. Paydaki sağ yarı düzlem sıfırı "
  f"Padé yaklaşımının (gecikmenin) izidir. Temas momentinin kalıcı kazancı τ_e/δ_eq = "
  f"{f(R2['empedans_tf']['dc_kazanc_tau_per_rad'], 3)} N·m/rad = K_d·k_e/(K_d + k_e) "
  f"({f(R2['empedans_tf']['dc_kazanc_beklenen'], 3)}), yani iki yay seri bağlıdır.")
d.add_heading("8.2 Routh–Hurwitz", level=2)
rv = R2["routh_varsayilan"]
tablo("Routh tablosu (varsayılan değerler, Padé modeli)", ["Satır", "1. sütun", "2. sütun"],
      [["s³", "a₃ = " + g(rv["a3"], 4), "a₁ = " + g(rv["a1"], 4)],
       ["s²", "a₂ = " + g(rv["a2"], 4), "a₀ = " + g(rv["a0"], 4)],
       ["s¹", "(a₂a₁ − a₃a₀)/a₂ = " + g(rv["ilk_sutun"][2], 4), ""],
       ["s⁰", "a₀ = " + g(rv["a0"], 4), ""]])
p("İlk sütunun hepsi pozitiftir, sistem kararlıdır. Kararlılık koşulları kapalı biçimde:")
madde("a₂ > 0  ⇒  B_d < b_t + 2·J_a/T  (sanal sönüm sınırı; K_d ve k_e'den bağımsız)")
madde("a₂a₁ − a₃a₀ > 0  ⇒  K_d < [a₂(b_t + B_d + k_e·T/2) − a₃·k_e] / (a₂·T/2 + a₃)")
madde("Aynı koşulda k_e'nin katsayısı (b_t − B_d)·T²/4'tür: B_d > b_t ise k_e < [a₂(b_t + B_d − K_d·T/2) − a₃·K_d] / ((B_d − b_t)·T²/4); B_d ≤ b_t ise bu modelde k_e sınırı çıkmaz.")
ks = R2["kararlilik_sinirlari"]
satirlar = []
for anahtar in ["B_d=0.3", "B_d=1", "B_d=3"]:
    v = ks[anahtar]
    satirlar.append([anahtar.replace("B_d=", "").replace(".", ","), g(v["Routh_Pade_Kd_max"], 4), g(v["ayrik_Kd_max"], 4),
                     g(v["Routh_Pade_ke_max"], 3), g(v["ayrik_ke_max"], 3)])
tablo(f"Kararlılık sınırları (k_e = {g(DU['k_e'])} N·m/rad'da K_d sınırı; K_d = {f(EM['K_d'], 0)}'te k_e sınırı)",
      ["B_d [N·m·s/rad]", "K_d sınırı, Routh (Padé)", "K_d sınırı, ayrık kesin", "k_e sınırı, Routh (Padé)", "k_e sınırı, ayrık kesin"], satirlar)
bdm = ks["B_d_max"]
p(f"Sanal sönüm sınırı: Routh (Padé) B_d < {f(bdm['Routh_Pade'], 2)}, ayrık kesin model B_d < {f(bdm['ayrik'], 2)} "
  f"N·m·s/rad. \"Ayrık kesin\" model, kolun ZOH ile tam ayrıklaştırılması ve bir örnek gecikmenin durum olarak "
  f"eklenmesiyle kurulmuş, kararlılık |z|max < 1 ile sınanmıştır; benzetimdeki örneklemeli denetleyicinin "
  f"doğrusal karşılığıdır. Padé yaklaşımı düşük frekansta iyi, yüksek frekansta kabadır; bu yüzden B_d ve k_e "
  f"sınırlarında iki yöntem arasında fark vardır, K_d sınırında ise yakındırlar.")
b3 = ks["B_d=3"]
if b3.get("ayrik_kararsiz_bant_ke"):
    p(f"B_d = 3 için ayrık modelde k_e ≈ {g(b3['ayrik_kararsiz_bant_ke'][0], 3)} ile {g(b3['ayrik_kararsiz_bant_ke'][1], 3)} "
      f"N·m/rad arasında kararsız bir bant çıkmıştır; daha sert duvarlarda ayrık model yeniden kararlı görünür. Bu "
      f"çok yüksek sertliklerde duvar titreşimi örnekleme frekansının üstüne çıkar ve modelde olmayan dişli esnekliği "
      f"önem kazanır; tasarım için anlamlı olan ilk kararsızlık sınırıdır.")
p(f"Yorum: K_d sınırı (≈{g(ks['B_d=1']['ayrik_Kd_max'], 3)} N·m/rad) pratikte bağlayıcı değildir; çok daha önce "
  f"±{f(R1['parametreler']['V_max'], 0)} V gerilim sınırı devreye girer. Bağlayıcı olan sanal sönümdür: B_d "
  f"büyüdükçe gecikmeli hız geri beslemesi yüksek frekansta faz kaybettirir ve sert duvarlarda kararsızlık başlar. "
  f"Ayrıca B_d, hız ölçüm gürültüsünü momente taşır: B_d·σ_ω = "
  f"{f(R2['sonum_gurultu_Nm']['B_d=1'], 3)} N·m (B_d = 1), {f(R2['sonum_gurultu_Nm']['B_d=8'], 2)} N·m (B_d = 8).")
d.add_heading("8.3 Kök-yer", level=2)
p("K_d'ye göre kök-yer için karakteristik denklem 1 + K_d·L(s) = 0 biçiminde yazılır: "
  "L(s) = (1 − sT/2) / [ (J_a s² + b_t s + k_e)(1 + sT/2) + B_d s (1 − sT/2) ]. k_e'ye göre: "
  "L(s) = (1 + sT/2) / [ (J_a s² + b_t s)(1 + sT/2) + (K_d + B_d s)(1 − sT/2) ].")
kbd = ks[f"B_d={EM['B_d']:g}"]
kk = kbd.get("kokyer_Kd_gecis")
p(f"Kök-yerden okunan sanal eksen geçişi (B_d = {f(EM['B_d'], 0)}): K_d ≈ {g(kk, 5)}; Routh: "
  f"{g(kbd['Routh_Pade_Kd_max'], 5)}. B_d = 3 için k_e geçişi: kök-yer "
  f"{g(b3.get('kokyer_ke_gecis'), 4)}, Routh {g(b3['Routh_Pade_ke_max'], 4)} N·m/rad. İki yöntem aynı sınırı "
  f"verir (fark tarama adımından).")
sekil("12_kokyer_kararlilik.png", "Üstte: K_d ve k_e'ye göre kök-yer (Padé). × varsayılan kutuplar, ○ Routh sınırı. "
      "Altta: ayrık kesin modelde |z|max (1 üstü kararsız).")
sd = R2["sinir_benzetim_dogrulama"]
satirlar = [[k.replace("B_d=", "").replace(".", ","), f(v["rho_ayrik"], 3), g(v["genlik_0.05_0.10s_Nm"], 3),
             g(v["genlik_0.40_0.50s_Nm"], 3), f(v["max_gerilim_V"], 2)] for k, v in sd.items()]
tablo("Doğrusal olmayan benzetimde sınır denemesi (gürültüsüz, τ_lim kapalı, ±12 V açık, θ_eq'ya 2° basamak)",
      ["B_d", "Ayrık |z|max", "τ_e salınımı 0,05–0,10 s [N·m]", "τ_e salınımı 0,40–0,50 s [N·m]", "En büyük |Va| [V]"], satirlar)
p("Sınırın altındaki değerlerde salınım söner; sınırın üstünde büyür ve gerilim doymasıyla sınırlı, kalıcı "
  "bir salınıma (limit çevrim) dönüşür. Doğrusal analizin öngörüsü doğrusal olmayan benzetimle tutarlıdır.")
sekil("12b_sinir_benzetim.png", "Sanal sönüm sınırının altında ve üstünde benzetim.", gen=14)
d.add_heading("8.4 Parametreler değişince yanıt eğrileri", level=2)
satirlar = []
for etiket, aile in R2["empedans_aileler"].items():
    for deger, v in aile.items():
        satirlar.append([etiket.split()[0], deger.replace(".", ","), f(v["kalici_tau_Nm_per_deg"], 4), f(v["tepe_tau_Nm_per_deg"], 4),
                         f"%{f(v['asim_yuzde'], 1)}" if v["asim_yuzde"] is not None else "—",
                         f"{f(v['yerlesme_s'] * 1e3, 0)} ms" if v["yerlesme_s"] is not None else "—"])
tablo("θ_eq'ya 1° basamak: temas momenti yanıtı (python-control, Padé T = 1,5 ms; diğer parametreler varsayılan)",
      ["Değişen", "Değer", "Kalıcı τ_e [N·m]", "Tepe τ_e [N·m]", "Aşım", "Yerleşme (±%2)"], satirlar)
p("K_d kalıcı temas momentini (yaklaşık doğrusal) belirler; B_d aşımı ve salınımı azaltır; k_e kalıcı değeri "
  "az değiştirir ama sert duvarda yanıt daha hızlı ve daha salınımlıdır.")
sekil("11_empedans_parametre_aileleri.png", "Temas modunda parametre aileleri: konum farkı δ ve temas momenti τ_e.")
d.add_heading("8.5 Çapraz kontrol: RK4 ve python-control", level=2)
ec = R2["empedans_capraz"]
tablo("Empedans modunda θ_eq'ya 2° basamak: RK4 benzetimi ile python-control karşılaştırması",
      ["Karşılaştırma", "En büyük fark [N·m]"],
      [["Ayrık kesin model (ZOH + 1 örnek gecikme)", g(ec["ayrik_kesin_max_fark_Nm"], 2)],
       ["Sürekli model, Padé gecikmeli", g(ec["pade_surekli_max_fark_Nm"], 2)],
       ["Sürekli model, gecikmesiz", g(ec["gecikmesiz_max_fark_Nm"], 2)],
       ["Kalıcı değer: benzetim / beklenen K_d·k_e/(K_d+k_e)·δ_eq", f"{f(ec['son_deger_benzetim_Nm'], 5)} / {f(ec['son_deger_beklenen_Nm'], 5)}"]])
p(f"Benzetim ile ayrık kesin model örnek anlarında {g(ec['ayrik_kesin_max_fark_Nm'], 2)} N·m içinde örtüşür "
  f"(tepe {f(ec['tepe_Nm'], 3)} N·m); iki hesap birbirinden bağımsızdır: biri elle yazılmış RK4 ve örneklemeli "
  f"denetleyici, öteki python-control'ün durum-uzay modeli. Padé'li sürekli model yaklaşık kalır. Arayüzün scipy "
  f"istememesi için yazılan matris üsteli de scipy ile karşılaştırılmıştır (en büyük fark "
  f"{g(R2['expm_np_scipy_max_fark'], 2)}).")
sekil("10_empedans_capraz_kontrol.png", "Çapraz kontrol: RK4 benzetimi ile python-control (ayrık, Padé, gecikmesiz).", gen=14)

# ============================================================ 9 arayüz
d.add_heading("9. Kullanıcı Arayüzü", level=1)
p("Arayüz Python + matplotlib ile yazılmıştır (kod/arayuz.py) ve yalnız numpy ile matplotlib ister. "
  "Çalıştırma: pip install numpy matplotlib, ardından python kod/arayuz.py.")
madde("Sürgüler: Kp, Ki, Kd, β, hedef açı, dişli oranı, kol kütlesi, gerilim sınırı; duvar açısı θ_w, duvar sertliği k_e (logaritmik), gözlemci bant genişliği K_O, algılama eşiği, t_min, gözlemcinin Ĵ hatası, K_d, B_d, moment sınırı τ_lim, itme payı Δ.")
madde("Kutucuklar: duvar var/yok, algılama + empedans açık/kapalı (kapalıyken yalnız PID), konum moduna dönüş, pürüzsüz geçiş, anti-windup, ölçüm gürültüsü.")
madde("Grafikler: kol açısı (hedef ve duvar çizgisiyle), gerçek temas momenti ile gözlemci tahmini (eşik ve algılama anı işaretli), mod (konum/empedans), motor gerilimi.")
madde("Metin paneli: algılama gecikmesi, tepe ve kalıcı temas momenti, yanlış alarm, en büyük gerilim/akım; serbest hareket PID kutuplarının kararlılığı; temas modu için Routh (Padé) sınırları ve ayrık kesin model |z|max.")
madde("\"Önerilen değerlere dön\" düğmesi bütün sürgü ve kutucukları varsayılana getirir.")
p("Arayüz pencere açılmadan (matplotlib Agg) programla sürülerek sınanmıştır (kod/arayuz_test.py): python-control "
  "ve scipy bilerek engellenmiş, dört durum ekran görüntüsü kaydedilmiş, öneriye dönüş düğmesinin bütün değerleri "
  "geri getirdiği denetlenmiştir.")
grup_notu("Arayüz gerçek bir pencerede fareyle henüz denenmedi. Teslimden önce bir grup üyesi kendi bilgisayarında açıp denemeli.")
sekil("15_arayuz_temas_oneri.png", "Arayüz, önerilen değerler: temas algılanıyor, empedans modu.")
sekil("16_arayuz_saf_PID.png", "Arayüz, algılama kapalı (yalnız PID): duvar sürücünün en büyük momentiyle itiliyor.")
sekil("17_arayuz_kararsiz_Bd.png", "Arayüz, B_d = 12: ayrık model kararsız; benzetimde salınım ve tekrarlanan algılama/bırakma.")

# ============================================================ 10 sonuç tablosu
d.add_heading("10. Sonuçların Özeti", level=1)
tablo("Ana sayılar", ["Büyüklük", "Değer", "Nasıl hesaplandı"],
      [["Algılama gecikmesi", f"{f(ME['algilama_gecikmesi_ms'], 1)} ms", "RK4, Ts = 1 ms, gürültülü"],
       ["Serbest harekette yanlış alarm", f"{toplam_alarm} (Ĵ hatası −%10…+%20, 3 manevra, 5 tohum)", "RK4"],
       ["Tepe temas momenti, empedans / yalnız PID", f"{f(ME['tepe_temas_Nm'])} / {f(MP['tepe_temas_Nm'])} N·m", "RK4"],
       ["Kalıcı temas momenti, empedans / yalnız PID", f"{f(ME['kalici_temas_Nm'])} / {f(MP['kalici_temas_Nm'])} N·m", "RK4; beklenen değerle karşılaştırıldı"],
       ["B_d sınırı (Routh-Padé / ayrık kesin)", f"{f(bdm['Routh_Pade'], 2)} / {f(bdm['ayrik'], 2)} N·m·s/rad", "Routh; özdeğer"],
       [f"K_d sınırı, B_d = {f(EM['B_d'], 0)} (Routh / ayrık)", f"{g(ks['B_d=1']['Routh_Pade_Kd_max'], 4)} / {g(ks['B_d=1']['ayrik_Kd_max'], 4)} N·m/rad", "Routh, kök-yer; özdeğer"],
       ["k_e sınırı, B_d = 3 (Routh / ayrık)", f"{g(b3['Routh_Pade_ke_max'], 3)} / {g(b3['ayrik_ke_max'], 3)} N·m/rad", "Routh, kök-yer; özdeğer"],
       ["Benzetim ↔ ayrık model farkı (temas modu)", f"{g(ec['ayrik_kesin_max_fark_Nm'], 2)} N·m", "RK4 ↔ python-control"],
       ["Gözlemci ↔ K_O/(s+K_O) farkı", f"%{f(gc['max_fark_yuzde'], 1)}", "RK4 ↔ python-control"]])

# ============================================================ 11 YZ beyanı
d.add_heading("11. Yapay Zekâ Kullanımı Beyanı", level=1)
p("Hoca yapay zekâ kullanımını istemiş ve hangi kısmın yapay zekâya yaptırıldığının dürüstçe yazılmasını "
  "şart koşmuştur. Aşağıdaki tablo bu çalışmanın gerçek iş bölümünü gösterir.")
tablo("Yapay zekâ ile yapılanlar", ["Adım", "Kim / hangi araç", "Yapay zekâya ne yaptırıldı", "Nasıl doğrulandı"],
      [["Konu ve tepki türünün seçimi", "Grup (Osman Çekilmez)", "Yapay zekâ önerileri sundu; seçim (temas algılayıp empedans moduna geçiş) grubundur.", "—"],
       ["Matematiksel model, denklemler", "Claude (Anthropic), Claude Code ajanı", "Model türetme, kol miline indirgeme, duvar modeli, gözlemci ve empedans yasasının yazılması.", "Otomatik: tam/indirgenmiş model karşılaştırması, DC kazanç ve kalıcı değerin elle formülle karşılaştırılması. [GRUP: elle türetip kontrol edecek]"],
       ["Python kodu (model.py, temas.py, analiz.py, analiz_temas.py, blok_semasi.py, arayuz.py)", "Claude (Anthropic)", "Kodun tamamı.", "RK4 ↔ python-control çapraz kontrolleri (Bölüm 6.1, 8.5); Routh ↔ kök-yer ↔ ayrık özdeğer; arayüz testi. [GRUP: kodu okuyup çalıştıracak]"],
       ["Parametre seçimleri (k_e, eşik, t_min, K_O, K_d, B_d, τ_lim, Δ, gürültü)", "Claude (Anthropic)", "Öneri değerleri ve tarama tabloları.", "[GRUP: varsayımları onaylayacak ya da değiştirecek]"],
       ["Grafikler ve blok şeması", "Claude (Anthropic)", "Bütün şekiller koddan üretildi.", "[GRUP: şekilleri okuyup yorumlayacak]"],
       ["Rapor metni", "Claude (Anthropic)", "Bu taslağın metni; sayılar koddan otomatik alındı (kod/rapor_uret.py).", "[GRUP: metni okuyup kendi cümleleriyle düzeltecek]"],
       ["Kaynak adayları", "Claude + Crossref API", "Aday makale listesi ve DOI doğrulaması (iki ayrı çalıştırma).", "Makaleler OKUNMADI. [GRUP: indirip okuyacak, özetleri kendisi yazacak]"],
       ["MATLAB betiği (analiz_matlab.m)", "Claude (Anthropic)", "Doğrusal kısımların MATLAB karşılığı.", "TEST EDİLMEDİ (MATLAB'li bir bilgisayarda çalıştırılmalı)."],
       ["[GRUP: diğer]", "", "", ""]])

# ============================================================ 12 sonuç
d.add_heading("12. Sonuç ve Değerlendirme", level=1)
p(f"Kuvvet sensörü olmadan, motor akımı ve hızdan çalışan bir momentum gözlemcisiyle temas "
  f"{f(ME['algilama_gecikmesi_ms'], 1)} ms içinde, serbest harekette yanlış alarm üretmeden algılanmıştır. "
  f"Empedans moduna geçiş kalıcı temas momentini {f(MP['kalici_temas_Nm'])} N·m'den {f(ME['kalici_temas_Nm'])} "
  f"N·m'ye indirmiş, geçişler gerilimde sıçrama olmadan yapılmıştır. Çarpmanın ilk tepesi ise çarpma hızıyla "
  f"belirlenmiş ve denetleyici değişikliğiyle az değişmiştir.")
p("Temas modunun kararlılığını örnekleme ve hesap gecikmesi belirlemektedir. Gecikme olmasaydı ikinci "
  "dereceden temas modeli her pozitif parametrede kararlı olurdu; gecikme ile sanal sönüm B_d ve sert "
  "duvarlarda ortam sertliği k_e için üst sınırlar oluşmaktadır.")
p("Sınırlar: duvar modeli doğrusal ve tek yönlüdür; dişli esnekliği, boşluğu ve Coulomb sürtünmesi yoktur; "
  "enkoder nicemlemesi ve akım ölçüm gecikmesi modellenmemiştir; gürültü düzeyleri bizim seçimimizdir. "
  "Gerçek donanımda gözlemcinin model hatası (özellikle sürtünme) yeniden ölçülmeli ve eşik ona göre "
  "ayarlanmalıdır.")

d.add_heading("Kaynakça", level=1)
grup_notu("IEEE biçimi, metindeki [n] sırasıyla. Yalnız indirilip okunmuş çalışmalar. Aday künyeler: kaynakca/Kaynakca-Adaylari.md. "
          "Motor değerlerinin kaynağı (CTMS, DC Motor Position: System Modeling) da burada yer almalı.")

d.add_heading("Ekler", level=1)
p("Kod dosyaları ve çalıştırma sırası:")
for m in ["kod/model.py — birinci tur modeli ve PID benzetimi",
          "kod/temas.py — duvar, gözlemci, empedans modu, anahtarlamalı benzetim, Routh ve ayrık model",
          "kod/analiz.py, kod/analiz_temas.py — bütün grafik ve sayılar (cikti/)",
          "kod/blok_semasi.py — blok şeması",
          "kod/arayuz.py — arayüz; kod/arayuz_test.py — pencere açmadan sınama",
          "kod/analiz_matlab.m — MATLAB karşılığı (test edilmedi)",
          "kod/rapor_uret.py — bu raporu sonuç dosyalarından üretir"]:
    madde(m)

out = KOK / "rapor" / "Kontrol-Final-Raporu.docx"
d.save(out)
print(out, f"— {sekil_no[0]} şekil, {tablo_no[0]} tablo")
