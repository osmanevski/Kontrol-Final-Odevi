# Kaynakça adayları — DC motorlu tek eklemli robot kol, PID, kök-yer, Routh-Hurwitz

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
