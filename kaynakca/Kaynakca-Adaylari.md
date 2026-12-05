# Kaynakça adayları — DC motorlu tek eklemli robot kol, PID, kök-yer, Routh-Hurwitz

> **5 Ara 2026, ikinci tur:** konu "tek eklemli temas reaksiyonlu robot kol" olunca 23 aday daha eklendi (no. 35–57: çarpışma algılama, bozucu gözlemcisi, empedans kontrolü, güvenli temas). Dosyanın sonunda, ayrı bölümde. Toplam 57; **hiçbiri okunmadı.**

**Tarih:** 4 Aralık 2026 · **Kayıt sayısı:** 34 (dergi 30, konferans 2, kitap 2)

**Doğrulama yöntemi:** Her kaydın DOI'si Crossref REST API ile (`https://api.crossref.org/works/<DOI>`) sorgulandı; başlık, yazarlar, yıl, dergi/konferans, cilt/sayı/sayfa ve lisans bilgisi doğrudan dönen JSON'dan alındı, bellekten yazılmadı. Yazar alanı Crossref'te boş olan ve yayıncı sayfası okunamayan kayıtlar listeye alınmadı (bkz. Elenenler). Açık erişim yalnız Crossref `license` alanında Creative Commons/açık erişim lisansı varsa "evet" olarak işaretlendi; diğerleri "bilinmiyor".

> **Uyarı:** Özetler makalelerin tam metni okunarak değil, Crossref'teki özet (abstract) alanından yazıldı. Özeti Crossref'te olmayanlarda "özet okunmadı" yazıyor. Ödeve girmeden önce her makale indirilip okunmalı; IEEE künyesindeki yazar baş harfleri Crossref'teki ad alanından otomatik üretildi, son kontrol yapılmalı.

**Grup dağılımı:** DC motor konum/hız kontrolü: 11; Robot manipülatör/eklem kontrolü: 7; PID ayarlama yöntemleri/derlemeler: 7; Diğer (parametre tanılama/anti-windup/sürtünme): 7; Kitap (robotik): 1; Kitap (PID): 1

## Özet tablo

| No | Yazar(lar), yıl | Başlık | Yayın yeri | Tür | Grup | Açık erişim |
|---|---|---|---|---|---|---|
| 1 | ÖZDAĞ vd., 2021 | Kök Yer Eğrisi ve Bode Diyagramı ile Gerçek Zamanlı DC Motor Konum Kontrolü İçin Faz İlerlemeli-Gerilemeli Denetleyici Tasarımı | Iğdır Üniversitesi Fen Bilimleri Enstitüsü Dergisi | dergi | DC motor konum/hız kontrolü | bilinmiyor |
| 2 | Jallad ve Badran, 2024 | Firefly algorithm tuning of PID position control of DC motor using parameter estimator toolbox | Bulletin of Electrical Engineering and Informatics | dergi | DC motor konum/hız kontrolü | evet |
| 3 | Flores-Moran vd., 2020 | Particle Swarm Optimization and Genetic Algorithm PID for DC motor position controllers | 2020 IEEE ANDESCON | konferans | DC motor konum/hız kontrolü | bilinmiyor |
| 4 | Flores-Moran vd., 2018 | Genetic algorithm and fuzzy self-tuning PID for DC motor position controllers | 2018 19th International Carpathian Control Conference (ICCC) | konferans | DC motor konum/hız kontrolü | bilinmiyor |
| 5 | Bitriá ve Palacín, 2022 | Optimal PID Control of a Brushed DC Motor with an Embedded Low-Cost Magnetic Quadrature Encoder for Improved Step Overshoot and Undershoot Responses in a Mobile Robot Application | Sensors | dergi | DC motor konum/hız kontrolü | evet |
| 6 | Sabir ve Khan, 2014 | Optimal Design of PID Controller for the Speed Control of DC Motor by Using Metaheuristic Techniques | Advances in Artificial Neural Systems | dergi | DC motor konum/hız kontrolü | evet |
| 7 | Rahayu vd., 2022 | Particle Swarm Optimization (PSO) Tuning of PID Control on DC Motor | International Journal of Robotics and Control Systems | dergi | DC motor konum/hız kontrolü | evet |
| 8 | Kofinas ve Dounis, 2018 | Fuzzy Q-Learning Agent for Online Tuning of PID Controller for DC Motor Speed Control | Algorithms | dergi | DC motor konum/hız kontrolü | evet |
| 9 | Hekimoglu, 2019 | Optimal Tuning of Fractional Order PID Controller for DC Motor Speed Control via Chaotic Atom Search Optimization Algorithm | IEEE Access | dergi | DC motor konum/hız kontrolü | evet |
| 10 | Niembro-Ceceña vd., 2022 | Auto-Regression Model-Based Off-Line PID Controller Tuning: An Adaptive Strategy for DC Motor Control | Micromachines | dergi | DC motor konum/hız kontrolü | evet |
| 11 | Wubu vd., 2024 | Particle Swarm Optimization Algorithm Based Fuzzy PID Controller Design for Speed Tracking Control of Separately Excited DC Motor | Advanced Control for Applications | dergi | DC motor konum/hız kontrolü | bilinmiyor |
| 12 | Takegaki ve Arimoto, 1981 | A New Feedback Method for Dynamic Control of Manipulators | Journal of Dynamic Systems, Measurement, and Control | dergi | Robot manipülatör/eklem kontrolü | bilinmiyor |
| 13 | Kelly, 1997 | PD Control with Desired Gravity Compensation of Robotic Manipulators | The International Journal of Robotics Research | dergi | Robot manipülatör/eklem kontrolü | bilinmiyor |
| 14 | Luh vd., 1980 | On-Line Computational Scheme for Mechanical Manipulators | Journal of Dynamic Systems, Measurement, and Control | dergi | Robot manipülatör/eklem kontrolü | bilinmiyor |
| 15 | Xu ve Qiao, 2013 | Robust Adaptive PID Control of Robot Manipulator with Bounded Disturbances | Mathematical Problems in Engineering | dergi | Robot manipülatör/eklem kontrolü | evet |
| 16 | Bi, 2020 | Control of Robot Arm Motion Using Trapezoid Fuzzy Two-Degree-of-Freedom PID Algorithm | Symmetry | dergi | Robot manipülatör/eklem kontrolü | evet |
| 17 | Mohamed vd., 2023 | Neural Fractional Order PID Controllers Design for 2-Link Rigid Robot Manipulator | Fractal and Fractional | dergi | Robot manipülatör/eklem kontrolü | evet |
| 18 | Li vd., 2013 | Adaptive fuzzy output feedback control for a single-link flexible robot manipulator driven DC motor via backstepping | Nonlinear Analysis: Real World Applications | dergi | Robot manipülatör/eklem kontrolü | bilinmiyor |
| 19 | Ziegler ve Nichols, 1942 | Optimum Settings for Automatic Controllers | Journal of Fluids Engineering | dergi | PID ayarlama yöntemleri/derlemeler | bilinmiyor |
| 20 | Ang vd., 2005 | PID control system analysis, design, and technology | IEEE Transactions on Control Systems Technology | dergi | PID ayarlama yöntemleri/derlemeler | bilinmiyor |
| 21 | Åström ve Hägglund, 2001 | The future of PID control | Control Engineering Practice | dergi | PID ayarlama yöntemleri/derlemeler | bilinmiyor |
| 22 | Åström ve Hägglund, 2004 | Revisiting the Ziegler–Nichols step response method for PID control | Journal of Process Control | dergi | PID ayarlama yöntemleri/derlemeler | bilinmiyor |
| 23 | Skogestad, 2003 | Simple analytic rules for model reduction and PID controller tuning | Journal of Process Control | dergi | PID ayarlama yöntemleri/derlemeler | bilinmiyor |
| 24 | Åström ve Hägglund, 1984 | Automatic tuning of simple regulators with specifications on phase and amplitude margins | Automatica | dergi | PID ayarlama yöntemleri/derlemeler | bilinmiyor |
| 25 | Gaing, 2004 | A Particle Swarm Optimization Approach for Optimum Design of PID Controller in AVR System | IEEE Transactions on Energy Conversion | dergi | PID ayarlama yöntemleri/derlemeler | bilinmiyor |
| 26 | Wu, 2012 | DC Motor Parameter Identification Using Speed Step Responses | Modelling and Simulation in Engineering | dergi | Diğer (parametre tanılama/anti-windup/sürtünme) | evet |
| 27 | Fazdi ve Hsueh, 2023 | Parameters Identification of a Permanent Magnet DC Motor: A Review | Electronics | dergi | Diğer (parametre tanılama/anti-windup/sürtünme) | evet |
| 28 | Petrovas vd., 2018 | DC motor parameter identification using equation error method | Electrical Engineering | dergi | Diğer (parametre tanılama/anti-windup/sürtünme) | bilinmiyor |
| 29 | Yang, 2012 | A new anti‐windup strategy for PID controllers with derivative filters | Asian Journal of Control | dergi | Diğer (parametre tanılama/anti-windup/sürtünme) | bilinmiyor |
| 30 | Kothare vd., 1994 | A unified framework for the study of anti-windup designs | Automatica | dergi | Diğer (parametre tanılama/anti-windup/sürtünme) | bilinmiyor |
| 31 | Armstrong-Hélouvry vd., 1994 | A survey of models, analysis tools and compensation methods for the control of machines with friction | Automatica | dergi | Diğer (parametre tanılama/anti-windup/sürtünme) | muhtemelen |
| 32 | Wit vd., 1995 | A new model for control of systems with friction | IEEE Transactions on Automatic Control | dergi | Diğer (parametre tanılama/anti-windup/sürtünme) | bilinmiyor |
| 33 | Siciliano vd., 2009 | Robotics | Springer London — Advanced Textbooks in Control and Signal Processing | kitap | Kitap (robotik) | bilinmiyor |
| 34 | Visioli, 2006 | Practical PID Control | Springer London — Advances in Industrial Control | kitap | Kitap (PID) | bilinmiyor |

