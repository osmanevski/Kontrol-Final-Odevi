# Kontrol Sistemleri Final Ödevi

**Sistem (öneri):** DC motorla sürülen tek eklemli robot kolun PID ile konum kontrolü.
Motor, dişli üzerinden 20 cm'lik kolu döndürüyor. Amaç: kolu istenen açıya (ör. 45°) hızlı ve taşırmadan götürmek; biri iterse yerine dönmesi.
Motor değerleri gerçek bir motordan ölçülmüş (Michigan Üniv. CTMS, "DC Motor Position").

Ayrıntılı not: [00-BASLA.md](00-BASLA.md)

## Durum

| Hocanın istediği | Durum |
|---|---|
| Matematiksel model | ✅ `kod/model.py` |
| Blok şeması | 🟡 model var, çizilmedi |
| Parametre değişince yanıt eğrileri | ✅ `cikti/` (6 grafik) |
| Parametre değiştirilebilen arayüz | 🟡 `kod/arayuz.py` (Python), elle denenmedi |
| Hocanın bilgisayarında çalışan kod | 🔴 `kod/analiz_matlab.m` yazıldı, çalıştırılmadı |
| Word rapor | 🔴 `rapor/` yalnız başlıklar |
| 20+ makale özeti | 🔴 `kaynakca/` 34 aday, DOI'leri doğrulandı, hiçbiri okunmadı |

## Kontrolcü karşılaştırması (45° komut, 1. saniyede 0.5 N·m itme)

| Denetleyici | Aşım | Yerleşme | İtilince kalıcı sapma |
|---|---|---|---|
| P | %4.6 | 0.165 s | 2.31° |
| PD | %1.5 | 0.094 s | 1.90° |
| PID (klasik) | %30.3 | 0.223 s | 0 |
| **PID, referans yalnız integralden (öneri)** | **%0.3** | **0.187 s** | **0** |

12 V doyma eklenince klasik PID'nin aşımı %57'ye çıkıyor, anti-windup ile %7.7'ye iniyor.

![Karşılaştırma](cikti/03_P_PD_PID_karsilastirma.png)
![Arayüz](cikti/05_arayuz_oneri.png)

## Çalıştırma

```bash
pip install -r requirements.txt
python kod/analiz.py     # grafikler + cikti/sonuclar.json
python kod/arayuz.py     # sürgülü arayüz (pencere açar)
```

## Yapılacaklar

- [ ] Sistem + grup kesinleşsin (hocaya söylendi mi?)
- [ ] Kod MATLAB mı Python mu teslim edilecek? (hocaya sor)
- [ ] Teslim tarihi/şekli, rapor uzunluğu, sunum var mı? (hocaya sor)
- [ ] Rapor metni
- [ ] 20+ makaleyi oku ve özetle (bölüşelim)
- [ ] Blok şeması
