# A.2.1 Manyetik malzemeler ve B–H kontrolü

8 Aralık 2026. Arşiv incelemesi, yeni çözücü sonucu değildir. Kaynak: [5 Aralık aktarım AEDT](../SG_RMxprt_Standard.aedt), blob 1a26831141e28f43f41c668c78e4c009b3887f7a; [aktarım incelemesi](../../Validation/MAX-001_transfer_review.md). 2026 R1 yerel dosyasının aynı olduğu henüz doğrulanmadı.

B = μ₀(H+M). Doyumda mıknatıslanma M yavaş değişir ve artımsal geçirgenlik dB/dH yaklaşık μ₀ değerine yaklaşır. Maxwell son iki giriş noktasının eğimiyle tablo dışına ekstrapolasyon yapar. [ANSYS 2026 R1 resmi açıklaması](https://ansyshelp.ansys.com/public/views/secured/electronics/v261/en/subsystems/Maxwell/Content/Maxwell/SpecifyingBHCurvesforNonlinearRelativePermeability.htm): son eğim 2μ₀ üstünde uyarı verir, normal eğride eğim μ₀ altına düşmemelidir.

![Arşiv rotor B–H eğrisi](Figures/rotor-bh-archive.svg)

Rotor son iki noktası: (5000 A/m, 1,6317 T) ve (15000 A/m, 2,2588 T).

$$
\\mu_{\\mathrm{diff}}=\\frac{2.2588-1.6317}{15000-5000}=6.271\\times10^{-5}\\ \mathrm{H/m}
$$

μ₀ ≈ 1,256637 × 10⁻⁶ H/m. Oran 49,90.

| Malzeme | Nokta sayısı | Son eğim / μ₀ | Son H (A/m) |
|---|---:|---:|---:|
| ELK516_Stator_Steel_2DSF0.827 | 29 | 0.99563 | 260000 |
| ELK516_Rotor_Steel_2DSF1.046 | 18 | 49.90303 | 15000 |
| ELK516_Rotor_Steel_2DSF1.004 | 29 | 0.99468 | 260000 |

Stator ve kutup son eğimleri μ₀ değerinin yaklaşık %0,4–0,5 altında, yuvarlama veya aktarım ölçeklemesi incelenmeli. Rotor boyunduruğu eğimi ise açıkça yüksek. Bu tek başına anma üstü gücün nedeni olduğunu göstermez. Mevcut malzeme tablosunu veya analitik değerleri değiştirmiyoruz. Önce güncel yerel B–H tablosu ve Message Manager uyarısı, ardından çözümde rotor H aralığı (alan kaydı yoksa yeniden çözüm gerekecek) kontrol edilir. H > 15000 A/m bölgesi varsa ekstrapolasyon etkisi değerlendirilir. Fiziksel malzeme kaynağı olmadan eğriye ölçülmüş gibi yeni noktalar eklenmez. Gerekiyorsa ayrı kopyada açıkça varsayımsal doyum uzantısıyla duyarlılık denenir.

Uygulama: SG_Generator_2026R1 projesinde Definitions > Materials altında rotor malzemesini aç, Relative Permeability > B-H Curve tablosunun son satırlarını ve Message Manager uyarısını kaydet. Menü sürüme göre değişebilir. Değer değiştirme veya yeni analiz başlatma. A.2.1 fiziksel doğrulama bekliyor. Ana rapor/PDF render değiştirilmedi.

## 8 Aralık — GUI kontrolü

Kullanıcının gönderdiği 2026 R1 B–H ekran görüntülerinde 18 veri noktasının değerleri arşiv rotor eğrisiyle uyuşuyor; son iki nokta (5000 A/m, 1,6317 T) ve (15000 A/m, 2,2588 T). Grafikte 4 T üzeri uzantı görülüyor, bu bir alan çözümü değildir. Başlık Manual modelini gösterdiği için aktif Imported tasarımın nesne-malzeme eşleşmesi ayrıca teyit edilecek. Malzeme değiştirilmedi. Sonraki adım: Imported Maxwell2DDesign1 içinde Rotor nesnesini seç, Fields > Fields > H > Mag_H, Setup1 transient çözümü ve mevcut kayıtlı zamanları kontrol et. Alan kaydı yoksa önce Save Fields ayarını incele. 15 kA/m üzeri kullanımın varlığı henüz bilinmiyor.

## 8 Aralık — Imported rotor alanı, ilk transient sonucu

Kullanıcının Create Field Plot ekranında Maxwell2DDesign1, Setup1 : Transient, Mag_H, Rotor ve 200 ms seçimi görüldü. Son ekran görüntüsünde 30° model, 200 ms, 250 rpm, konum 317,5° ve H skalası maksimum 5741,033 A/m okunuyor. Ekran görüntüsünden okunan alan maksimumu, ayrı Fields Calculator integrali veya ham alan exportu değildir. 5000 A/m sınırından %14,82 yüksek, 15000 A/m altında. Bu anda son veri aralığına giriliyor, tablo dışına ekstrapolasyon gözlenmiyor. Son aralık doğrusal kabul edilirse B yaklaşık 1,678 T; bu bir interpolasyon hesabıdır, gerçek Mag_B sonucu değildir. Tek zaman noktası bütün periyodu doğrulamaz. Sonraki adım: mevcut Mag_H plotunu koruyup model solution context üzerinden 185, 190, 195 ms zamanlarını (mevcutsa) incele, maksimumları kaydet. Plot güncellenmiyorsa context/plot zamanını kontrol et. Son periyot boyunca örneklenmiş maksimumlar sürekli maksimum garantisi değildir. Malzeme değiştirilmedi, yeni analiz başlatılmadı; A.2.1 açık.

### Ek zaman örneği: 188 ms

8 Aralık kullanıcı ekran görüntüsü: Rotor Mag_H maksimum 6027,824 A/m, 250 rpm, rotor konumu 299,5°. 200 ms örneğine göre %4,995 yüksek. Her iki örnek de 5000–15000 A/m aralığında, ekstrapolasyon gözlenmedi. Tüm periyot maksimumu bilinmiyor. Sonraki adım 180 ve 194 ms (alan kayıtları mevcutsa); malzeme değişikliği yok.
