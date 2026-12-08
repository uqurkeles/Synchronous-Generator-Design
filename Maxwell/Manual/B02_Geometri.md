# B.2 — Sonlu elemanlar geometrisi

## B.2.1 — Stator gövdesi

Stator demiri sargıları taşır ve manyetik akıya düşük relüktanslı yol sağlar. Önce oluksuz halka oluşturulur. Dış yarıçap Rs_o=1475.5 mm, iç yarıçap Rs_i=1260.5 mm. Her iki daire Global XY düzleminde (0,0,0) merkezlidir.

$$
h_s=R_{so}-R_{si}=215\ \mathrm{mm}
$$

Bu kalınlık 105 mm oluk/diş bölgesi ve 110 mm boyunduruktan oluşur. Oluklar sonraki aşamada açılır.

![Stator halkası ve çıkarma işlemi](Figures/b02-stator-ring.svg)

### Maxwell uygulaması

1. Design Properties penceresini OK ile kapat. Draw > Circle ile kapalı, içi dolu 2D sheet oluştur.
2. İlk nesne adı Stator_Core, merkez (0mm,0mm,0mm), Radius=Rs_o; XY düzlemi, Z normal yönü. Gerekirse Model ağacında CreateCircle özelliklerinden düzelt; Fit All.
3. İkinci nesne Stator_Bore, aynı merkez/düzlem, Radius=Rs_i. Bore, stator iç açıklığıdır. Varsayılan vacuum geçici; malzeme B.3 aşamasında atanacak.
4. Model ağacından önce Stator_Core, Ctrl ile Stator_Bore seç. Modeler > Boolean > Subtract. Blank Parts=Stator_Core; Tool Parts=Stator_Bore; Clone tool objects before subtract kapalı.
5. Tek halka biçiminde Stator_Core kalmalı. Ctrl+S, ekran görüntüsü ile doğrula.

### Geometrik kontrol

$$
A_s=\pi(R_{so}^2-R_{si}^2)\approx 1848010.46\ \mathrm{mm^2}
$$

Bu analitik oluksuz kesit alanıdır, gerçek Maxwell ölçümü değildir. Oluklar açıldığında azalır.

Kaynaklar: [ANSYS Maxwell Circle](https://ansyshelp.ansys.com/public/Views/Secured/Electronics/v252/en/Subsystems/Maxwell/Content/Modeler/DrawingaCircle.htm), [ANSYS Maxwell Subtract](https://ansyshelp.ansys.com/public/Views/Secured/Electronics/v242/en/Subsystems/Maxwell/Content/SubtractingObjects.htm). Menü yolları önceki sürüm yardımından kontrol edildi; kullanıcının 2026 R1 ekranına göre uyarlanacak.

Durum: eğitim hazır, gerçek geometri henüz doğrulanmadı.

### B.2.1 — Dış daire doğrulaması

Kullanıcı ekran görüntülerinden Stator_Core sheet nesnesi, Global koordinat sistemi, merkez (0,0,0) mm, Z ekseni, Radius=Rs_o ve Evaluated Value=1475.5mm, Number of Segments=0, CreateCircle ve CoverLines işlemleri doğrulandı. Fit All sonrasında ölçek binlerce mm mertebesinde. Dış daire tamamlandı; Stator_Bore ve Subtract henüz doğrulanmadı. Native AEDT arşivlenmedi.