## Ayrıntılı liste

### 1. Kök Yer Eğrisi ve Bode Diyagramı ile Gerçek Zamanlı DC Motor Konum Kontrolü İçin Faz İlerlemeli-Gerilemeli Denetleyici Tasarımı

- **Künye (IEEE):** [1] M. Özdağ, T. Yaren, and S. Kizir, "Kök Yer Eğrisi ve Bode Diyagramı ile Gerçek Zamanlı DC Motor Konum Kontrolü İçin Faz İlerlemeli-Gerilemeli Denetleyici Tasarımı," *Iğdır Üniversitesi Fen Bilimleri Enstitüsü Dergisi*, vol. 11, no. 3, pp. 1874–1886, Sep. 2021.
- **DOI:** https://doi.org/10.21597/jist.865095
- **Tür:** dergi · **Grup:** DC motor konum/hız kontrolü · **Açık erişim:** bilinmiyor
- **Özet (TR):** Deneysel verilerden kara kutu tanılamayla elde edilen DC motor modeli üzerinde, gerçek zamanlı konum kontrolü için faz ilerlemeli ve ilerlemeli–gerilemeli denetleyiciler kök-yer eğrisi ve Bode yöntemleriyle tasarlanmış (STM32F4 + MATLAB/Waijung). Her iki yöntemle tasarlanan denetleyicilerin deney düzeneğinde başarılı performans gösterdiği raporlanıyor.
- **Doğrulama:** Crossref API (4 Aralık 2026)

### 2. Firefly algorithm tuning of PID position control of DC motor using parameter estimator toolbox

- **Künye (IEEE):** [2] J. Jallad and O. Badran, "Firefly algorithm tuning of PID position control of DC motor using parameter estimator toolbox," *Bulletin of Electrical Engineering and Informatics*, vol. 13, no. 2, pp. 916–929, Apr. 2024.
- **DOI:** https://doi.org/10.11591/eei.v13i2.6216
- **Tür:** dergi · **Grup:** DC motor konum/hız kontrolü · **Açık erişim:** evet (BY-SA 4.0)
- **Özet (TR):** DC motorun açısal konum kontrolü için parametreleri MATLAB Parameter Estimator ile kestirilmiş, PID kazançları ateş böceği algoritmasıyla (FA) optimize edilip PIC16F877A üzerinde uygulanmış. Basamak girişinde aşma ve salınım olmadan istenen konuma ulaşıldığı bildiriliyor.
- **Doğrulama:** Crossref API (4 Aralık 2026)

### 3. Particle Swarm Optimization and Genetic Algorithm PID for DC motor position controllers

- **Künye (IEEE):** [3] E. Flores-Moran, W. Yanez-Pazmino, L. Espin-Pazmino, I. Carrera-Manosalvas, and J. Barzola-Monteses, "Particle Swarm Optimization and Genetic Algorithm PID for DC motor position controllers," in *Proc. 2020 IEEE ANDESCON*, pp. 1–6, Oct. 2020.
- **DOI:** https://doi.org/10.1109/andescon50619.2020.9272127
- **Tür:** konferans · **Grup:** DC motor konum/hız kontrolü · **Açık erişim:** bilinmiyor
- **Özet (TR):** özet okunmadı — makaleyi indirip okumak gerekiyor
- **Doğrulama:** Crossref API (4 Aralık 2026)

### 4. Genetic algorithm and fuzzy self-tuning PID for DC motor position controllers

- **Künye (IEEE):** [4] E. Flores-Moran, W. Yanez-Pazmino, and J. Barzola-Monteses, "Genetic algorithm and fuzzy self-tuning PID for DC motor position controllers," in *Proc. 2018 19th International Carpathian Control Conference (ICCC)*, pp. 162–168, May 2018.
- **DOI:** https://doi.org/10.1109/carpathiancc.2018.8399621
- **Tür:** konferans · **Grup:** DC motor konum/hız kontrolü · **Açık erişim:** bilinmiyor
- **Özet (TR):** özet okunmadı — makaleyi indirip okumak gerekiyor
- **Doğrulama:** Crossref API (4 Aralık 2026)

### 5. Optimal PID Control of a Brushed DC Motor with an Embedded Low-Cost Magnetic Quadrature Encoder for Improved Step Overshoot and Undershoot Responses in a Mobile Robot Application

- **Künye (IEEE):** [5] R. Bitriá and J. Palacín, "Optimal PID Control of a Brushed DC Motor with an Embedded Low-Cost Magnetic Quadrature Encoder for Improved Step Overshoot and Undershoot Responses in a Mobile Robot Application," *Sensors*, vol. 22, no. 20, Art. no. 7817, Oct. 2022.
- **DOI:** https://doi.org/10.3390/s22207817
- **Tür:** dergi · **Grup:** DC motor konum/hız kontrolü · **Açık erişim:** evet (BY 4.0)
- **Özet (TR):** Düşük maliyetli manyetik kuadratür enkoderli fırçalı DC motorun hız PID kontrolü incelenmiş; enkoder geri beslemesinin simülasyonda görülmeyen hatalar ürettiği deneysel olarak gösterilmiş ve basamak aşma/altına inme yanıtını iyileştiren pratik bir optimizasyon yaklaşımı önerilmiş. Yaklaşım üç tekerlekli çok yönlü bir mobil robotta uygulanmış.
- **Doğrulama:** Crossref API (4 Aralık 2026)

### 6. Optimal Design of PID Controller for the Speed Control of DC Motor by Using Metaheuristic Techniques

- **Künye (IEEE):** [6] M. M. Sabir and J. A. Khan, "Optimal Design of PID Controller for the Speed Control of DC Motor by Using Metaheuristic Techniques," *Advances in Artificial Neural Systems*, vol. 2014, pp. 1–8, Dec. 2014.
- **DOI:** https://doi.org/10.1155/2014/126317
- **Tür:** dergi · **Grup:** DC motor konum/hız kontrolü · **Açık erişim:** evet (BY 3.0)
- **Özet (TR):** DC motor hız kontrolü için PID tasarımında bazı metasezgisel algoritmalar incelenmiş ve bunlar klasik ayarlama teknikleriyle kapsamlı biçimde karşılaştırılmış. Amaç en iyi PID tasarım/ayarlama tekniğini seçmek.
- **Doğrulama:** Crossref API (4 Aralık 2026)

### 7. Particle Swarm Optimization (PSO) Tuning of PID Control on DC Motor

- **Künye (IEEE):** [7] E. S. Rahayu, A. Ma'arif, and A. Çakan, "Particle Swarm Optimization (PSO) Tuning of PID Control on DC Motor," *International Journal of Robotics and Control Systems*, vol. 2, no. 2, pp. 435–447, Jul. 2022.
- **DOI:** https://doi.org/10.31763/ijrcs.v2i2.476
- **Tür:** dergi · **Grup:** DC motor konum/hız kontrolü · **Açık erişim:** evet (BY-SA 4.0)
- **Özet (TR):** DC motor hız kontrolünde PID kazançları parçacık sürüsü optimizasyonu (PSO) ile ayarlanmış; Simulink'te aşmasız (Kp=8,91, Ki=2,15, Kd=0,32) sonuç, Arduino donanım testinde de kararlı hız yanıtı elde edilmiş.
- **Doğrulama:** Crossref API (4 Aralık 2026)

### 8. Fuzzy Q-Learning Agent for Online Tuning of PID Controller for DC Motor Speed Control

