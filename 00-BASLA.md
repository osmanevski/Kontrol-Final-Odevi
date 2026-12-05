# Kontrol Sistemleri final ödevi (İkarus notu)

## 0. İkinci tur (5 Ara 2026): temas reaksiyonlu robot kol

**Konu hocaya bildirildi:** "tek eklemli temas reaksiyonlu robot kol". Grup: Osman Çekilmez (233302006), Afşın Göktürk Babaoğlu (233302008), Adil Atik (233302072). Davranış (Osman'ın seçimi): **temas algılanınca sert konum kontrolünden uysal empedans moduna geç.** Birinci turun modeli ve PID'si serbest hareket modu olarak aynen kaldı (`kod/model.py` değişmedi).

### Ne eklendi

| Parça | Dosya | Kısaca |
|---|---|---|
| Duvar modeli | `kod/temas.py` → `Duvar` | θ > θ_w iken τ_e = max(0, k_e(θ−θ_w) + b_e θ̇); açılıp kapatılabilir, istenen anda kaldırılabilir |
| Örneklemeli benzetim | `kod/temas.py` → `benzet_temas` | Denetleyici Ts = 1 ms, komut bir sonraki örnekte uygulanır (1 örnek gecikme); fizik RK4, dt = 0.1 ms |
| Sensörsüz algılama | `kod/temas.py` | Momentum gözlemcisi (akım + hızdan), r̂ = K_O/(s+K_O)·τ_e; \|r̂\| > eşik en az t_min → temas |
| Empedans modu | `kod/temas.py` | τ = sat(K_d(θ_eq−θ) − B_d θ̇), θ_eq = θ_c + Δ, Va = Rτ/(NK); pürüzsüz giriş (sönen ofset) ve dönüş (integral yeniden kurulur); duvar kalkınca konum moduna dönüş |
| Analiz | `kod/analiz_temas.py` | Ana senaryo, yanlış alarm testi, eşik/t_min taraması, TF, Routh, kök-yer, ayrık kesin model, parametre aileleri, çapraz kontroller → `cikti/07…13`, `cikti/sonuclar_temas.json` |
| Blok şeması | `kod/blok_semasi.py` | `cikti/14_blok_semasi.png` (gözlemci ve anahtarlama dahil) |
| Arayüz | `kod/arayuz.py` (+ `kod/arayuz_test.py`) | 18 sürgü, 6 kutucuk, 4 grafik, kararlılık paneli; "Önerilen değerlere dön" duruyor |
| MATLAB | `kod/analiz_matlab.m` | 2. bölüm: temas modunun tf/Routh/rlocus/step/ayrık modeli. **Test edilmedi** |
| Rapor | `kod/rapor_uret.py` → `rapor/Kontrol-Final-Raporu.docx` | Dolu taslak, 13 şekil, 13 tablo; sayılar JSON'dan. Literatür bölümü yalnız yer tutucu. Eski `...-ISKELET.docx` artık gerekmez |
| Kaynakça | `kaynakca/Kaynakca-Adaylari.md/.json` | +23 aday (no. 35–57), Crossref'te iki kez doğrulandı, **hiçbiri okunmadı**, özet yazılmadı |

### Ana sayılar (hepsi `cikti/sonuclar_temas.json`'dan)

Varsayılanlar: 45° komut, duvar 30°, k_e = 300 N·m/rad (uçta 7.5 kN/m), b_e = 0.5; K_O = 150 rad/s, eşik 0.8 N·m, t_min 4 ms; K_d = 5, B_d = 1, τ_lim = 1 N·m, Δ = 5°; gürültü σ_i = 0.02 A, σ_ω = 0.02 rad/s; gözlemcinin Ĵ'si %10 fazla.

| | Empedans modu | Yalnız PID |
|---|---|---|
| Algılama gecikmesi | **5.0 ms** | — |
| Tepe temas momenti | 8.51 N·m | 8.60 N·m |
| Kalıcı temas momenti | **0.54 N·m** | **4.11 N·m** (12 V'ta duran motorun en büyük momenti) |
| 1 N·m üstünde kalma | 18 ms | 899 ms |

- **Tepe neden düşmüyor:** kol duvara 5.91 rad/s ile çarpıyor; yalnız kinetik enerjiden beklenen tepe 9.92 N·m. Algılama anında tepenin 8.10 N·m'si zaten oluşmuş. Tepeyi denetleyici değil çarpma hızı belirliyor; raporda dürüstçe yazıldı.
- **Yanlış alarm:** duvar yokken 3 manevra (45°, 90°, 0→90→−60→30) × Ĵ hatası −%10/0/+%10/+%20 × 5 gürültü tohumu: **0 alarm**. En büyük r̂ 0.71 N·m (eşik 0.8): pay küçük; +%20'den büyük model hatası denenmedi.
- **Kararlılık (temasta):** gecikme yokken ikinci dereceden model her pozitif parametrede kararlı; kararsızlığı örnekleme + hesap gecikmesi getiriyor. Padé (T = 1.5 ms) ile Routh, ayrık kesin model (ZOH + 1 örnek) ile özdeğer:
  - B_d sınırı: Routh 13.52, ayrık **9.68 N·m·s/rad** (bağlayıcı olan bu)
  - K_d sınırı (B_d = 1, k_e = 300): Routh 1317, ayrık 1286 N·m/rad (pratikte 12 V çok daha önce sınırlar)
  - k_e sınırı (B_d = 3): Routh 2.75e+04, ayrık 1.17e+04 N·m/rad; B_d ≤ b_t (≈0.98) iken bu modelde k_e sınırı yok
- **Pürüzsüz dönüş:** duvar 0.6 s'de kalkınca 7 ms'de konum moduna dönüyor; gerilim sıçraması ≈ 0 V. Donmuş integralle 10.2 V sıçrama ve 46.65° aşım.

### Nasıl doğrulandı
- **RK4 ↔ python-control:** temas modunda 2° basamakta benzetim ile ayrık kesin model farkı 1.7e-06 N·m; kalıcı değer K_d·k_e/(K_d+k_e)·δ_eq ile aynı. Gözlemci, K_O/(s+K_O) yanıtından en çok %2.1 ayrılıyor (Euler + örnekleme).
- **Routh ↔ kök-yer ↔ ayrık özdeğer:** K_d geçişi kök-yerden 1317.4, Routh'tan 1317.2.
- **Doğrusal olmayan benzetim:** B_d ayrık sınırın %10 altında salınım sönüyor, %10 üstünde 12 V'ta limit çevrime dönüşüyor.
- **Kalıcı temas momenti:** elle formül 0.541 N·m, benzetim 0.538 N·m.
- **Arayüz:** `kod/arayuz_test.py` pencere açmadan (Agg), python-control ve scipy engelliyken sürdü; dört ekran görüntüsü `cikti/15…18`. **Gerçek pencerede fareyle denenmedi** (Mini'nin ekranı TV).

### Test edilmeyenler
- MATLAB betiği (bu Mac'te MATLAB yok). Beklenen değerler yorum satırlarında.
- Arayüzün gerçek pencerede kullanımı.
- Word dosyası yalnız python-docx ile üretildi ve metni geri okunarak kontrol edildi; Word'de açılıp sayfa düzenine bakılmadı.

### Çalıştırma (ikinci tur)
```bash
cd "$HOME/Desktop/EEE/4. Sınıf/Kontrol Sistemleri/Final-Odevi"
.venv/bin/python kod/analiz.py          # birinci tur (değişmedi)
.venv/bin/python kod/analiz_temas.py    # ikinci tur: cikti/07…13 + sonuclar_temas.json (~5 s)
.venv/bin/python kod/blok_semasi.py     # cikti/14
.venv/bin/python kod/arayuz_test.py     # arayüzü pencere açmadan sınar, cikti/15…18
.venv/bin/python kod/rapor_uret.py      # rapor/Kontrol-Final-Raporu.docx (önceki dördünden sonra)
.venv/bin/python kod/arayuz.py          # arayüz (pencere açar; numpy + matplotlib yeter)
```
requirements.txt değişmedi.

### Açık kararlar (grubun)
1. **Duvar sertliği varsayımı:** k_e = 300 N·m/rad (uçta 7.5 kN/m), b_e = 0.5. Ölçülmüş bir değer değil. "Sert duvar" mı, "insan kolu/yumuşak engel" mi anlatılacak? Sonuçlar k_e'ye bağlı (raporda 100–3000 ailesi var).
2. **Gürültü ve model hatası:** σ_i = 0.02 A, σ_ω = 0.02 rad/s, Ĵ %10 fazla: bizim seçimimiz. Eşik 0.8 N·m bu seçime göre ayarlı.
3. **Empedans denge noktası:** θ_eq = θ_c + Δ (Δ = 5°) seçildi ki temas sürdükçe kol hafifçe dayansın ve duvar kalkınca dönüş algılanabilsin. Alternatif: θ_eq = hedef açı (klasik Hogan). Hangisi anlatılacak?
4. **Çarpma tepesi:** empedans modu tepeyi düşürmüyor (çarpma hızı belirliyor). Raporda böyle yazıldı. İstenirse sonraki adım: duvara yaklaşırken hız sınırı.
5. **MATLAB mı Python mu teslim:** hâlâ açık (aşağıda 5. bölüm, 2. madde). MATLAB'e geçilirse arayüz yeniden yazılmalı ve Air'de test edilmeli.
6. **Literatür:** 57 aday var (34 + 23), hiçbiri okunmadı. En az 20'si indirilip okunacak, özetleri okuyan yazacak. Yeni konu için öncelik önerisi: no. 35, 36, 37, 41/42, 45, 47, 55 (açık erişim). İş bölümü?
7. **Rapor metni:** taslak İkarus'un; grup okuyup kendi cümleleriyle düzeltmeli. Kapaktaki eksikler (bölüm, ders kodu, hocanın tam adı, tarih) `[GRUP: …]` notlarında.

---

# Birinci tur (4 Ara 2026), aşağısı tarihçe

Bu klasör ilk turun ürünüdür: şartlar, aday sistemler, önerilen adayda çalışan model, PID ve arayüz iskeleti, Word başlık iskeleti, doğrulanmış kaynak adayları. **Sistem seçimi senin ve grubunun kararı.** Burada yalnız öneri var.

> **Bugün son gün:** grup (en çok 3 kişi, tek de olur) ve seçilen sistem **4 Ara Cuma** Hakan hocaya yüz yüze söylenecek ("Hocam biz şunu yapmak istiyoruz"). 3 Ara kar tatili olduğu için "yarın da kabul eder belki" denmiş, kesin değil.

## 1. Şartlar (tek sayfa)

Kaynak: vault `Final-Donemi-2026-Guz.md` (hocanın 1 Ara dersindeki konuşmasının EEM 3'e 3 Ara'da yapıştırılan dökümünden). Ham sohbete bu turda bakılmadı.

| Ne isteniyor | Ayrıntı |
|---|---|
| Grup | En çok 3 kişi, tek kişi de olur |
| Bildirim | Grup + sistem, 4 Ara Cuma'ya kadar hocaya yüz yüze; üzerinde konuşulacak |
| Sistem | Bir sistem seç; **amacını ve sınırlarını** tanımla (hocanın örnekleri: araç hız kontrolü, uçak kalkış/iniş, roket, PID'li robot kol; derste robot kol gösterdi) |
| Teknik içerik | Matematiksel model, blok şeması, **parametreler değişince yanıt eğrileri** |
| Arayüz | Parametrelerin değiştirilebildiği arayüz (MATLAB, Python vb.) |
| Kod | Teslim edilir; **hocanın bilgisayarında çalışmalı** |
| Rapor | **Word**: sistem, çalışma mantığı, arayüz, değerler |
| Literatür | **En az 20 gerçek çalışma**, her biri "kim, ne yöntem, ne sonuç" özetiyle, numaralı kaynakçaya bağlı (IEEE, Google Scholar, ScienceDirect, Mendeley). Hoca uyardı: yapay zekânın verdiği referansların yarısı uydurma olabilir; makaleyi indirip kontrol etmek öğrencinin sorumluluğu |
| Yapay zekâ | Kullanılması **isteniyor**; hangi kısmın yapay zekâya yaptırıldığı dürüstçe yazılacak, sonuçlar mantıklı olmalı |
| Ağırlık | Finalin %30'u |

**Grupta net olmayanlar (uydurulmadı, hocaya sorulmalı):**
- Teslim tarihi ve teslim biçimi (elden mi, e-posta mı, çıktı mı). Geçen yılın haftalık ödevleri Word + çıktı ile elden, imzayla teslim edilmişti; final ödevi için bu bilinmiyor.
- Rapor uzunluğu veya şablonu, sunum olup olmayacağı.
- "Hocanın bilgisayarı": MATLAB sürümü ve toolbox'ları, Python kurulu mu.
- Aynı sistemi iki grubun seçmesi serbest mi.
- İkinci öğretime aynı şeyin söylenip söylenmediği.

## 2. Aday sistemler

Derste işlenenler: Laplace, transfer fonksiyonu, armatür kontrollü DC motor (vize sorusu), blok şeması/Mason, geçici ve kalıcı durum, P/I/D/PI/PD/PID (op-amp gerçeklemesi dahil), Routh-Hurwitz, kök-yer eğrisi (1 Ara). Hocanın ders notları örneklerde MATLAB (`tf`, `stepplot`) ve Ziegler–Nichols kullanıyor.

| | A. Robot kol eklemi: DC motor konum (PID) | B. Araç hız kontrolü (cruise) | C. Uçak yunuslama (pitch) açısı | D. Drone/roket irtifa kontrolü |
|---|---|---|---|---|
| Neden uygun | Hocanın kendi örneği (PID'li robot kol) + vizede çıkan DC motor modelinin doğrudan devamı; P/PD/PID, Routh ve kök-yerin üçü de anlamlı | Hocanın örneği; en basit model | Hocanın "uçak" örneğine yakın; 3. mertebe, kök-yer zengin | Hocanın "roket" örneğine yakın |
| Model kaynağı | CTMS "DC Motor Position" (gerçek motordan ölçülmüş değerler; **doğrulandı**, web arşivi 23 Oca 2025) + bizim dişli/kol varsayımımız | CTMS "Cruise Control": m = 1000 kg, b = 50 N·s/m (**sayfa okundu**) | CTMS "Aircraft Pitch" (doğrusallaştırılmış model; **bu turda sayfa açılamadı, doğrulanmadı**) | Newton: m·z̈ = T − m·g; parametre için belirli bir drone/roket kaynağı **bulunmadı** |
| Kontrol tasarımı | Routh → kök-yer → P/PD/PID, kutup yerleştirme, gerilim doyması, anti-windup, bozucu moment | 1. mertebe: P ve PI; kök-yer ve Routh önemsiz kalır | Kök-yer ile PID veya faz ilerletici | Çift integratör: PD şart, yerçekimi ileri besleme |
| Arayüzde | Açı yanıtı, motor gerilimi/akımı, kutup haritası, kararlılık; Kp/Ki/Kd, dişli, kol kütlesi, gerilim sınırı, bozucu | Hız yanıtı, kuvvet; Kp/Ki, kütle, yokuş | Yunuslama açısı yanıtı, kutuplar | İrtifa, itki; kazançlar, kütle |
| İş yükü | Orta (çoğu bu turda yapıldı) | Düşük | Orta–yüksek | Orta |
| Risk | Düşük: model türetilebilir ve savunulabilir. Sınır: kol yatay düzlemde varsayıldı | **Fazla basit görünebilir**; derste işlenen Routh/kök-yer zayıf kalır | Modeli kendin türetemezsin (hazır doğrusallaştırılmış denklem); savunması zor | Parametre kaynağı zayıf; açık çevrim kararsız, ayar hassas |

**Öneri: A (robot kol eklemi, DC motorla PID konum kontrolü).** Hocanın derste gösterdiği örnek bu ve vizede çözdüğün DC motor modelinin üstüne kuruluyor. Modeli kâğıt üzerinde türetip savunabilirsin. Dönemin bütün konuları (transfer fonksiyonu, blok şeması, Routh, kök-yer, PID) rapora doğal biçimde giriyor. Motor değerleri gerçek bir motordan ölçülmüş ve kaynaklı. Hocaya şöyle söylenebilir: *"DC motorla sürülen tek eklemli robot kolun PID ile konum kontrolü; model, Routh ve kök-yer analizi, parametreleri değiştirilebilen arayüz."*

## 3. Bu turda yapılanlar (A adayı için)

Bütün sayılar `cikti/sonuclar.json`'dan, `kod/analiz.py` çalıştırılarak alındı (4 Ara 2026, Mac mini, Python 3.11, python-control 0.10.2).

**Model.** Θ_kol(s)/Va(s) = (K/N) / ( s·[(Jeq·s + b)(L·s + R) + K²] ). Bu, vizedeki DC motor formülünün aynısı; yalnız J yerine dişliden indirgenmiş Jeq = Jm + J_kol/N² geliyor. Motor değerleri: J = 3.2284e-6 kg·m², b = 3.5077e-6 N·m·s, K = 0.0274, R = 4 Ω, L = 2.75e-6 H (CTMS). Varsayımlar: N = 50, kol 0.1 kg ve 0.2 m (ince çubuk, J = m·l²/3), ±12 V sürücü, kol yatay düzlemde.
- Açık çevrim kutupları: **0, −50.8, −1.45·10⁶**. Elektriksel zaman sabiti 0.69 µs, mekanik zaman sabiti 19.7 ms.
- L ≈ 0 ile indirgenmiş model: G ≈ 36.4 / (s(s + 50.8)). Tam modelle basamak yanıtı farkı en çok 1.1·10⁻⁵ derece (`cikti/01_acik_cevrim.png`).
- Açık çevrimde açı durmadan artar (s = 0 kutbu): 1 V'ta kalıcı hız yaklaşık 41 °/s. Konumu tutmak için geri besleme şart.

**Routh (yalnız P).** Kararlılık 0 < Kp < 2.03·10⁶ V/rad için sağlanıyor. Pratikte sınırı kararlılık değil 12 V gerilim belirler. Bu yüzden Ziegler–Nichols salınım yöntemi burada anlamsız kalıyor (kritik kazanç uygulanamayacak kadar büyük); raporda gerekçesiyle yazılmalı. Kök-yerde iki yakın kutup −25.4'te buluşup dikey ayrılıyor (`cikti/02_routh_kokyer_P.png`).

**Tasarım ölçütleri** (ilk öneri, grup değiştirebilir): aşım ≤ %5, yerleşme (±%2) ≤ 0.25 s, basamak bozucu momentte kalıcı hata 0, 45° harekette |Va| ≤ 12 V.

**Karşılaştırma** (doğrusal model; bozucu: kol miline 0.5 N·m), `cikti/03_P_PD_PID_karsilastirma.png`:

| Denetleyici | Kazançlar | Aşım | Yerleşme | Bozucuda kalıcı sapma |
|---|---|---|---|---|
| P (ζ = 0.7) | Kp = 36.2 | %4.6 | 0.165 s | 2.31° |
| PD (ωn = 40, ζ = 0.8) | Kp = 43.9, Kd = 0.362 | %1.5 | 0.094 s | 1.90° |
| PID, β = 1 | Kp = 64.25, Ki = 741.4, Kd = 0.746 | **%30.3** | 0.223 s | 0 |
| **PID, β = 0 (I-PD), öneri** | aynı kazançlar | **%0.3** | **0.187 s** | **0** |

PID kazançları kutup yerleştirmeyle bulundu: (s² + 2ζωn·s + ωn²)(s + α·ωn), ωn = 30, ζ = 0.8, α = 1, katsayılar eşitlendi (formül `kod/model.py` → `kutup_yerlestirme_PID`). β = 1'de integralin getirdiği sıfır (−Ki/Kp ≈ −11.5) %30 aşım yaratıyor. β = 0'da referans yalnız integralden giriyor: kutuplar aynı kalıyor, aşım kayboluyor. Türev her durumda ölçümden alınıyor, böylece basamak anında türev darbesi oluşmuyor.

**Doğrusal olmayan benzetim** (±12 V doyma, t = 1 s'de 0.5 N·m bozucu; RK4, adım 0.1 ms), `cikti/04_doyma_bozucu_benzetim.png`:

| Senaryo (45° adım) | Aşım | Yerleşme | Bozucu sonrası hata | En büyük gerilim / akım |
|---|---|---|---|---|
| PID β = 0 (öneri) | %0.3 | 0.187 s | ≈ 0° | 11.6 V / 1.27 A (doymaya girmiyor) |
| P | %3.0 | 0.192 s | **2.31°** | 12 V / 3.0 A |
| PID β = 1, anti-windup yok | **%56.9** | 0.331 s | ≈ 0° | 12 V / 3.0 A |
| PID β = 1, anti-windup var | %7.7 | 0.246 s | ≈ 0° | 12 V / 3.0 A |
| PID β = 1, doyma yok (ideal) | %30.4 | 0.223 s | ≈ 0° | 50.5 V / 12.6 A (gerçekte verilemez) |

Çapraz kontrol: doyma kapalıyken bu benzetim (%30.35 aşım, 0.223 s) ile python-control'ün doğrusal hesabı (%30.29, 0.223 s) aynı sonucu veriyor. İkisi ayrı yöntem: biri elle yazılmış RK4, öteki transfer fonksiyonu.

**Arayüz** (`kod/arayuz.py`): Python + matplotlib. Sürgüler: Kp, Ki, Kd, β, hedef açı, dişli oranı, kol kütlesi, gerilim sınırı, bozucu moment. Kutucuklar: doyma, anti-windup. "Önerilen PID'ye dön" düğmesi var. Gösterdikleri: açı yanıtı, gerilim, kapalı çevrim kutupları, KARARLI/KARARSIZ etiketi ve ölçütler. Yalnız numpy ve matplotlib ister.
- Pencere açmadan (Agg) programla sürülerek test edildi; python-control yokken de çalıştı. Ekran görüntüleri: `cikti/05_arayuz_oneri.png`, `cikti/06_arayuz_kararsiz_ornek.png`. İkincisinde Kp = 10, Ki = 2000, Kd = 0: Routh'un öngördüğü gibi kutuplar sağ yarı düzlemde (+6.2 ± 33.4j) ve doyma yüzünden sabit genlikli salınım var.
- **Gerçek pencerede (fareyle) açılıp denenmedi.** Mini'nin ekranı TV olduğu için pencere açılmadı.

**MATLAB** (`kod/analiz_matlab.m`): Python analizinin `tf`/`step`/`rlocus` karşılığı, beklenen değerler yorum satırlarında. **Test edilmedi:** Mac mini'de MATLAB kurulu değil (`/Applications`'ta yok; bellekteki kayıt MacBook Air'e ait olmalı).

**Word iskeleti:** `rapor/Kontrol-Final-Raporu-ISKELET.docx`. Başlıklar ve her başlığın altında gri "ne yazılacak" notu, ayrıca yapay zekâ beyanı tablosu. Metin yazılmadı.

**Kaynakça:** `kaynakca/Kaynakca-Adaylari.md` (+ `.json`). **34 aday**: 30 dergi makalesi, 2 konferans bildirisi, 2 kitap. Her DOI 4 Ara'da Crossref API'den iki kez, iki ayrı çalıştırmayla çekildi: 34'ünün başlığı eşleşiyor. İki kayıtta yıl çevrimiçi/basılı farkı var: Petrovas 2017/2018, Yang 2010/2012. Biri Türkçe: kök-yer ve Bode ile DC motor konum kontrolü (Iğdır Üniv. FBE Dergisi, 2021).
- Özetler yalnız Crossref'teki özet alanından yazıldı; 12 kayıtta bu alan yok.
- **Hiçbiri tam metinden okunmadı.** Hocanın şartı gereği her makale indirilip okunmadan rapora girmemeli.
- Elle bakılacaklar dosyanın içinde yazıyor: Ziegler–Nichols 1942'nin dergi adı, Siciliano kitabının alt başlığı, yazar baş harfleri.

## 4. Çalıştırma

```bash
cd "$HOME/Desktop/EEE/4. Sınıf/Kontrol Sistemleri/Final-Odevi"
.venv/bin/python kod/analiz.py      # grafikler + cikti/sonuclar.json (pencere açmaz)
.venv/bin/python kod/arayuz.py      # arayüz (pencere açar)
.venv/bin/python kod/rapor_iskeleti.py
```
Başka bilgisayarda: `pip install -r requirements.txt` (analiz için python-control gerekir; arayüz için yalnız numpy + matplotlib).

## 5. Sabah karar verilecekler

1. **Sistem ve grup:** A mı, başka bir aday mı; grupta kim var. Bugün hocaya söylenecek.
2. **Arayüz teknolojisi:** Hocanın ders notları MATLAB kullanıyor. Kod MATLAB'de mi teslim edilsin, Python'da mı kalsın? Python'u hocanın bilgisayarında çalıştırmak kurulum ister. MATLAB'e geçilirse arayüzün `uifigure` ile yeniden yazılması ve bir MATLAB'de (Air) test edilmesi gerekir. Hocaya sorulabilir: "Python olur mu, sizde MATLAB hangi sürüm?"
3. **Tasarım ölçütleri ve varsayımlar:** %5 / 0.25 s / 12 V / N = 50 / yatay kol uygun mu? Kol dikey olsun istenirse yerçekimi momenti eklenir ve model doğrusal olmaz (sin θ).
4. Hocaya sorulacaklar: teslim tarihi ve biçimi, rapor uzunluğu, sunum olup olmadığı.
5. 34 adaydan hangi 20+ makale indirilip okunacak, iş grupta nasıl bölünecek.
