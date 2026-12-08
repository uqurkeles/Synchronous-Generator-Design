# Maxwell Imported — Kol A

Güncelleme: 7 Aralık 2026. Durum: ilk transient çözümü mevcut; anma noktası doğrulanmadı.

## Amaç

RMxprt'den aktarılan mevcut Maxwell modelini fiziksel olarak kontrol etmek, boşta ve nominal yükte geçerli sonuçları elde etmek ve 10 Aralık 2026 teslimini desteklemek. Geometri sıfırdan çizilmeyecek. [Manual kolu](../Manual/README.md) bağımsız öğrenme çalışmasıdır.

## Mevcut durum

ANSYS Electronics Desktop 2026 R1, İTÜ lisansı, yerel proje adı SG_Generator_2026R1, tasarım Maxwell2DDesign1. 30° sektör (2 kutup, 15 oluk), Validation 7/7 PASS, ilk transient 200 ms ve 0,2 ms adım, 9 rapor. Önceden bildirilen mesh 2194 eleman. Validation geçmesi fiziksel doğrulama anlamına gelmez.

| Büyüklük | Hedef | İlk çözüm |
|---|---:|---:|
| Hat gerilimi | 6300 V | 6300 V |
| Aktif güç | 2120 kW | 2898,19 kW |
| Görünür güç | 2650 kVA | 3341,05 kVA |
| Akım (faz RMS ort.) | 242,85 A | 306,18 A |
| Güç faktörü (mutlak) | 0,80 | 0,86745 |

İlk çözüm anma üstündedir. Rotor B–H ekstrapolasyonu, mesh ve zaman adımı yakınsaması, kayıp kapsamı ve dq tanımları açık. Eski aktarımda SaveFieldsType=None, boş core-loss ataması ve bakır kaybı ifadesi ile ilgili açık noktalar vardı; son modelde giderildiği teyit edilmedi.

## Çalışma planı

- [x] A.1 İlk çözümün sayısal özetini referans olarak koru. (2026 R1 native model ve ham sonuçların arşivi ayrıca açık.)
- [ ] A.2 Malzeme/model ayarlarını kontrol et: B–H, alan kaydı, mesh, zaman adımı ve kayıp atamaları.
- [ ] A.3 Boşta çalışma: alan haritaları, EMK ve OCC.
- [ ] A.4 Nominal yük: 6,3 kV, 2,65 MVA, cosφ=0,8; uyartım ve yük açısı ile çalışma noktasını doğrula.
- [ ] A.5 Manyetik alan, doyum ve elektriksel performans sonuçlarını çıkar.
- [ ] A.6 Boduroğlu ve RMxprt ile aynı koşullarda karşılaştır. Farkları açıkla.

Tam SCC ve diğer ileri analizler ihtiyaç halinde eklenir; ders planında tek tek zorunlu olduğu doğrulanmadı. Parametrik optimizasyon ve nihai rapor ortak aşamalardır.

## Kanıtlar ve mevcut dosyalar

- [7 Aralık gerçek transient sonuç özeti](../../ANSYS/Results/maxwell_baseline_summary.json)
- [5 Aralık aktarım incelemesi](../../Validation/MAX-001_transfer_review.md)
- [Eski birleşik AEDT](../SG_RMxprt_Standard.aedt) (2026 R1 yerel proje ile aynı dosya olduğu varsayılmamalı)
- [Eski native arşiv](../Results/native_results_20261205.zip)
- [RMxprt anma sonuçları](../../ANSYS/Results/standard_rated_load.json)
- [Ortak parametreler](../../Analytical_Design/parameters.json), [ana plan](../../ROADMAP.md)

## İlerleme kaydı

| Tarih | İş | Kanıt / sonuç | Sıradaki adım |
|---|---|---|---|
| 2026-12-07 | İlk transient çözümü ve sayısal işleme | 9 rapor, 2,898 MW, 306,18 A; anma üstü | A.2 model ve malzeme ayarları |

Yeni bu kola ait sonuçlar [Results](Results/README.md) altında tutulur. Önceki dosyalar ve bağlantılar yerinde korunur.

## Eşzamanlı GitHub çalışması

Imported oturumu yalnız bu klasöre rutin yazma yapar; Manual dosyaları salt okunur referanstır. Ortak rapor ve plan yalnız ana aşama/ortak karar değişiminde güncellenir. Her commit öncesi güncel main ve ilgili dosyalar okunur, force push yapılmaz. Çakışmada güncel sürümle birleştir veya kullanıcıya bildir. Ayrıntılı zorunlu protokol: [PROJECT_GUIDELINES.md](../../PROJECT_GUIDELINES.md#7-aralık-2026--eşzamanlı-çalışma-ve-güvenli-commit-protokolü).

## A.2.1 — Arşiv malzeme incelemesi

[Manyetik malzeme B–H kontrolü](A02_01_Manyetik_Malzemeler.md). 8 Aralık: eski AEDT'den üç eğri çıkarıldı, rotor son eğimi 49,90 μ₀. Güncel 2026 R1 tablosu, H alanı ve uyarı doğrulaması açık; A.2 tamamlanmadı.

8 Aralık GUI kontrolü: rotor B–H tablosu arşivle uyuştu. Imported aktif nesne/malzeme ve Mag_H alanı teyidi açık. [A.2.1 kayıt](A02_01_Manyetik_Malzemeler.md).

8 Aralık Mag_H: Imported Rotor, 200 ms, ekran skalası maksimum 5741,033 A/m; son B–H veri aralığında, ekstrapolasyon sınırı altında. Diğer son periyot zamanları ve malzeme doğrulaması açık. [A.2.1 kayıt](A02_01_Manyetik_Malzemeler.md).

Ek Mag_H örneği: 188 ms, 6027,824 A/m. Sonraki adım 180 ve 194 ms, A.2.1 açık.
