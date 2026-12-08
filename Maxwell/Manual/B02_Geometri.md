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

### B.2.1 — Halka doğrulaması

8 Aralık kullanıcı ekran görüntülerinde Subtract penceresi: Blank Parts=Stator_Core, Tool Parts=Stator_Bore, Clone tool objects kapalı. Sonuç tek Stator_Core sheet ve halka biçiminde iç açıklık; CreateCircle, CoverLines, Subtract geçmişi görünüyor. B.2.1 görsel kontrol tamamlandı. İç dairenin sayısal parametresi ve alan ölçümü ayrı kanıtla doğrulanmadı. Native AEDT arşivlenmedi.

## B.2.2 — Stator olukları

Analitik parametre dosyasında 180 oluk, 18 mm genişlik ve 105 mm derinlik vardır. [CAD geometri kodu](../../AutoCAD/generate_geometry.cjs) düz kenarlı açık olukları, +Y yönündeki referans oluğundan başlayarak üretir. CAD'deki oluk tabanı y=Rs_i+slot_h, yan sınırlar x=±slot_w/2; ağız stator iç dairesiyle kesişir. Aynı kesiti Maxwell'de dikdörtgen kesici ile elde edeceğiz.

| Name | Value | Unit | Description |
|---|---|---|---|
| slot_w | 18 | mm | Stator Slot Width |
| slot_h | 105 | mm | Stator Slot Depth |
| slot_overlap | 1 | mm | Slot Cutting Overlap |
| slot_angle | 360deg/Qs | boş | Stator Slot Pitch Angle |

Genişlik bakır yerleşimini ve diş kesitini, derinlik sargı alanını ve boyunduruğu etkiler. Slot overlap, Boolean çıkarma sırasında kesiciyi stator iç açıklığına taşır; fiziksel tasarım ölçüsü değildir. Nominal taban yarıçapını değiştirmez. Stator iç yüzeyindeki oluk adımı pi*2521/180≈44.0 mm, mekanik açı 2°.

![Referans oluk kesicisi](Figures/b02-slot-cutter.svg)

### İlk oluk kesicisi

Draw > Rectangle, kapalı 2D sheet; Name=Slot_Cutter, Global XY, Z normal. CreateRectangle özelliklerinde başlangıç köşesi (-slot_w/2,Rs_i-slot_overlap,0mm), XSize=slot_w, YSize=slot_h+slot_overlap. Beklenen başlangıç (-9,1259.5,0) mm, boyutlar 18×106 mm, son köşe (9,1365.5,0) mm. Kesici ağızdan 1 mm taşar, nominal derinlik 105 mm kalır. İç çemberle gerçek kesişim CAD'deki düz yan duvarları oluşturur. İlk kesici ekran görüntüsü doğrulanmadan çoğaltma yapılmayacak.

Sonraki işlem Edit > Duplicate > Around Axis, Global Z, 2° adım ve orijinal dahil toplam 180 nesne. Ayrı nesneler için Attach to Original Object kapalı. Ardından yalnız kesicileri tool, Stator_Core nesnesini blank seçerek çıkarma. Henüz hiçbir oluk çizimi veya çoğaltma doğrulanmadı.

ANSYS yardım: [Rectangle](https://ansyshelp.ansys.com/public/Views/Secured/Electronics/v252/en/Subsystems/Maxwell/Content/Modeler/DrawingaRectangle.htm), [Duplicate Around Axis](https://ansyshelp.ansys.com/public/Views/Secured/Electronics/v252/en/Subsystems/Maxwell/Content/Modeler/DuplicatingObjectsAroundanAxis.htm).

### B.2.2 — İlk oluk kesicisi doğrulaması

Kullanıcının CreateRectangle ekranında Global koordinat sistemi, Position=(-slot_w/2, Rs_i-slot_overlap, 0mm), Axis=Z, XSize=slot_w (18mm), YSize=slot_h+slot_overlap (106mm) doğrulandı. Başlangıç X=-9mm, Y=1259.5mm. Nominal taban Y=1365.5mm ve merkez hattındaki boyunduruk 110mm. Nesne adı ve nihai kayıt dosyası bu ekranda bağımsız doğrulanmadı. slot_angle değişkeni de bu ekranda gösterilmedi. Sıradaki işlem yalnız Slot_Cutter nesnesini seçerek Edit > Duplicate > Around Axis: Global Z, 2deg, Total Number=180 (orijinal dahil), Attach to Original Object kapalı. Alanlar kabul ediyorsa slot_angle ve Qs ifadeleri kullanılır; kabul etmiyorsa 2deg/180 sayısal girilir ve ileride çoğaltma parametresi ayrıca güncellenir. Çoğaltma ve Subtract henüz yapılmış kabul edilmedi. [ANSYS Maxwell Duplicate Around Axis](https://ansyshelp.ansys.com/public/views/secured/electronics/v251/en/Subsystems/Maxwell/Content/Modeler/DuplicatingObjectsAroundanAxis.htm).

### B.2.2 — Çevresel çoğaltma kontrolü

Kullanıcının Duplicate Around Axis ekranında Z ekseni, 2 deg, Total Number=180 ve Attach To Original Object kapalı. Sonraki görünümde çevre boyunca kesici kopyaları görülüyor. Sayısal nesne sayısı henüz ayrı kontrol edilmedi. Measure Data ilk Slot_Cutter için Area=1908 mm², Volume=0 mm³, 1 sheet, 1 face, 4 edge gösteriyor. Analitik kesici alanı 18×106=1908 mm²; doğrulandı. Çoğaltma sayısal 2° ve 180 ile yapılmış; Qs değişirse çoğaltma ayarı ayrıca güncellenmeli. Sıradaki adım: Object seçim modunda tüm nesneleri seç, 181 nesne beklendiğini kontrol et. Modeler > Boolean > Subtract; Blank Parts yalnız Stator_Core, Tool Parts 180 kesici, Clone tool objects kapalı. Sonuç tek oluklu stator sheet olmalı. Subtract ve native AEDT henüz doğrulanmadı.

Beklenen analitik alan kontrolü: oluksuz halka 1848010.46 mm²; tek oluğun çıkarılan alanı düz taban ve paralel yan duvarlar için yaklaşık 1890.1928 mm² (105×18 mm² ve iç daire eğriliğinden gelen 0.1928 mm²). 180 oluk sonrası beklenen stator alanı 1507775.76 mm². 1 mm kesici taşmasının stator boşluğunda kalan kısmı demir alanından çıkarılmaz. Bu değer gerçek Maxwell ölçümü değildir.