- **Künye (IEEE):** [8] P. Kofinas and A. I. Dounis, "Fuzzy Q-Learning Agent for Online Tuning of PID Controller for DC Motor Speed Control," *Algorithms*, vol. 11, no. 10, Art. no. 148, Sep. 2018.
- **DOI:** https://doi.org/10.3390/a11100148
- **Tür:** dergi · **Grup:** DC motor konum/hız kontrolü · **Açık erişim:** evet (BY 4.0)
- **Özet (TR):** DC motor hız kontrolünde PID kazançları önce Ziegler–Nichols ile belirlenip ardından bulanık Q-öğrenme ajanıyla çevrimiçi uyarlanmış (her kazanç %0–50 değiştirilebilir). Simülasyonda klasik PID'ye göre yerleşme süresi kısalmış ve geçici rejimde salınımlar azalmış.
- **Doğrulama:** Crossref API (4 Aralık 2026)

### 9. Optimal Tuning of Fractional Order PID Controller for DC Motor Speed Control via Chaotic Atom Search Optimization Algorithm

- **Künye (IEEE):** [9] B. Hekimoglu, "Optimal Tuning of Fractional Order PID Controller for DC Motor Speed Control via Chaotic Atom Search Optimization Algorithm," *IEEE Access*, vol. 7, pp. 38100–38114, 2019.
- **DOI:** https://doi.org/10.1109/access.2019.2905961
- **Tür:** dergi · **Grup:** DC motor konum/hız kontrolü · **Açık erişim:** evet (IEEE Access, tamamen açık erişimli dergi; Crossref lisansı OAPA)
- **Özet (TR):** özet okunmadı — makaleyi indirip okumak gerekiyor
- **Doğrulama:** Crossref API (4 Aralık 2026)

### 10. Auto-Regression Model-Based Off-Line PID Controller Tuning: An Adaptive Strategy for DC Motor Control

- **Künye (IEEE):** [10] J. Niembro-Ceceña, R. Gómez-Loenzo, J. Rodríguez-Reséndiz, O. Rodríguez-Abreo, and Á. Odry, "Auto-Regression Model-Based Off-Line PID Controller Tuning: An Adaptive Strategy for DC Motor Control," *Micromachines*, vol. 13, no. 8, Art. no. 1264, Aug. 2022.
- **DOI:** https://doi.org/10.3390/mi13081264
- **Tür:** dergi · **Grup:** DC motor konum/hız kontrolü · **Açık erişim:** evet (BY 4.0)
- **Özet (TR):** Fırçalı DC motorda zamanla değişen zıt EMK parametresi ARMA zaman serisi modeliyle kestirilmiş ve PID kazançları Simulink ayarlama araç kutusuyla çevrimdışı yeniden ayarlanmış. Karşılaştırmalı çalışmada bu yeniden ayarlamanın aynı bozucu koşullarda benzer performans sağladığı ve uyarlamalı kontrole alternatif olabileceği gösterilmiş.
- **Doğrulama:** Crossref API (4 Aralık 2026)

### 11. Particle Swarm Optimization Algorithm Based Fuzzy PID Controller Design for Speed Tracking Control of Separately Excited DC Motor

- **Künye (IEEE):** [11] D. A. Wubu, A. O. Salau, and G. K. Alitasb, "Particle Swarm Optimization Algorithm Based Fuzzy PID Controller Design for Speed Tracking Control of Separately Excited DC Motor," *Advanced Control for Applications*, vol. 6, no. 4, Art. no. e237, Dec. 2024.
- **DOI:** https://doi.org/10.1002/adc2.237
- **Tür:** dergi · **Grup:** DC motor konum/hız kontrolü · **Açık erişim:** bilinmiyor
- **Özet (TR):** Ayrık uyartımlı DC motorun hız takibi için bulanık PID denetleyicinin giriş/çıkış ölçekleme kazançları PSO ile optimize edilmiş (MATLAB/Simulink). Z–N ve PSO ayarlı PID ile klasik bulanık PID'ye göre bozucu bastırma ve yörünge takibinde daha iyi sonuç raporlanmış.
- **Doğrulama:** Crossref API (4 Aralık 2026)

### 12. A New Feedback Method for Dynamic Control of Manipulators

- **Künye (IEEE):** [12] M. Takegaki and S. Arimoto, "A New Feedback Method for Dynamic Control of Manipulators," *Journal of Dynamic Systems, Measurement, and Control*, vol. 103, no. 2, pp. 119–125, Jun. 1981.
- **DOI:** https://doi.org/10.1115/1.3139651
- **Tür:** dergi · **Grup:** Robot manipülatör/eklem kontrolü · **Açık erişim:** bilinmiyor
- **Özet (TR):** Manipülatörlerin dinamik kontrolüne mekanik bakış açısıyla yaklaşılmış; genelleştirilmiş koordinatlar ve türevlerinin doğrusal geri beslemesinin (PD) büyük hareketlerde etkili olduğu gösterilmiş ve mikrobilgisayarla uygulanabilir görev-koordinatlı kontrol önerilmiş. Etkinlik bilgisayar simülasyonuyla doğrulanmış.
- **Doğrulama:** Crossref API (4 Aralık 2026)

### 13. PD Control with Desired Gravity Compensation of Robotic Manipulators

- **Künye (IEEE):** [13] R. Kelly, "PD Control with Desired Gravity Compensation of Robotic Manipulators," *The International Journal of Robotics Research*, vol. 16, no. 5, pp. 660–672, Oct. 1997.
- **DOI:** https://doi.org/10.1177/027836499701600505
- **Tür:** dergi · **Grup:** Robot manipülatör/eklem kontrolü · **Açık erişim:** bilinmiyor
- **Özet (TR):** İstenen yerçekimi kompanzasyonlu PD kontrolün literatürdeki önemli yönlerini derleyen makale: çözümlerin sınırlılığı, denge tekliği, Takegaki–Arimoto global asimptotik kararlılık analizi ve katı Lyapunov fonksiyonlu alternatif. Parametrik belirsizliğe dayanıklılık, uyarlamalı sürüm ve elastik eklemli robotlara genişletme de ele alınmış.
- **Doğrulama:** Crossref API (4 Aralık 2026) — Not: Crossref başlığında 'A Review' alt başlığı yok.

### 14. On-Line Computational Scheme for Mechanical Manipulators

