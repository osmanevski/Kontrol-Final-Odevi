# Kontrol Sistemleri final ödevi: başlangıç (4 Ara 2026, İkarus)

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
