# Kontrol Sistemleri Final Ödevi: Tek Eklemli Temas Reaksiyonlu Robot Kol

**Grup:** Osman Çekilmez (233302006), Afşın Göktürk Babaoğlu (233302008), Adil Atik (233302072)

DC motor, dişli üzerinden 20 cm'lik kolu döndürüyor. Serbest harekette PID (I-PD) ile konum kontrolü. Kol bir engele çarpınca, kuvvet sensörü olmadan, motor akımı ve hızdan çalışan bir gözlemci temas algılıyor ve denetleyici uysal **empedans moduna** geçiyor; engel kalkınca konum moduna dönüyor.
Motor değerleri gerçek bir motordan ölçülmüş (Michigan Üniv. CTMS, "DC Motor Position").

Ayrıntılı not: [00-BASLA.md](00-BASLA.md)

## Durum

| Hocanın istediği | Durum |
|---|---|
| Matematiksel model | ✅ `kod/model.py`, `kod/temas.py` |
| Blok şeması | ✅ `cikti/14_blok_semasi.png` |
| Parametre değişince yanıt eğrileri | ✅ `cikti/` (01–13) |
| Parametre değiştirilebilen arayüz | 🟡 `kod/arayuz.py`, pencere açmadan test edildi, elle denenmedi |
| Hocanın bilgisayarında çalışan kod | 🔴 Python çalışıyor; `kod/analiz_matlab.m` çalıştırılmadı |
| Word rapor | 🟡 `rapor/Kontrol-Final-Raporu.docx` dolu taslak; grup okuyup düzeltecek |
| 20+ makale özeti | 🔴 `kaynakca/` 57 aday, DOI'leri doğrulandı, hiçbiri okunmadı |

## Temas: empedans modu ve yalnız PID (45° komut, duvar 30°)

| | Empedans modu | Yalnız PID |
|---|---|---|
| Algılama gecikmesi | 5.0 ms | — |
| Tepe temas momenti | 8.51 N·m | 8.60 N·m |
| Kalıcı temas momenti | **0.54 N·m** | **4.11 N·m** |

Tepe, çarpma hızından geliyor ve algılamadan önce büyük ölçüde oluşuyor; empedans modu kalıcı itmeyi düşürüyor.

![Temas](cikti/07_temas_ana_senaryo.png)
![Arayüz](cikti/15_arayuz_temas_oneri.png)

## Çalıştırma

```bash
pip install -r requirements.txt
python kod/analiz.py          # birinci tur grafikleri + cikti/sonuclar.json
python kod/analiz_temas.py    # ikinci tur grafikleri + cikti/sonuclar_temas.json
python kod/arayuz.py          # sürgülü arayüz (pencere açar; yalnız numpy + matplotlib)
python kod/rapor_uret.py      # Word raporunu sonuçlardan üretir
```

## Yapılacaklar

- [ ] Kod MATLAB mı Python mu teslim edilecek? (hocaya sor)
- [ ] Teslim tarihi/şekli, rapor uzunluğu, sunum var mı? (hocaya sor)
- [ ] Duvar sertliği ve gürültü varsayımlarını onayla
- [ ] 20+ makaleyi indir, oku, özetle (bölüşelim)
- [ ] Rapor taslağını oku, kendi cümlelerimizle düzelt
- [ ] Arayüzü gerçek pencerede dene