- **Künye (IEEE):** [14] J. Y. S. Luh, M. W. Walker, and R. P. C. Paul, "On-Line Computational Scheme for Mechanical Manipulators," *Journal of Dynamic Systems, Measurement, and Control*, vol. 102, no. 2, pp. 69–76, Jun. 1980.
- **DOI:** https://doi.org/10.1115/1.3149599
- **Tür:** dergi · **Grup:** Robot manipülatör/eklem kontrolü · **Açık erişim:** bilinmiyor
- **Özet (TR):** Manipülatör eklem torklarının (ters dinamik) Newton–Euler formülasyonuyla hızların/ivmelerin tabandan uca, kuvvetlerin uçtan tabana bağ bağ aktarılmasıyla hesaplanması önerilmiş. Hesap yükü bağ sayısıyla doğrusal artıyor (Lagrange'da dördüncü kuvvetle); Stanford kolu için ortalama 4,5 ms ile ≥60 Hz çevrimiçi kontrol mümkün.
- **Doğrulama:** Crossref API (4 Aralık 2026)

### 15. Robust Adaptive PID Control of Robot Manipulator with Bounded Disturbances

- **Künye (IEEE):** [15] J. Xu and L. Qiao, "Robust Adaptive PID Control of Robot Manipulator with Bounded Disturbances," *Mathematical Problems in Engineering*, vol. 2013, pp. 1–13, 2013.
- **DOI:** https://doi.org/10.1155/2013/535437
- **Tür:** dergi · **Grup:** Robot manipülatör/eklem kontrolü · **Açık erişim:** evet (BY 3.0)
- **Özet (TR):** Sınırlı dış bozuculu robot manipülatörler için, bozucu üst sınırı bilinen ve bilinmeyen durumlarda iki dayanıklı uyarlamalı PID şeması önerilmiş; global asimptotik kararlılık Lyapunov teorisi ve Barbalat lemmasıyla kanıtlanmış. İki serbestlik dereceli düzlemsel manipülatör simülasyonunda uyarlamalı PD yöntemlerine üstünlük gösterilmiş.
- **Doğrulama:** Crossref API (4 Aralık 2026)

### 16. Control of Robot Arm Motion Using Trapezoid Fuzzy Two-Degree-of-Freedom PID Algorithm

- **Künye (IEEE):** [16] M. Bi, "Control of Robot Arm Motion Using Trapezoid Fuzzy Two-Degree-of-Freedom PID Algorithm," *Symmetry*, vol. 12, no. 4, Art. no. 665, Apr. 2020.
- **DOI:** https://doi.org/10.3390/sym12040665
- **Tür:** dergi · **Grup:** Robot manipülatör/eklem kontrolü · **Açık erişim:** evet (BY 4.0)
- **Özet (TR):** İki serbestlik dereceli eklemli manipülatörün matematiksel modeli kurulmuş, yamuk üyelik fonksiyonlu bulanık iki serbestlik dereceli PID ile hareket kontrolü ve gradyan modelli yörünge planlama tasarlanmış. Deneysel sonuçların önerilen algoritmanın etkinliğini doğruladığı belirtiliyor.
- **Doğrulama:** Crossref API (4 Aralık 2026)

### 17. Neural Fractional Order PID Controllers Design for 2-Link Rigid Robot Manipulator

- **Künye (IEEE):** [17] M. J. Mohamed, B. K. Oleiwi, L. H. Abood, A. T. Azar, and I. A. Hameed, "Neural Fractional Order PID Controllers Design for 2-Link Rigid Robot Manipulator," *Fractal and Fractional*, vol. 7, no. 9, Art. no. 693, Sep. 2023.
- **DOI:** https://doi.org/10.3390/fractalfract7090693
- **Tür:** dergi · **Grup:** Robot manipülatör/eklem kontrolü · **Açık erişim:** evet (BY 4.0)
- **Özet (TR):** İki bağlı rijit manipülatörde yörünge takibi için tam ve kesirli dereceli PID ile sinir ağlarını birleştiren altı hibrit denetleyici yapısı önerilmiş; parametreler Gorilla Troops Optimizer ile ITSE en küçüklenerek ayarlanmış. Başlangıç konumu, bozucu ve parametre değişimlerine karşı en iyi performansı NN-FOPID vermiş.
- **Doğrulama:** Crossref API (4 Aralık 2026)

### 18. Adaptive fuzzy output feedback control for a single-link flexible robot manipulator driven DC motor via backstepping

- **Künye (IEEE):** [18] Y. Li, S. Tong, and T. Li, "Adaptive fuzzy output feedback control for a single-link flexible robot manipulator driven DC motor via backstepping," *Nonlinear Analysis: Real World Applications*, vol. 14, no. 1, pp. 483–494, Feb. 2013.
- **DOI:** https://doi.org/10.1016/j.nonrwa.2012.07.010
- **Tür:** dergi · **Grup:** Robot manipülatör/eklem kontrolü · **Açık erişim:** bilinmiyor
- **Özet (TR):** özet okunmadı — makaleyi indirip okumak gerekiyor
- **Doğrulama:** Crossref API (4 Aralık 2026)

### 19. Optimum Settings for Automatic Controllers

- **Künye (IEEE):** [19] J. G. Ziegler and N. B. Nichols, "Optimum Settings for Automatic Controllers," *Journal of Fluids Engineering*, vol. 64, no. 8, pp. 759–765, Nov. 1942.
- **DOI:** https://doi.org/10.1115/1.4019264
- **Tür:** dergi · **Grup:** PID ayarlama yöntemleri/derlemeler · **Açık erişim:** bilinmiyor
- **Özet (TR):** Denetleyicilerdeki üç temel kontrol etkisi (oransal, integral, türev) incelenip birimler önerilmiş; süreçler kontrol edilebilirliklerini belirleyen iki özelliğe göre sınıflandırılmış. Gecikme ve birim tepki hızından denetleyici ayarlarını veren formüller (Ziegler–Nichols kuralları) ve sahada hızlı ayar yöntemi sunulmuş.
- **Doğrulama:** Crossref API (4 Aralık 2026) — Not: Crossref bu 1942 kaydının dergi adını ASME'nin bugünkü eşlemesiyle 'Journal of Fluids Engineering' olarak veriyor; özgün yayın Transactions of the ASME'dir (bu bilgi Crossref'te yok, kaynakçada nasıl yazılacağı kontrol edilmeli). 1993'te J. Dyn. Sys., Meas., Control 115(2B):220–222'de yeniden basıldı (doi:10.1115/1.2899060, Crossref ile doğrulandı).

### 20. PID control system analysis, design, and technology

- **Künye (IEEE):** [20] K. H. Ang, G. Chong, and Y. Li, "PID control system analysis, design, and technology," *IEEE Transactions on Control Systems Technology*, vol. 13, no. 4, pp. 559–576, Jul. 2005.
- **DOI:** https://doi.org/10.1109/tcst.2005.847331
- **Tür:** dergi · **Grup:** PID ayarlama yöntemleri/derlemeler · **Açık erişim:** bilinmiyor
- **Özet (TR):** özet okunmadı — makaleyi indirip okumak gerekiyor
- **Doğrulama:** Crossref API (4 Aralık 2026)

### 21. The future of PID control

- **Künye (IEEE):** [21] K. J. Åström and T. Hägglund, "The future of PID control," *Control Engineering Practice*, vol. 9, no. 11, pp. 1163–1175, Nov. 2001.
- **DOI:** https://doi.org/10.1016/s0967-0661(01)00062-4
- **Tür:** dergi · **Grup:** PID ayarlama yöntemleri/derlemeler · **Açık erişim:** bilinmiyor
- **Özet (TR):** özet okunmadı — makaleyi indirip okumak gerekiyor
- **Doğrulama:** Crossref API (4 Aralık 2026)

### 22. Revisiting the Ziegler–Nichols step response method for PID control

- **Künye (IEEE):** [22] K. J. Åström and T. Hägglund, "Revisiting the Ziegler–Nichols step response method for PID control," *Journal of Process Control*, vol. 14, no. 6, pp. 635–650, Sep. 2004.
- **DOI:** https://doi.org/10.1016/j.jprocont.2004.01.002
- **Tür:** dergi · **Grup:** PID ayarlama yöntemleri/derlemeler · **Açık erişim:** bilinmiyor
- **Özet (TR):** özet okunmadı — makaleyi indirip okumak gerekiyor
- **Doğrulama:** Crossref API (4 Aralık 2026)

### 23. Simple analytic rules for model reduction and PID controller tuning

- **Künye (IEEE):** [23] S. Skogestad, "Simple analytic rules for model reduction and PID controller tuning," *Journal of Process Control*, vol. 13, no. 4, pp. 291–309, Jun. 2003.
- **DOI:** https://doi.org/10.1016/s0959-1524(02)00062-8
- **Tür:** dergi · **Grup:** PID ayarlama yöntemleri/derlemeler · **Açık erişim:** bilinmiyor
- **Özet (TR):** özet okunmadı — makaleyi indirip okumak gerekiyor
- **Doğrulama:** Crossref API (4 Aralık 2026)

### 24. Automatic tuning of simple regulators with specifications on phase and amplitude margins

- **Künye (IEEE):** [24] K. J. Åström and T. Hägglund, "Automatic tuning of simple regulators with specifications on phase and amplitude margins," *Automatica*, vol. 20, no. 5, pp. 645–651, Sep. 1984.
- **DOI:** https://doi.org/10.1016/0005-1098(84)90014-1
- **Tür:** dergi · **Grup:** PID ayarlama yöntemleri/derlemeler · **Açık erişim:** bilinmiyor
- **Özet (TR):** özet okunmadı — makaleyi indirip okumak gerekiyor
- **Doğrulama:** Crossref API (4 Aralık 2026)

### 25. A Particle Swarm Optimization Approach for Optimum Design of PID Controller in AVR System

- **Künye (IEEE):** [25] Z.-L. Gaing, "A Particle Swarm Optimization Approach for Optimum Design of PID Controller in AVR System," *IEEE Transactions on Energy Conversion*, vol. 19, no. 2, pp. 384–391, Jun. 2004.
- **DOI:** https://doi.org/10.1109/tec.2003.821821
- **Tür:** dergi · **Grup:** PID ayarlama yöntemleri/derlemeler · **Açık erişim:** bilinmiyor
- **Özet (TR):** özet okunmadı — makaleyi indirip okumak gerekiyor
- **Doğrulama:** Crossref API (4 Aralık 2026)

### 26. DC Motor Parameter Identification Using Speed Step Responses

- **Künye (IEEE):** [26] W. Wu, "DC Motor Parameter Identification Using Speed Step Responses," *Modelling and Simulation in Engineering*, vol. 2012, pp. 1–5, 2012.
- **DOI:** https://doi.org/10.1155/2012/189757
- **Tür:** dergi · **Grup:** Diğer (parametre tanılama/anti-windup/sürtünme) · **Açık erişim:** evet (BY 3.0)
- **Özet (TR):** Gerilim basamak girişine hız yanıtından elektriksel ve mekanik zaman sabitleri ile sürtünme kestirilmiş; hız yanıtının kuvvet serisi açılımı katsayıları motor parametrelerine bağlanıp eğri uydurmayla hesaplanmış. Deneylerde yöntemin klasik yöntemlerden daha doğru kestirim verdiği raporlanmış.
- **Doğrulama:** Crossref API (4 Aralık 2026)

### 27. Parameters Identification of a Permanent Magnet DC Motor: A Review

- **Künye (IEEE):** [27] M. F. Fazdi and P.-W. Hsueh, "Parameters Identification of a Permanent Magnet DC Motor: A Review," *Electronics*, vol. 12, no. 12, Art. no. 2559, Jun. 2023.
- **DOI:** https://doi.org/10.3390/electronics12122559
- **Tür:** dergi · **Grup:** Diğer (parametre tanılama/anti-windup/sürtünme) · **Açık erişim:** evet (BY 4.0)
- **Özet (TR):** Sabit mıknatıslı DC motor parametrelerinin kestiriminde sık kullanılan yöntem ve algoritmaları derleyen bir literatür taraması; üretimde motor karakteristiğinin hızlı/tam denetimi gerekçesiyle hazırlanmış.
- **Doğrulama:** Crossref API (4 Aralık 2026)

### 28. DC motor parameter identification using equation error method

- **Künye (IEEE):** [28] A. Petrovas, A. Pitrėnas, and Z. Savickienė, "DC motor parameter identification using equation error method," *Electrical Engineering*, vol. 100, no. 2, pp. 415–423, Jun. 2018.
- **DOI:** https://doi.org/10.1007/s00202-017-0514-6
- **Tür:** dergi · **Grup:** Diğer (parametre tanılama/anti-windup/sürtünme) · **Açık erişim:** bilinmiyor
- **Özet (TR):** özet okunmadı — makaleyi indirip okumak gerekiyor
- **Doğrulama:** Crossref API (4 Aralık 2026) — Not: çevrimiçi 9 Mar 2017, basılı Haz 2018 (Crossref).

### 29. A new anti‐windup strategy for PID controllers with derivative filters

- **Künye (IEEE):** [29] S.-K. Yang, "A new anti‐windup strategy for PID controllers with derivative filters," *Asian Journal of Control*, vol. 14, no. 2, pp. 564–571, Mar. 2012.
- **DOI:** https://doi.org/10.1002/asjc.293
- **Tür:** dergi · **Grup:** Diğer (parametre tanılama/anti-windup/sürtünme) · **Açık erişim:** bilinmiyor
- **Özet (TR):** Eyleyici doygunluğunun yol açtığı integral sarmasını (windup) PID'ye etkiyen dış bozucu gibi modelleyen, H-sonsuz ölçütlü gözlemci tabanlı yardımcı denetleyiciyle yeni bir anti-windup stratejisi önerilmiş. Klasik anti-windup şemalarına göre sarmaya karşı daha dayanıklı ve gürültü bastırması daha iyi; özgün PID parametrelerinin açık fonksiyonu olduğundan çevrimiçi ayarlanabiliyor.
- **Doğrulama:** Crossref API (4 Aralık 2026) — Not: çevrimiçi 16 Kas 2010, basılı Mar 2012 (Crossref).

### 30. A unified framework for the study of anti-windup designs

- **Künye (IEEE):** [30] M. V. Kothare, P. J. Campo, M. Morari, and C. N. Nett, "A unified framework for the study of anti-windup designs," *Automatica*, vol. 30, no. 12, pp. 1869–1883, Dec. 1994.
- **DOI:** https://doi.org/10.1016/0005-1098(94)90048-5
- **Tür:** dergi · **Grup:** Diğer (parametre tanılama/anti-windup/sürtünme) · **Açık erişim:** bilinmiyor
- **Özet (TR):** özet okunmadı — makaleyi indirip okumak gerekiyor
- **Doğrulama:** Crossref API (4 Aralık 2026)

### 31. A survey of models, analysis tools and compensation methods for the control of machines with friction

- **Künye (IEEE):** [31] B. Armstrong-Hélouvry, P. Dupont, and C. Canudas de Wit, "A survey of models, analysis tools and compensation methods for the control of machines with friction," *Automatica*, vol. 30, no. 7, pp. 1083–1138, Jul. 1994.
- **DOI:** https://doi.org/10.1016/0005-1098(94)90209-7
- **Tür:** dergi · **Grup:** Diğer (parametre tanılama/anti-windup/sürtünme) · **Açık erişim:** muhtemelen (Crossref lisans listesinde CC BY-NC-ND 4.0 var; yayıncı sayfasında doğrulanmadı)
- **Özet (TR):** özet okunmadı — makaleyi indirip okumak gerekiyor
- **Doğrulama:** Crossref API (4 Aralık 2026)

### 32. A new model for control of systems with friction

- **Künye (IEEE):** [32] C. Canudas de Wit, H. Olsson, K. J. Astrom, and P. Lischinsky, "A new model for control of systems with friction," *IEEE Transactions on Automatic Control*, vol. 40, no. 3, pp. 419–425, Mar. 1995.
- **DOI:** https://doi.org/10.1109/9.376053
- **Tür:** dergi · **Grup:** Diğer (parametre tanılama/anti-windup/sürtünme) · **Açık erişim:** bilinmiyor
- **Özet (TR):** özet okunmadı — makaleyi indirip okumak gerekiyor
- **Doğrulama:** Crossref API (4 Aralık 2026)

### 33. Robotics

- **Künye (IEEE):** [33] B. Siciliano, L. Sciavicco, L. Villani, and G. Oriolo, *Robotics: Modelling, Planning and Control* (ser. Advanced Textbooks in Control and Signal Processing). Springer London, 2009.
- **DOI:** https://doi.org/10.1007/978-1-84628-642-1
- **Tür:** kitap · **Grup:** Kitap (robotik) · **Açık erişim:** bilinmiyor
- **Özet (TR):** Kitap — özet alanı yok; ilgili bölümler (manipülatör dinamiği, hareket kontrolü) okunmalı.
- **Doğrulama:** Crossref API (4 Aralık 2026) — Not: Crossref başlığı yalnız 'Robotics'; alt başlık (Modelling, Planning and Control) Crossref'te yok, kitabın kapağından doğrulanmalı.

### 34. Practical PID Control

- **Künye (IEEE):** [34] A. Visioli, *Practical PID Control* (ser. Advances in Industrial Control). Springer London, 2006.
- **DOI:** https://doi.org/10.1007/1-84628-586-0
- **Tür:** kitap · **Grup:** Kitap (PID) · **Açık erişim:** bilinmiyor
- **Özet (TR):** Kitap — özet alanı yok; ilgili bölümler (ayarlama, anti-windup) okunmalı.
- **Doğrulama:** Crossref API (4 Aralık 2026)

## Elenenler

| Aday | DOI | Neden |
|---|---|---|
| H.-P. Peng, D. Vrančić, R. Hanus (beklenen), "Anti-windup, bumpless, and conditioned transfer techniques for PID controllers," IEEE Control Systems Mag., 16(4), 1996 | 10.1109/37.526915 | Başlık/dergi/cilt Crossref'te doğrulandı ama **yazar alanı boş**; IEEE Xplore sayfası otomatik okunamadı. Yazarlar doğrulanamadığı için listeye alınmadı (elle IEEE Xplore'dan bakılırsa eklenebilir). |
| Y. Li, K. H. Ang, G. Chong (beklenen), "PID control system analysis and design," IEEE Control Systems Mag., 26(1), 2006 | 10.1109/MCS.2006.1580152 | Aynı neden: Crossref'te yazar alanı boş, yayıncı sayfası okunamadı. |
| "Hardware retrofit and computed torque control of a Puma 560 robot updating an industrial manipulator," IEEE Control Systems Mag., 24(5), 2004 | 10.1109/MCS.2004.1337867 | Crossref'te yazar alanı boş, yayıncı sayfası okunamadı. |
| Tomei, adaptif PD robot kontrolü (IEEE Trans. Robot. Autom., 1991) için denenen DOI | 10.1109/70.86083 | DOI başka bir makaleye çıktı (Borenstein & Koren, mobil robot haritalama); künye tutmadı, aday atıldı. |
| Ziegler & Nichols 1993 yeniden basımı | 10.1115/1.2899060 | Doğrulandı ama ayrı kayıt olarak değil, 1942 özgün makalenin notunda verildi (aynı metin). |
| W. Lin, Z. Chongquan, "Design of optimal fractional-order PID controllers using PSO for DC motor system," IEEE IAEAC 2015 | 10.1109/IAEAC.2015.7428542 | Crossref'te doğrulandı; DC motor grubu zaten dolu ve özet alanı yok, listeye alınmadı (yedek aday). |

---

# İkinci tur adayları (5 Aralık 2026): temas algılama, bozucu gözlemcisi, empedans kontrolü, güvenli temas

**Kayıt sayısı:** 23 (no. 35–57) · **Durum: hiçbiri okunmadı.**

**Doğrulama:** Her DOI Crossref REST API'den (`/works/<DOI>`) **iki ayrı çalıştırmayla** çekildi; başlık, yazarlar, yıl, yayın yeri, cilt/sayı/sayfa iki çalıştırmada birebir aynı çıktı. Künyeler bellekten değil dönen kayıttan üretildi. Bir DOI elendi: `10.1109/ROBOT.1988.12266` Lawrence 1988 sanılarak denendi, Crossref'te başka bir bildiri (B. Armstrong, sürtünme) çıktı; doğru DOI Crossref aramasıyla bulundu (`10.1109/ROBOT.1988.12222`) ve iki kez doğrulandı.

> **Özet yok, bilerek.** Hocanın şartı: atıf yapılan her çalışma indirilip okunacak. Bu yüzden bu turda özet yazılmadı; "Neden aday" satırı **yalnız başlığa ve yayın yerine** bakılarak yazıldı, makalenin ne bulduğunu söylemez. Okuyan kişi "Durum"u "okundu (ad, tarih)" yapıp özeti kendisi yazmalı.

| No | Yazar(lar), yıl | Başlık | Yayın yeri | Tür | Grup | Açık erişim | Durum |
|---|---|---|---|---|---|---|---|
| 35 | De Luca vd., 2006 | Collision Detection and Safe Reaction with the DLR-III Lightweight Manipulator Arm | 2006 IEEE/RSJ International Conference on Intelligent Robots and Systems | konferans | Çarpışma algılama (gözlemci, sensörsüz) | bilinmiyor | okunmadı |
| 36 | Haddadin vd., 2017 | Robot Collisions: A Survey on Detection, Isolation, and Identification | IEEE Transactions on Robotics | dergi | Çarpışma algılama (gözlemci, sensörsüz) | bilinmiyor | okunmadı |
| 37 | Hogan, 1985 | Impedance Control: An Approach to Manipulation: Part I—Theory | Journal of Dynamic Systems, Measurement, and Control | dergi | Empedans ve etkileşim kontrolü | bilinmiyor | okunmadı |
| 38 | Hogan, 1985 | Impedance Control: An Approach to Manipulation: Part II—Implementation | Journal of Dynamic Systems, Measurement, and Control | dergi | Empedans ve etkileşim kontrolü | bilinmiyor | okunmadı |
| 39 | Hogan, 1985 | Impedance Control: An Approach to Manipulation: Part III—Applications | Journal of Dynamic Systems, Measurement, and Control | dergi | Empedans ve etkileşim kontrolü | bilinmiyor | okunmadı |
| 40 | Ohnishi vd., 1996 | Motion control for advanced mechatronics | IEEE/ASME Transactions on Mechatronics | dergi | Bozucu gözlemcisi (DOB) | bilinmiyor | okunmadı |
| 41 | Sariyildiz ve Ohnishi, 2015 | Stability and Robustness of Disturbance-Observer-Based Motion Control Systems | IEEE Transactions on Industrial Electronics | dergi | Bozucu gözlemcisi (DOB) | bilinmiyor | okunmadı |
| 42 | Chen vd., 2016 | Disturbance-Observer-Based Control and Related Methods—An Overview | IEEE Transactions on Industrial Electronics | dergi | Bozucu gözlemcisi (DOB) | evet | okunmadı |
| 43 | Sariyildiz vd., 2020 | Disturbance Observer-Based Robust Control and Its Applications: 35th Anniversary Overview | IEEE Transactions on Industrial Electronics | dergi | Bozucu gözlemcisi (DOB) | bilinmiyor | okunmadı |
| 44 | Colgate ve Hogan, 1988 | Robust control of dynamically interacting systems | International Journal of Control | dergi | Kararlılık: sert ortam, örnekleme, pasiflik | bilinmiyor | okunmadı |
| 45 | Lawrence, 1988 | Impedance control stability properties in common implementations | Proceedings. 1988 IEEE International Conference on Robotics and Automation | konferans | Kararlılık: sert ortam, örnekleme, pasiflik | bilinmiyor | okunmadı |
| 46 | Colgate ve Schenkel, 1997 | Passivity of a class of sampled-data systems: Application to haptic interfaces | Journal of Robotic Systems | dergi | Kararlılık: sert ortam, örnekleme, pasiflik | bilinmiyor | okunmadı |
| 47 | Haddadin vd., 2009 | Requirements for Safe Robots: Measurements, Analysis and New Insights | The International Journal of Robotics Research | dergi | Güvenli insan–robot teması | bilinmiyor | okunmadı |
| 48 | De Santis vd., 2008 | An atlas of physical human–robot interaction | Mechanism and Machine Theory | dergi | Güvenli insan–robot teması | bilinmiyor | okunmadı |
| 49 | Chiaverini vd., 1999 | A survey of robot interaction control schemes with experimental comparison | IEEE/ASME Transactions on Mechatronics | dergi | Empedans ve etkileşim kontrolü | bilinmiyor | okunmadı |
| 50 | Zinn vd., 2004 | Playing it safe | IEEE Robotics & Automation Magazine | dergi | Güvenli insan–robot teması | bilinmiyor | okunmadı |
| 51 | Bicchi ve Tonietti, 2004 | Fast and "Soft-Arm" Tactics | IEEE Robotics & Automation Magazine | dergi | Güvenli insan–robot teması | bilinmiyor | okunmadı |
| 52 | Albu-Schäffer vd., 2007 | A Unified Passivity-based Control Framework for Position, Torque and Impedance Control of Flexible Joint Robots | The International Journal of Robotics Research | dergi | Empedans ve etkileşim kontrolü | bilinmiyor | okunmadı |
| 53 | Raibert ve Craig, 1981 | Hybrid Position/Force Control of Manipulators | Journal of Dynamic Systems, Measurement, and Control | dergi | Empedans ve etkileşim kontrolü | bilinmiyor | okunmadı |
| 54 | Li vd., 2021 | A nonlinear momentum observer for sensorless robot collision detection under model uncertainties | Mechatronics | dergi | Çarpışma algılama (gözlemci, sensörsüz) | bilinmiyor | okunmadı |
| 55 | Zhang vd., 2020 | Disturbance Recognition and Collision Detection of Manipulator Based on Momentum Observer | Sensors | dergi | Çarpışma algılama (gözlemci, sensörsüz) | evet | okunmadı |
| 56 | Han vd., 2019 | Collision Detection and Coordinated Compliance Control for a Dual-Arm Robot Without Force/Torque Sensing Based on Momentum Observer | IEEE/ASME Transactions on Mechatronics | dergi | Çarpışma algılama (gözlemci, sensörsüz) | bilinmiyor | okunmadı |
| 57 | Eom vd., 1998 | Disturbance observer based force control of robot manipulator without force sensor | Proceedings. 1998 IEEE International Conference on Robotics and Automation (Cat. No.98CH36146) | konferans | Bozucu gözlemcisi (DOB) | bilinmiyor | okunmadı |

## Ayrıntılı liste (ikinci tur)

### 35. Collision Detection and Safe Reaction with the DLR-III Lightweight Manipulator Arm

- **Künye (IEEE):** [35] A. De Luca, A. Albu-Schaffer, S. Haddadin, and G. Hirzinger, "Collision Detection and Safe Reaction with the DLR-III Lightweight Manipulator Arm," in *2006 IEEE/RSJ International Conference on Intelligent Robots and Systems*, pp. 1623–1630, 2006.
- **DOI:** https://doi.org/10.1109/iros.2006.282053
- **Tür:** konferans · **Grup:** Çarpışma algılama (gözlemci, sensörsüz) · **Açık erişim:** bilinmiyor
- **Neden aday (başlığa göre, okunmadı):** Momentum tabanlı algılama ve çarpışmaya tepki: bizim gözlemci + mod değiştirme fikrimizin doğrudan karşılığı olabilir.
- **Durum:** okunmadı
- **Doğrulama:** crossref (5 Ara 2026, iki ayrı çalıştırma)

### 36. Robot Collisions: A Survey on Detection, Isolation, and Identification

- **Künye (IEEE):** [36] S. Haddadin, A. De Luca, and A. Albu-Schaffer, "Robot Collisions: A Survey on Detection, Isolation, and Identification," *IEEE Transactions on Robotics*, vol. 33, no. 6, pp. 1292–1312, 2017.
- **DOI:** https://doi.org/10.1109/tro.2017.2723903
- **Tür:** dergi · **Grup:** Çarpışma algılama (gözlemci, sensörsüz) · **Açık erişim:** bilinmiyor
- **Neden aday (başlığa göre, okunmadı):** Çarpışma algılama/yalıtma/tanılama derlemesi; giriş ve yöntem seçiminin gerekçesi için.
- **Durum:** okunmadı
- **Doğrulama:** crossref (5 Ara 2026, iki ayrı çalıştırma)

### 37. Impedance Control: An Approach to Manipulation: Part I—Theory

- **Künye (IEEE):** [37] N. Hogan, "Impedance Control: An Approach to Manipulation: Part I—Theory," *Journal of Dynamic Systems, Measurement, and Control*, vol. 107, no. 1, pp. 1–7, 1985.
- **DOI:** https://doi.org/10.1115/1.3140702
- **Tür:** dergi · **Grup:** Empedans ve etkileşim kontrolü · **Açık erişim:** bilinmiyor
- **Neden aday (başlığa göre, okunmadı):** Empedans kontrolünün kuramı (I. bölüm).
- **Durum:** okunmadı
- **Doğrulama:** crossref (5 Ara 2026, iki ayrı çalıştırma)

### 38. Impedance Control: An Approach to Manipulation: Part II—Implementation

- **Künye (IEEE):** [38] N. Hogan, "Impedance Control: An Approach to Manipulation: Part II—Implementation," *Journal of Dynamic Systems, Measurement, and Control*, vol. 107, no. 1, pp. 8–16, 1985.
- **DOI:** https://doi.org/10.1115/1.3140713
- **Tür:** dergi · **Grup:** Empedans ve etkileşim kontrolü · **Açık erişim:** bilinmiyor
- **Neden aday (başlığa göre, okunmadı):** Empedans kontrolünün gerçeklenmesi (II. bölüm).
- **Durum:** okunmadı
- **Doğrulama:** crossref (5 Ara 2026, iki ayrı çalıştırma)

### 39. Impedance Control: An Approach to Manipulation: Part III—Applications

- **Künye (IEEE):** [39] N. Hogan, "Impedance Control: An Approach to Manipulation: Part III—Applications," *Journal of Dynamic Systems, Measurement, and Control*, vol. 107, no. 1, pp. 17–24, 1985.
- **DOI:** https://doi.org/10.1115/1.3140701
- **Tür:** dergi · **Grup:** Empedans ve etkileşim kontrolü · **Açık erişim:** bilinmiyor
- **Neden aday (başlığa göre, okunmadı):** Empedans kontrolünün uygulamaları (III. bölüm).
- **Durum:** okunmadı
- **Doğrulama:** crossref (5 Ara 2026, iki ayrı çalıştırma)

### 40. Motion control for advanced mechatronics

- **Künye (IEEE):** [40] K. Ohnishi, M. Shibata, and T. Murakami, "Motion control for advanced mechatronics," *IEEE/ASME Transactions on Mechatronics*, vol. 1, no. 1, pp. 56–67, 1996.
- **DOI:** https://doi.org/10.1109/3516.491410
- **Tür:** dergi · **Grup:** Bozucu gözlemcisi (DOB) · **Açık erişim:** bilinmiyor
- **Neden aday (başlığa göre, okunmadı):** Mekatronikte hareket kontrolü; bozucu gözlemcisiyle ilgisi okunarak doğrulanmalı.
- **Durum:** okunmadı
- **Doğrulama:** crossref (5 Ara 2026, iki ayrı çalıştırma)

### 41. Stability and Robustness of Disturbance-Observer-Based Motion Control Systems

- **Künye (IEEE):** [41] E. Sariyildiz and K. Ohnishi, "Stability and Robustness of Disturbance-Observer-Based Motion Control Systems," *IEEE Transactions on Industrial Electronics*, vol. 62, no. 1, pp. 414–422, 2015.
- **DOI:** https://doi.org/10.1109/tie.2014.2327009
- **Tür:** dergi · **Grup:** Bozucu gözlemcisi (DOB) · **Açık erişim:** bilinmiyor
- **Neden aday (başlığa göre, okunmadı):** DOB'lu sistemlerde kararlılık ve gürbüzlük; gözlemci bant genişliği seçimi için.
- **Durum:** okunmadı
- **Doğrulama:** crossref (5 Ara 2026, iki ayrı çalıştırma)

### 42. Disturbance-Observer-Based Control and Related Methods—An Overview

- **Künye (IEEE):** [42] W. Chen, J. Yang, L. Guo, and S. Li, "Disturbance-Observer-Based Control and Related Methods—An Overview," *IEEE Transactions on Industrial Electronics*, vol. 63, no. 2, pp. 1083–1095, 2016.
- **DOI:** https://doi.org/10.1109/tie.2015.2478397
- **Tür:** dergi · **Grup:** Bozucu gözlemcisi (DOB) · **Açık erişim:** evet
- **Neden aday (başlığa göre, okunmadı):** DOB tabanlı kontrol yöntemleri derlemesi. Crossref lisansı CC BY 3.0.
- **Durum:** okunmadı
- **Doğrulama:** crossref (5 Ara 2026, iki ayrı çalıştırma)

### 43. Disturbance Observer-Based Robust Control and Its Applications: 35th Anniversary Overview

- **Künye (IEEE):** [43] E. Sariyildiz, R. Oboe, and K. Ohnishi, "Disturbance Observer-Based Robust Control and Its Applications: 35th Anniversary Overview," *IEEE Transactions on Industrial Electronics*, vol. 67, no. 3, pp. 2042–2053, 2020.
- **DOI:** https://doi.org/10.1109/tie.2019.2903752
- **Tür:** dergi · **Grup:** Bozucu gözlemcisi (DOB) · **Açık erişim:** bilinmiyor
- **Neden aday (başlığa göre, okunmadı):** DOB tabanlı gürbüz kontrol ve uygulamaları derlemesi.
- **Durum:** okunmadı
- **Doğrulama:** crossref (5 Ara 2026, iki ayrı çalıştırma)

### 44. Robust control of dynamically interacting systems

- **Künye (IEEE):** [44] J. E. Colgate and N. Hogan, "Robust control of dynamically interacting systems," *International Journal of Control*, vol. 48, no. 1, pp. 65–88, 1988.
- **DOI:** https://doi.org/10.1080/00207178808906161
- **Tür:** dergi · **Grup:** Kararlılık: sert ortam, örnekleme, pasiflik · **Açık erişim:** bilinmiyor
- **Neden aday (başlığa göre, okunmadı):** Ortamla etkileşen sistemlerin kararlılığı; bizim k_e'ye göre kararlılık analizimizle ilgili.
- **Durum:** okunmadı
- **Doğrulama:** crossref (5 Ara 2026, iki ayrı çalıştırma)
- **Not:** Çevrimiçi 2007, basılı 1988; basılı yıl kullanıldı.

### 45. Impedance control stability properties in common implementations

- **Künye (IEEE):** [45] D. A. Lawrence, "Impedance control stability properties in common implementations," in *Proceedings. 1988 IEEE International Conference on Robotics and Automation*, pp. 1185–1190, 1988.
- **DOI:** https://doi.org/10.1109/robot.1988.12222
- **Tür:** konferans · **Grup:** Kararlılık: sert ortam, örnekleme, pasiflik · **Açık erişim:** bilinmiyor
- **Neden aday (başlığa göre, okunmadı):** Empedans kontrolünün yaygın gerçeklemelerinde kararlılık; bizim gecikme kaynaklı sınırlarımızla karşılaştırmak için.
- **Durum:** okunmadı
- **Doğrulama:** crossref (5 Ara 2026, iki ayrı çalıştırma)
- **Not:** Crossref'te yıl alanı yok; yıl bildiri kitabının adından alındı.

### 46. Passivity of a class of sampled-data systems: Application to haptic interfaces

- **Künye (IEEE):** [46] J. E. Colgate and G. G. Schenkel, "Passivity of a class of sampled-data systems: Application to haptic interfaces," *Journal of Robotic Systems*, vol. 14, no. 1, pp. 37–47, 1997.
- **DOI:** https://doi.org/10.1002/(sici)1097-4563(199701)14:1<37::aid-rob4>3.0.co;2-v
- **Tür:** dergi · **Grup:** Kararlılık: sert ortam, örnekleme, pasiflik · **Açık erişim:** bilinmiyor
- **Neden aday (başlığa göre, okunmadı):** Örneklemeli sistemlerde pasiflik; sanal yay/sönüm sınırının örnekleme periyoduna bağlılığı.
- **Durum:** okunmadı
- **Doğrulama:** crossref (5 Ara 2026, iki ayrı çalıştırma)

### 47. Requirements for Safe Robots: Measurements, Analysis and New Insights

- **Künye (IEEE):** [47] S. Haddadin, A. Albu-Schäffer, and G. Hirzinger, "Requirements for Safe Robots: Measurements, Analysis and New Insights," *The International Journal of Robotics Research*, vol. 28, no. 11-12, pp. 1507–1527, 2009.
- **DOI:** https://doi.org/10.1177/0278364909343970
- **Tür:** dergi · **Grup:** Güvenli insan–robot teması · **Açık erişim:** bilinmiyor
- **Neden aday (başlığa göre, okunmadı):** Güvenli robot gereksinimleri: çarpışma ölçümleri ve analiz.
- **Durum:** okunmadı
- **Doğrulama:** crossref (5 Ara 2026, iki ayrı çalıştırma)

### 48. An atlas of physical human–robot interaction

- **Künye (IEEE):** [48] A. De Santis, B. Siciliano, A. De Luca, and A. Bicchi, "An atlas of physical human–robot interaction," *Mechanism and Machine Theory*, vol. 43, no. 3, pp. 253–270, 2008.
- **DOI:** https://doi.org/10.1016/j.mechmachtheory.2007.03.003
- **Tür:** dergi · **Grup:** Güvenli insan–robot teması · **Açık erişim:** bilinmiyor
- **Neden aday (başlığa göre, okunmadı):** Fiziksel insan–robot etkileşimi derlemesi.
- **Durum:** okunmadı
- **Doğrulama:** crossref (5 Ara 2026, iki ayrı çalıştırma)

### 49. A survey of robot interaction control schemes with experimental comparison

- **Künye (IEEE):** [49] S. Chiaverini, B. Siciliano, and L. Villani, "A survey of robot interaction control schemes with experimental comparison," *IEEE/ASME Transactions on Mechatronics*, vol. 4, no. 3, pp. 273–285, 1999.
- **DOI:** https://doi.org/10.1109/3516.789685
- **Tür:** dergi · **Grup:** Empedans ve etkileşim kontrolü · **Açık erişim:** bilinmiyor
- **Neden aday (başlığa göre, okunmadı):** Etkileşim kontrolü şemalarının deneysel karşılaştırması.
- **Durum:** okunmadı
- **Doğrulama:** crossref (5 Ara 2026, iki ayrı çalıştırma)

### 50. Playing it safe

- **Künye (IEEE):** [50] M. Zinn, O. Khatib, B. Roth, and J. K. Salisbury, "Playing it safe," *IEEE Robotics & Automation Magazine*, vol. 11, no. 2, pp. 12–21, 2004.
- **DOI:** https://doi.org/10.1109/mra.2004.1310938
- **Tür:** dergi · **Grup:** Güvenli insan–robot teması · **Açık erişim:** bilinmiyor
- **Neden aday (başlığa göre, okunmadı):** İnsanla çalışan robotlarda güvenlik tasarımı.
- **Durum:** okunmadı
- **Doğrulama:** crossref (5 Ara 2026, iki ayrı çalıştırma)

### 51. Fast and "Soft-Arm" Tactics

- **Künye (IEEE):** [51] A. Bicchi and G. Tonietti, "Fast and "Soft-Arm" Tactics," *IEEE Robotics & Automation Magazine*, vol. 11, no. 2, pp. 22–33, 2004.
- **DOI:** https://doi.org/10.1109/mra.2004.1310939
- **Tür:** dergi · **Grup:** Güvenli insan–robot teması · **Açık erişim:** bilinmiyor
- **Neden aday (başlığa göre, okunmadı):** Güvenli ve hızlı kol için değişken uysallık yaklaşımı.
- **Durum:** okunmadı
- **Doğrulama:** crossref (5 Ara 2026, iki ayrı çalıştırma)

### 52. A Unified Passivity-based Control Framework for Position, Torque and Impedance Control of Flexible Joint Robots

- **Künye (IEEE):** [52] A. Albu-Schäffer, C. Ott, and G. Hirzinger, "A Unified Passivity-based Control Framework for Position, Torque and Impedance Control of Flexible Joint Robots," *The International Journal of Robotics Research*, vol. 26, no. 1, pp. 23–39, 2007.
- **DOI:** https://doi.org/10.1177/0278364907073776
- **Tür:** dergi · **Grup:** Empedans ve etkileşim kontrolü · **Açık erişim:** bilinmiyor
- **Neden aday (başlığa göre, okunmadı):** Konum, moment ve empedans kontrolü için tek çerçeve (esnek eklemli robotlar).
- **Durum:** okunmadı
- **Doğrulama:** crossref (5 Ara 2026, iki ayrı çalıştırma)

### 53. Hybrid Position/Force Control of Manipulators

- **Künye (IEEE):** [53] M. H. Raibert and J. J. Craig, "Hybrid Position/Force Control of Manipulators," *Journal of Dynamic Systems, Measurement, and Control*, vol. 103, no. 2, pp. 126–133, 1981.
- **DOI:** https://doi.org/10.1115/1.3139652
- **Tür:** dergi · **Grup:** Empedans ve etkileşim kontrolü · **Açık erişim:** bilinmiyor
- **Neden aday (başlığa göre, okunmadı):** Karma konum/kuvvet kontrolü; empedansa seçenek olan yaklaşım.
- **Durum:** okunmadı
- **Doğrulama:** crossref (5 Ara 2026, iki ayrı çalıştırma)

### 54. A nonlinear momentum observer for sensorless robot collision detection under model uncertainties

- **Künye (IEEE):** [54] Y. Li, Y. Li, M. Zhu, Z. Xu, and D. Mu, "A nonlinear momentum observer for sensorless robot collision detection under model uncertainties," *Mechatronics*, vol. 78, Art. no. 102603, 2021.
- **DOI:** https://doi.org/10.1016/j.mechatronics.2021.102603
- **Tür:** dergi · **Grup:** Çarpışma algılama (gözlemci, sensörsüz) · **Açık erişim:** bilinmiyor
- **Neden aday (başlığa göre, okunmadı):** Model belirsizliği altında momentum gözlemcisi; bizim Ĵ hatası denemesiyle karşılaştırmak için.
- **Durum:** okunmadı
- **Doğrulama:** crossref (5 Ara 2026, iki ayrı çalıştırma)

### 55. Disturbance Recognition and Collision Detection of Manipulator Based on Momentum Observer

- **Künye (IEEE):** [55] X. Zhang, J. Zhao, M. Zhang, and X. Liu, "Disturbance Recognition and Collision Detection of Manipulator Based on Momentum Observer," *Sensors*, vol. 20, no. 15, Art. no. 4187, 2020.
- **DOI:** https://doi.org/10.3390/s20154187
- **Tür:** dergi · **Grup:** Çarpışma algılama (gözlemci, sensörsüz) · **Açık erişim:** evet
- **Neden aday (başlığa göre, okunmadı):** Momentum gözlemcisiyle bozucu/çarpışma ayrımı; yanlış alarm konusuyla ilgili olabilir. Açık erişim.
- **Durum:** okunmadı
- **Doğrulama:** crossref (5 Ara 2026, iki ayrı çalıştırma)

### 56. Collision Detection and Coordinated Compliance Control for a Dual-Arm Robot Without Force/Torque Sensing Based on Momentum Observer

- **Künye (IEEE):** [56] L. Han, W. Xu, B. Li, and P. Kang, "Collision Detection and Coordinated Compliance Control for a Dual-Arm Robot Without Force/Torque Sensing Based on Momentum Observer," *IEEE/ASME Transactions on Mechatronics*, vol. 24, no. 5, pp. 2261–2272, 2019.
- **DOI:** https://doi.org/10.1109/tmech.2019.2934141
- **Tür:** dergi · **Grup:** Çarpışma algılama (gözlemci, sensörsüz) · **Açık erişim:** bilinmiyor
- **Neden aday (başlığa göre, okunmadı):** Kuvvet sensörsüz çarpışma algılama ve uysal (compliant) kontrol birlikte.
- **Durum:** okunmadı
- **Doğrulama:** crossref (5 Ara 2026, iki ayrı çalıştırma)

### 57. Disturbance observer based force control of robot manipulator without force sensor

- **Künye (IEEE):** [57] K. S. Eom, I. H. Suh, W. K. Chung, and S.-R. Oh, "Disturbance observer based force control of robot manipulator without force sensor," in *Proceedings. 1998 IEEE International Conference on Robotics and Automation (Cat. No.98CH36146)*, vol. 4, pp. 3012–3017, 1998.
- **DOI:** https://doi.org/10.1109/robot.1998.680888
- **Tür:** konferans · **Grup:** Bozucu gözlemcisi (DOB) · **Açık erişim:** bilinmiyor
- **Neden aday (başlığa göre, okunmadı):** Kuvvet sensörü olmadan bozucu gözlemcisiyle kuvvet kontrolü.
- **Durum:** okunmadı
- **Doğrulama:** crossref (5 Ara 2026, iki ayrı çalıştırma)
- **Not:** Crossref'te yıl alanı yok; yıl bildiri kitabının adından alındı.
