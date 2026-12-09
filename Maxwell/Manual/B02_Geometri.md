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

### B.2.2.4 — Stator geometrisi doğrulaması (8 Aralık ekran görüntüsü)

PASS: Maxwell Measure Data alanı 1507775.762 mm², analitik referans 1507775.761766632 mm². Mutlak fark 0.000233368 mm², bağıl fark yaklaşık 1.5478e-8 %. Gösterilen 0.001 mm² hassasiyetinde eşleşir. Volume=0 mm³, Lumps=1, Sheets=1, Faces=1, Loops=2, Edges=721, CoEdges=721, Vertices=720. Her açık oluk üç düz kenar ve iki ağız/iki taban köşesi, oluklar arasında bir iç daire yayı; 180×4=720 köşe, 180×4+1=721 kenar (tek dış çember). Sonuç tek Stator_Core sheet ve iki Subtract geçmişi. Malzeme hâlâ vacuum; bu yalnız geometrik doğrulamadır. Native AEDT arşivlenmedi; ekran görüntüsünde kaydedilmemiş değişiklik işareti var. Ctrl+S yapılmalı.

## B.2.3 — Rotor geometrisi

### B.2.3.1 — Rotor boyunduruğu (Rotor Yoke)

Rotor boyunduruğu komşu kutuplar arasında manyetik dönüş yolunu ve kutupların taşıyıcı gövdesini sağlar. [Analitik parametreler](../../Analytical_Design/parameters.json) ve [AutoCAD geometri kodu](../../AutoCAD/generate_geometry.cjs) ile aynı ölçüler korunur. Kutup yüksekliği 197 mm, rotor boyunduruk kalınlığı 105 mm.

| Name | Value | Unit | Description |
|---|---|---|---|
| pole_h | 197 | mm | Total Pole Height |
| ryoke_h | 105 | mm | Rotor Yoke Thickness |
| Rry_o | Rr_o-pole_h | boş | Rotor Yoke Outer Radius |
| Rry_i | Rry_o-ryoke_h | boş | Rotor Yoke Inner Radius |

Dış yarıçap 1058.5 mm, iç yarıçap 953.5 mm, dış çap 2117 mm ve iç çap 1907 mm. Rr_o rotor kutup tepe yarıçapı, Rry_o ise sadece boyunduruk dış yarıçapıdır. Bağımlı ifadelerde Unit alanı boş bırakılır.

![Rotor boyunduruğu ölçüleri](Figures/b02-rotor-yoke.svg)

$$
R_{ry,o}=R_{ro}-h_p=1255.5-197=1058.5\ \mathrm{mm}
$$

$$
R_{ry,i}=R_{ry,o}-h_{ry}=1058.5-105=953.5\ \mathrm{mm}
$$

### Uygulama

1. Stator alanını doğruladıktan sonra Ctrl+S yap. Local Variables ekranında yukarıdaki dört değişkeni tanımla.
2. Draw > Circle, içi dolu sheet. Rotor_Yoke nesnesi, Global merkez (0,0,0), Axis=Z, Radius=Rry_o, Number of Segments=0.
3. Aynı merkezde Rotor_Yoke_Bore nesnesi, Radius=Rry_i, Axis=Z, Number of Segments=0. Stator_Core seçilmemeli.
4. Yalnız Rotor_Yoke ve Rotor_Yoke_Bore seç, Modeler > Boolean > Subtract. Blank=Rotor_Yoke, Tool=Rotor_Yoke_Bore, Clone tool objects kapalı. Stator_Core nesnesi değişmeden korunacak.
5. Measure > Object ile yalnız Rotor_Yoke alanını kontrol et. Beklenen analitik alan pi*(1058.5²−953.5²) = 663692.864 mm². Tek rotor halkası ve stator nesnesi kalmalı. Ctrl+S.

Bu iç açıklık ileride göbek/mil yapısı için ayrılan bölgedir; 1907 mm doğrudan gerçek mil çapı olarak yorumlanmamalı. Şu an ek mekanik göbek/mil çizilmiyor. Malzemeler geçici vacuum. Rotor boyunduruğu ve sonraki kutup geometrisi henüz kullanıcı ekran görüntüsüyle doğrulanmadı.

### B.2.3.1 — Rotor boyunduruğu doğrulaması (9 Aralık)

PASS: kullanıcı değişken ekranında pole_h=197mm, ryoke_h=105mm, Rry_o=1058.5mm, Rry_i=953.5mm ve slot_angle=2deg doğru. Measure Data Rotor_Yoke=663692.864 mm²; analitik pi*(1058.5²−953.5²)=663692.86399738 mm². Volume=0, Lumps=1, Sheets=1, Faces=1, Loops=2, Edges=2, CoEdges=2. Stator_Core korunmuş. Native AEDT depoda yok; yıldız işareti nedeniyle Ctrl+S önerildi.

### B.2.3.2 — Kutup gövdesi (Pole Core)

DC uyarma bobini (103 sarım/kutup) kutup gövdesini çevreler. Gövde akıyı boyunduruktan pabuca taşır. Genişliği doyum ve bobin yerleşimini belirler. Analitik kaynakta genişlik 171.5 mm, pabuç yüksekliği 39.4 mm, toplam kutup yüksekliği 197 mm. Nominal gövde yüksekliği 157.6 mm, +Y referansında gövde üst sınırı 1216.1 mm.

| Name | Value | Unit | Description |
|---|---|---|---|
| pole_core_w | 171.5 | mm | Pole Core Width |
| pole_shoe_h | 39.4 | mm | Pole Shoe Height |
| pole_core_h | pole_h-pole_shoe_h | boş | Pole Core Height |
| pole_core_top | Rr_o-pole_shoe_h | boş | Pole Core Top Position |
| pole_root_overlap | 5 | mm | Pole Root Drawing Overlap |

Kutup kökünün düz alt kenarı yalnız geçici oluşturulur. Boyunduruk yarıçapı 1058.5 mm, yarı gövde genişliği 85.75 mm. Çemberin yan kenarlardaki Y koordinatı sqrt(1058.5²−85.75²)=1055.020942 mm. 5 mm çizim payıyla alt kenar 1053.5 mm olur, yani her iki köşede de boyunduruğa taşar. Bu pay fiziksel boşluk veya ek kutup yüksekliği değildir. Geometri değişirse bu taşma tekrar kontrol edilmeli.

![Kutup kökü çizim ve kesme geometrisi](Figures/b02-pole-core.svg)

Draw > Rectangle. Name=Pole_Core, Global XY, Axis=Z. Position=(-pole_core_w/2,Rry_o-pole_root_overlap,0mm), XSize=pole_core_w, YSize=pole_core_h+pole_root_overlap. Beklenen başlangıç (-85.75,1053.5,0) mm; boyut 171.5×162.6 mm; üst sınır 1216.1 mm. İlk dikdörtgen alanı 27885.900 mm².

Kutup gövdesi ve boyunduruk farklı malzeme bölgeleri olarak korunacaktır. Yalnız Pole_Core ve Rotor_Yoke seç; Modeler > Boolean > Subtract: Blank=Pole_Core, Tool=Rotor_Yoke, Clone tool objects before operation AÇIK. Böylece boyunduruk silinmeden kutup gövdesindeki kesişen alan çıkarılır. Gövde kökü boyunduruk dış çemberiyle temas eder, örtüşmez. Trim sonrası beklenen alan 27227.155 mm². Ölçüm ve nesne kontrolü yapılacak. Pabuç daha sonra gövdeye birleştirilecek; boyunduruk ayrı kalacak. İlk kutup +Y seçildi; CAD kodunun sıfır açısı +X olsa da 90° altı kutup adımı ve 45 oluk adımı olduğundan tam 360° geometrinin konum kümesi eşdeğerdir. Sargı faz sırası ve elektriksel referans ileride ayrıca doğrulanmalı.

[ANSYS 2026 R1 Subtract](https://ansyshelp.ansys.com/public/views/secured/electronics/v261/en/subsystems/maxwell/content/Modeler/SubtractingObjects.htm). Henüz kutup gövdesi çizimi veya kırpma doğrulanmadı.

### B.2.3.2 — Kutup gövdesi doğrulaması (9 Aralık)

PASS: ekran görüntülerinde pole_core_w=171.5mm, pole_shoe_h=39.4mm, pole_core_h=157.6mm, pole_core_top=1216.1mm ve pole_root_overlap=5mm. Rotor_Yoke alanı 663692.864 mm² olarak korunmuş. Pole_Core ölçümü 27227.15524 mm²; analitik 27227.155240627 mm². Tek sheet, tek face, tek loop, 4 edge, 4 vertex. Kutup kökü kırpması geometrik olarak doğrulandı. Malzemeler vacuum, native AEDT henüz arşivlenmedi.

### B.2.3.3 — Kutup pabucu (Pole Shoe)

Kutup pabucu akının stator çevresine dağılımını biçimlendirir. Hava aralığı büyüdüğünde yerel relüktans artar; demir relüktansı, oluk ve kaçak etkileri ihmal edilirse sabit yerel MMF altında B yaklaşık 1/gap ile değişir. Gerçek B dağılımı FEM ile doğrulanacak.

CAD kaynak kodu (AutoCAD/generate_geometry.cjs) nominal kutup adımı 330mm, örtme oranı 0.75 ve stator iç yarıçapı 1260.5mm ile aşağıdaki profili oluşturur:

$$
\delta(s)=\frac{\delta_0}{\cos(\pi s/\tau_p)},\qquad r(s)=R_{si}-\delta(s)
$$

s, stator iç çemberi boyunca kutup merkezinden ölçülen yay koordinatıdır. Nominal pabuç yay genişliği 247.5mm, yarısı 123.75mm. Gerçek teğetsel uç koordinatı 122.270641mm, pabuç düz taban Y=1216.1mm. Minimum radyal aralık 5mm, uçta 13.065630mm. Nominal 330mm adım CAD ile uyumluluk için aynen korunur; yuvarlatılmış Dsi üzerinden hesaplanan çevresel adım çok az farklıdır.

![Kutup pabucu profili ve ideal hava aralığı](Figures/b02-pole-shoe.svg)

| Name | Value | Unit | Description |
|---|---|---|---|
| pole_pitch_ref | 330 | mm | Nominal Pole Pitch |
| pole_cover | 0.75 | boş | Pole Coverage Ratio |
| pole_half_arc | pole_cover*pole_pitch_ref/2 | boş | Half Pole Shoe Arc Length |

Yeni parametreler girildikten sonra Draw > Equation Based Curve. Global XY, _t=-1…1, s=_t*pole_half_arc. Aday ifadeler:

X(_t) = (Rs_i-gap/cos(PI*pole_cover*_t/2))*sin(_t*pole_half_arc/Rs_i)
Y(_t) = (Rs_i-gap/cos(PI*pole_cover*_t/2))*cos(_t*pole_half_arc/Rs_i)
Z(_t) = 0

Start_t=-1, End_t=1, Points=33. Referans CAD 33 örnek ve 32 düz segment kullanıyor; Maxwell equation-based curve aynı noktaları hedefler ancak interpolasyon biçimi farklı olabilir. 2026 R1 yardımında birimli değişkenlerin değerlendirilmesine ilişkin uyarı var; merkez (0,1255.5), uçlar (±122.270641,1241.427565) mm kontrol edilmeden yüzey oluşturulmayacak. PI yazımı Equation Dialog Insert Quantity menüsünden doğrulanabilir. Eğer birim veya ifade sorunu oluşursa önce sayısal eşdeğer ile test yapılacak.

Sonraki aşamada eğri uçları düz yan kenarlar ve Y=pole_core_top tabanı ile kapatılır, Unite ve Cover Lines kullanılarak sheet oluşturulur; kutup gövdesiyle Unite edilir, Rotor_Yoke ayrı kalır. Henüz bu işlemler yapılmadı.

Kaynak: [ANSYS 2026 R1 Equation Based Curve](https://ansyshelp.ansys.com/public/Views/Secured/Electronics/v261/en/Subsystems/Maxwell/Content/Modeler/DrawinganEquationBasedCurve.htm), [Cover Lines](https://ansyshelp.ansys.com/public/views/secured/electronics/v261/en/subsystems/maxwell/content/Modeler/CoveringLines.htm).

### B.2.3.3 — Equation Based Curve ilk deneme (9 Aralık)

Kullanıcı ekranında pole_pitch_ref=330mm, pole_cover=0.75, pole_half_arc=123.75mm doğru. Equation Based Curve penceresinde 'You need to input an equation' hatası görülüyor; modal pencere diğer alanları kapattığı için kesin neden bilinmiyor. Önceki PI yazımı Maxwell dokümantasyonundaki küçük harfli pi ile değiştirilecek. X/Y ifadeleri ayrı alanlara, Z(_t)=0, Start_t=-1, End_t=1, Points=33 girilecek; gerekirse ... Edit Equation ile onaylanacak. Hata devam ederse yalnız sayısal eşdeğer ifadeler ile teşhis yapılacak. 2026 R1 yardımında birim dönüşümü uyarısı olduğundan merkez (0,1255.5) mm ve uçlar (±122.270641,1241.427565) mm ölçülmeden eğri kabul edilmeyecek. Sayısal test parametrik model yerine kalıcı çözüm değildir. Profil henüz oluşmadı. Kaynaklar: https://ansyshelp.ansys.com/public/Views/Secured/Electronics/v242/en/Subsystems/Maxwell/Content/DefininganExpression.htm ve https://ansyshelp.ansys.com/public/views/secured/electronics/v261/en/subsystems/Maxwell/Content/Modeler/DrawinganEquationBasedCurve.htm .

### B.2.3.3 — Eğri oluşturuldu ve kontur kapatma adımı (9 Aralık)

Kullanıcı, ilk 'You need to input an equation' hatasının Z(_t) alanını boş bırakmasından kaynaklandığını bildirdi. Z=0 ile eğri oluştu; ekran görüntüsünde Lines altında EquationCurve ve +Y kutup gövdesinin üstündeki eğri görülüyor. Kullanılan PI/pi yazımı, gerçek koordinatlar ve nokta sayısı bu ekran görüntüsünde ayrı ayrı doğrulanmadı. Eğri henüz sheet değildir.

Referans eğri uçları (±122.2706409903071,1241.4275648161695,0) mm ve merkez (0,1255.5,0) mm. Measure > Position ile doğrula. Kapatma için aşağıdaki parametreler kullanılabilir; Unit boş:
- pole_shoe_edge_r = Rs_i-gap/cos(pi*pole_cover/2), 1247.434370351 mm (Pole Shoe Edge Radius).
- pole_shoe_edge_x = pole_shoe_edge_r*sin(pole_half_arc/Rs_i), 122.270640990 mm (Pole Shoe Edge X Position).
- pole_shoe_edge_y = pole_shoe_edge_r*cos(pole_half_arc/Rs_i), 1241.427564816 mm (Pole Shoe Edge Y Position).

Draw > Line, Straight, Absolute Cartesian, Global XY. Tek açık polyline için P1=(-pole_shoe_edge_x,pole_shoe_edge_y,0mm), P2=(-pole_shoe_edge_x,pole_core_top,0mm), P3=(pole_shoe_edge_x,pole_core_top,0mm), P4=(pole_shoe_edge_x,pole_shoe_edge_y,0mm). P4'te Done. Durum çubuğu ifadeleri kabul etmezse uçlarda gerçek vertex snap kullan, alt noktaları sayısal gir, ardından history point özelliklerinde parametrik ifadeleri korumayı dene. Yalnız yuvarlatılmış sayılar kullanmak kapalı konturda tolerans sorunu yaratabilir; snap ile doğrula. Snap ile girilmiş sabit noktaların otomatik parametrik kalacağı varsayılmamalı. EquationCurve ve yeni polyline dışında nesne seçme. Modeler > Boolean > Unite, ardından Modeler > Surface > Cover Lines. Tek Pole_Shoe sheet hedeflenir. CAD'in 33 örnek/32 düz segmentli referans profilinden hesaplanan alan yaklaşık 8695.130838 mm²; spline interpolasyonu varsa küçük fark beklenir. Pole_Core ile Unite ancak pabuç yüzeyi doğrulandıktan sonra yapılacak; Rotor_Yoke ayrı kalacak. Native AEDT henüz arşivlenmedi.

Kaynak: [2026 R1 Draw Line](https://ansyshelp.ansys.com/public/Views/Secured/Electronics/v261/en/subsystems/maxwell/content/Modeler/DrawingaLineSegment.htm), [Cover Lines](https://ansyshelp.ansys.com/public/views/secured/electronics/v261/en/subsystems/maxwell/content/Modeler/CoveringLines.htm).

### B.2.3.3 — Eğri uç koordinatları doğrulandı; klavye ile Line girişi (9 Aralık)

Measure Data: EquationCurve1 uçları (-122.270641,1241.427565,0) ve (122.270641,1241.427565,0) mm; mesafe 244.541282 mm. Üç bağımlı edge değişkeni doğru (ekran yuvarlamasıyla r=1247.4344mm, x=122.27064mm, y=1241.4276mm). Eğri uçları PASS. Line ekranında Enter the vertex ve Measure Data görünür; kullanıcı henüz polyline oluşturamadı. Mevcut komuttan Esc ile çık, Draw > Line, Absolute Cartesian, Tab ile X/Y/Z girişine geç, her koordinatı Tab ile değiştir ve Enter ile noktayı onayla. Fareyi hareket ettirme. Dört nokta P1=(-pole_shoe_edge_x,pole_shoe_edge_y,0), P2=(-pole_shoe_edge_x,pole_core_top,0), P3=(pole_shoe_edge_x,pole_core_top,0), P4=(pole_shoe_edge_x,pole_shoe_edge_y,0). Son noktadan sonra Enter veya sağ tık Done ile açık polyline tamamlanır; Close Polyline kullanılmaz. 2026 R1 kaynak: https://ansyshelp.ansys.com/public/views/secured/electronics/v261/en/subsystems/Maxwell/Content/Modeler/DefiningCartesianCoordinates.htm ve https://ansyshelp.ansys.com/public/Views/Secured/Electronics/v261/en/Subsystems/Maxwell/Content/Modeler/DrawingaLineSegment.htm . İfadelerin durum çubuğunda kabulü ve polyline oluşumu kullanıcı tarafında henüz doğrulanmadı. Native AEDT arşivlenmedi.

### B.2.3.3 — Koordinat çubuğu kısıtı (9 Aralık)

Kullanıcı ekranında `Can not accept variables in coordinate bar entry` hatası doğrulandı. Önceki doğrudan değişken giriş önerisi 2026 R1 arayüzünde geçerli değil. Draw > Line, Absolute Cartesian mm modunda sayısal dört nokta: (-122.270641,1241.427565,0), (-122.270641,1216.1,0), (122.270641,1216.1,0), (122.270641,1241.427565,0). Her noktayı Enter ile onayla, sonrasında Done ile açık polyline bitir. Uçlarda mümkünse gerçek vertex snap kullan. Unite/Cover öncesinde polyline history altında her segmentin Properties ekranını aç; ANSYS dokümantasyonu segment koordinatlarının sonradan düzenlenmesini destekliyor. Parametrik ifadelerin bu alanda kabulü henüz doğrulanmadı; kabul edilirse önceki dört noktanın değişken ifadeleriyle değiştirilmesi hedeflenir. Sayısal yuvarlama nedeniyle kontur kapanmazsa gerçek uç snap veya parametrik düzenleme kullanılmalı. Henüz polyline oluşmadı. Kaynaklar: https://ansyshelp.ansys.com/public/views/secured/electronics/v261/en/subsystems/Maxwell/Content/Modeler/AssigningaCrossSectionandDimensionstoaPolyline.htm ve https://ansyshelp.ansys.com/public/Views/Secured/Electronics/v242/en/Subsystems/Maxwell/Content/InsertingaLineSegment.htm . Native AEDT arşivlenmedi.

### B.2.3.3 — Fareyle polyline oluşturma alternatifi (9 Aralık)

Kullanıcı sayısal koordinat girişinde ilk Enter sonrasında çizime devam edemediğini bildirdi. Ekranın yeni durumu görülmediği için kesin neden belirlenmedi. Koordinat çubuğunda ısrar edilmeyecek: Draw > Line, fareyle sırasıyla yaklaşık sol üst, sol alt, sağ alt, sağ üst noktaları tek tıkla, sağ tık Done. Enter/Tab kullanılmayacak. EquationCurve1 korunacak. Ardından oluşan polyline'ın CreateLine segmentlerinin Properties ekranında uç koordinatları düzenlenecek; bu ekranda parametrik ifadelerin kabulü henüz doğrulanmadı. Unite/Cover Lines öncesi gerçek uçların tam eşleşmesi kontrol edilecek. Kaynak: https://ansyshelp.ansys.com/public/Views/Secured/Electronics/v261/en/Subsystems/Maxwell/Content/Modeler/DrawingaLineSegment.htm ve https://ansyshelp.ansys.com/public/views/secured/electronics/v261/en/subsystems/maxwell/content/Modeler/AssigningaCrossSectionandDimensionstoaPolyline.htm . Henüz yeni çizim doğrulanmadı.

### B.2.3.3 — Kapatma polylinesi oluştu (9 Aralık)

Kullanıcı sayısal koordinat giriş yöntemiyle Polyline1 nesnesini oluşturduğunu bildirdi. Ekran görüntüsünde Lines altında EquationCurve1 ve Polyline1/CreatePolyline ile üç kenarlı U biçimi doğru konumda görünüyor. Polyline uçlarının hassas koordinatları ve değişkenlere bağlılığı ayrı Properties ölçümüyle doğrulanmadı; sayısal çizim tam parametrik kabul edilmeyecek. Sıradaki işlem: Ctrl+S, yalnız EquationCurve1 ve Polyline1 nesnelerini Ctrl ile seç, Modeler > Boolean > Unite, tek kapalı kontur oluşursa Modeler > Surface > Cover Lines, sheet adını Pole_Shoe yap. Hata varsa uç bağlantıları kontrol edilir. Pole_Core ile henüz Unite yapılmayacak; önce Measure > Object ile pabuç alanı kontrol edilecek. Kaynak: https://ansyshelp.ansys.com/public/views/secured/electronics/v261/en/subsystems/maxwell/content/Modeler/CoveringLines.htm . Native AEDT henüz arşivlenmedi.

### B.2.3.3 — Kutup pabucu alan ve topoloji doğrulaması (9 Aralık)

PASS: kullanıcı ekranında Pole_Shoe, Sheets altında; CreateEquationCurve, Unite ve CoverLines geçmişi görülüyor. Measure Data: Area=8695.130838 mm², Volume=0 mm³, Lumps=1, Sheets=1, Faces=1, Loops=1, Edges=35, CoEdges=35, Vertices=35. CAD 33 örnekli profil referans alanıyla gösterilen hassasiyette eşleşiyor. 35 kenar, 32 profil segmenti ve 3 düz kenar ile uyumlu. Polyline'ın sayısal koordinatlarla oluşturulduğu biliniyor; tüm profil değişkenleri değiştirilerek yeniden oluşturulma testi yapılmadı. Bu nedenle nominal geometri doğrulandı ancak tam parametrik güncelleme doğrulanmadı. Malzeme vacuum, native AEDT arşivlenmedi.

### B.2.3.4 — Kutbun birleştirilmesi ve çevresel çoğaltılması

1. Ctrl+S. Yalnız Pole_Core ve Pole_Shoe seç, Modeler > Boolean > Unite; nesne adı Rotor_Pole. Rotor_Yoke ayrı kalmalı. Tek kutup alanı 27227.15524+8695.130838=35922.286078 mm². Measure Object ile tek lump ve tek face kontrolü yapılmalı; iki ayrı yüzey veya lump kalırsa çoğaltmadan önce temas düzeltilmeli.
2. Local Variables: pole_angle=360deg/Np (Unit boş, Description=Rotor Pole Pitch Angle); beklenen 15deg. Bu mekanik açıdır, 12 kutup çifti nedeniyle elektriksel karşılığı 180deg.
3. Yalnız Rotor_Pole seç; Edit > Duplicate > Around Axis, Global Z, Angle=15deg, Total Number=24 (orijinal dahil), Attach To Original Object kapalı. Ayrı kutup nesneleri korunur. Arayüzde değişken kabul edilmezse sayısal ayarlar kullanılır; Np değişirse tekrar düzenlenir.
4. Fit All. Beklenen 24 kutup + Rotor_Yoke + Stator_Core = 26 sheet nesnesi. 24 kutbun toplam referans alanı 862134.865872 mm²; rotor demirinin toplam referans alanı 1525827.729872 mm². Her kutup boyundurukla ortak sınırda, stator dişlerinden minimum nominal 5 mm radyal aralıkta olmalı. Görsel ve örnek alan kontrolü yapılacak. Henüz Unite veya çoğaltma doğrulanmadı. Sıradaki B.2.4 sargı bölgeleri; kutuplara N/S niteliği henüz atanmadı, bunu uyartım akım yönleri belirleyecek.

### B.2.3.4 — Rotor kutbu ve çevresel çoğaltma kontrolü (9 Aralık)

Kullanıcı ekranlarında Rotor_Pole alanı 35922.28608 mm² (referans 35922.286078 mm²), Volume=0, Lumps=1, Sheets=1, Faces=1, Loops=1, Edges=39, CoEdges=39, Vertices=39. Unite başarılı. pole_angle=360deg/Np=15deg doğru. Fit All ekranında tam çevresel kutup dizilimi ve DuplicateAroundAxis geçmişi görülüyor; 24 kutup hedefiyle görsel olarak uyumlu. Duplicate ayar penceresi ve toplam 26 nesne sayısı ayrıca ölçülmedi. B.2.3 demir geometrisi görsel/örnek alan kontrolü tamamlandı; tüm kopyaların alanı, min. hava aralığı, örtüşme ve model validation daha sonra kontrol edilecek. Malzemeler vacuum. Native AEDT arşivlenmedi; Ctrl+S gerekli.

## B.2.4 — Rotor uyarma sargıları (Field Winding)

Kaynaklar: [analitik parametreler](../../Analytical_Design/parameters.json), [CAD geometri kodu](../../AutoCAD/generate_geometry.cjs). Her kutup için 103 aktif sarım ve CAD detayında 1 pasif sarım, 34×1 mm şerit, 130 mm paket yüksekliği, 2.5 mm kutup izolasyonu, 9.5 mm alt destek. İlk kutup +Y yönünde. XY kesitinde her bobinin iki kenarı ±Z yönlü akım taşıyan iki ayrı bölgedir; N/S dizilimi B.3 uyartım aşamasında kurulacak. MMF=NI_f, örnek 50 A için 5150 At/kutup; gerçek akım henüz atanmadı. Eşdeğer sargı bölgesi izolasyonları da içerir, tamamı saf bakır değildir. Aktif bakır doluluk oranı 103×34×1/(34×130)=79.23%; pasif sarım dahil geometrik bakır oranı 80%. Kayıp hesabı için fiziksel sarım uzunlukları ve etkin bakır kesiti ayrıca dikkate alınmalı.

![İlk kutbun rotor sargı bölgeleri](Figures/b02-field-coils.svg)

### Yeni değişkenler

| Name | Value | Unit | Description |
|---|---|---|---|
| field_turns | 103 | boş | Active Field Turns per Pole |
| field_coil_w | 34 | mm | Field Coil Width |
| field_coil_h | 130 | mm | Field Coil Pack Height |
| field_ins | 2.5 | mm | Pole Core Insulation |
| field_support | 9.5 | mm | Field Coil Bottom Support Height |
| field_coil_y0 | Rry_o+field_support | boş | Field Coil Bottom Y Position |
| field_coil_x | pole_core_w/2+field_ins | boş | Field Coil Inner X Offset |

field_coil_y0=1068 mm, field_coil_x=88.25 mm. CAD ile aynı referans: y=1068..1198 mm, sağ x=88.25..122.25 mm, sol x=-122.25..-88.25 mm. Pabuç tabanına açıklık 1216.1−1198=18.1 mm, kutup yan yüzeyine 2.5 mm, yoke dış yarıçapına merkez hattı referansıyla 9.5 mm (gerçek bobin köşelerindeki radyal açıklık daha büyük). Sol/sağ dikdörtgenin alanı 34×130=4420 mm², çift alanı 8840 mm².

### Uygulama

Draw > Rectangle ile iki sheet oluştur. CreateRectangle, Global XY, Axis Z. Sol: Field_Coil_L, Position=(-field_coil_x-field_coil_w,field_coil_y0,0mm), XSize=field_coil_w, YSize=field_coil_h. Sağ: Field_Coil_R, Position=(field_coil_x,field_coil_y0,0mm), aynı boyut. Başlangıç noktaları (-122.25,1068,0) ve (88.25,1068,0) mm. İki bölge ayrı tutulmalı; rotor demirine Unite yapılmayacak. Şimdilik vacuum, B.3'te eşdeğer sargı malzemesi/uyartım tanımlanacak. İlk iki bobin bölgesinin alanları ve açıklıkları ekran görüntüsüyle doğrulandıktan sonra yalnız bu iki nesne birlikte Z ekseninde 15° ve Total Number=24 ile çoğaltılır (Attach kapalı). 48 sargı bölgesi beklenir; henüz oluşturulmadı. Stator sargıları sonraki aşama.

### B.2.4.1 — İlk rotor sargı çifti doğrulaması (9 Aralık 2026)

Kullanıcı ekran görüntülerinde field_turns=103, field_coil_w=34mm, field_coil_h=130mm, field_ins=2.5mm, field_support=9.5mm, field_coil_y0=1068mm, field_coil_x=88.25mm doğrulandı. Measure Data: Field_Coil_L ve Field_Coil_R ayrı ayrı 4420 mm², Volume=0 mm³, Lumps=1, Sheets=1, Faces=1, Loops=1, Edges=4, CoEdges=4, Vertices=4. Alan referansı 34×130=4420 mm² ile eşleşir. İlk çift görsel olarak +Y kutbunun iki yanında, demirden ayrı. Açıklıklar sayısal mesafe ölçümüyle ayrıca doğrulanmadı. 103 sarım yalnız tasarım değişkenidir; excitation henüz atanmadı. Malzemeler vacuum. Native AEDT arşivlenmedi.

### B.2.4.2 — Rotor sargılarının çevresel çoğaltılması

Yalnız Field_Coil_L ve Field_Coil_R birlikte seçilir. Edit > Duplicate > Around Axis: Z, 15deg, Total Number=24 (orijinal dahil), Attach To Original Object kapalı. İki nesne birlikte çoğaltıldığı için toplam 48 ayrı eşdeğer sargı kesiti oluşması beklenir; 48 değeri Total Number alanına girilmez. Toplam eşdeğer sargı alanı 48×4420=212160 mm²; bu saf bakır alanı değildir. Beklenen model envanteri 1 stator + 1 rotor boyunduruğu + 24 kutup + 48 sargı bölgesi = 74 sheet nesnesi. Fit All ve Object seçim modunda Ctrl+A ile toplam nesne sayısı kontrol edilir; seçimi kaldırıp Ctrl+S yapılır. Örnek kopya alanı 4420 mm² olmalı. Çoğaltma henüz doğrulanmadı. B.3 aşamasında ilk +Y kutbu için örnek N yönü sol +Z, sağ −Z; sonraki kutupta terslenir. Tüm bölgeler için net eksenel amper-sarım toplamı sıfır olmalı. Akım yönleri ve gerçek excitation ayrı aşamada doğrulanacak. Sonraki B.2.5 stator çift katmanlı sargıları.

### B.2.4.2 — Rotor sargıları adet doğrulaması (9 Aralık 2026)

Ekran görüntüsünde durum çubuğu '74 objects are selected' gösteriyor. Tam çevresel geometri ve Rotor_Pole_23 görünümüyle birlikte beklenen 1 stator + 1 boyunduruk + 24 kutup + 48 sargı bölgesi envanteriyle uyumlu. Toplam nesne adedi PASS; her kopyanın alanı ve örtüşmesizliği ayrı ayrı ölçülmedi. B.2.4 geometrik aşaması tamamlandı. Native AEDT arşivlenmedi; proje yıldız işareti nedeniyle Ctrl+S önerildi. Excitation ve malzeme henüz atanmadı.

## B.2.5 — Çift katmanlı stator sargıları

Kaynak: [analitik parametreler](../../Analytical_Design/parameters.json), [CAD geometri üreticisi](../../AutoCAD/generate_geometry.cjs), [oluk detay çizimi üreticisi](../../AutoCAD/generate_slot_sheet.cjs). CAD assembly kodu her katmanda x=±5.88 mm, yükseklik 30.24 mm, derin katmanın taban tarafından uzaklığı 2.9 mm ve iki eşdeğer katman arasındaki radyal boşluk 8.8 mm kullanır. İki tarafta 2.4 mm ana izolasyon ve arada 4 mm ayırıcı kabulüyle 8.8 mm elde edilir. 2.9 mm taban mesafesi CAD yerleşim kabulüdür (2.4 mm ana izolasyon + 0.5 mm pay); üretim onayı değildir. 8 sarım/bobin, sarım başına 2 paralel tel, çıplak tel 5×3 mm, bobin adımı 7 oluk, 2 paralel faz kolu. 16 tel, 16 sarım demek değildir. Bir bobin kenarında bakır kesiti 240 mm²; eşdeğer bölge alanı 355.6224 mm² ve bakır doluluğu yaklaşık %67.49. Ana izolasyon eşdeğer bölge dışında kalır. İlk magnetostatik boşta analizde stator akımı sıfır olacak. Elektriksel bağlantılar ve akım yönleri sonraki aşamada tanımlanır.

![İlk oluğun iki eşdeğer bobin kenarı](Figures/b02-stator-coils.svg)

| Name | Value | Unit | Description |
|---|---|---|---|
| stator_turns | 8 | boş | Turns per Stator Coil |
| coil_pitch | 7 | boş | Coil Pitch in Slots |
| parallel_paths | 2 | boş | Parallel Paths per Phase |
| stator_coil_w | 11.76 | mm | Stator Coil Side Width |
| stator_coil_h | 30.24 | mm | Stator Coil Side Height |
| stator_bottom_clear | 2.9 | mm | Slot Bottom to Coil Clearance |
| stator_layer_gap | 8.8 | mm | Gap Between Coil Side Envelopes |
| stator_deep_y | Rs_i+slot_h-stator_bottom_clear-stator_coil_h | boş | Deep Coil Side Bottom Y |
| stator_bore_y | stator_deep_y-stator_layer_gap-stator_coil_h | boş | Bore Coil Side Bottom Y |

İlk oluk +Y yönünde. Deep (alt katman): başlangıç (-5.88,1332.36,0) mm, bitiş (5.88,1362.60,0) mm. Bore (üst katman): başlangıç (-5.88,1293.32,0) mm, bitiş (5.88,1323.56,0) mm. İki eşdeğer dikdörtgen arasındaki boşluk 8.8 mm; slot duvarlarına 3.12 mm yan mesafe, nominal ağızdan bore bölgesine 32.82 mm. Her nesne 355.6224 mm². Draw > Rectangle, Global XY, Axis Z, XSize=stator_coil_w, YSize=stator_coil_h. Nesne adları Stator_Coil_Deep ve Stator_Coil_Bore; Position sırasıyla (-stator_coil_w/2,stator_deep_y,0mm) ve (-stator_coil_w/2,stator_bore_y,0mm). Ayrı sheet nesneleri, geçici vacuum. İlk iki bölge ölçülmeden çoğaltılmayacak. Sonraki işlem iki bölgeyi birlikte 2° ve Total Number=180 ile çoğaltmak; 360 stator sargı bölgesi, toplam 434 sheet nesnesi (hava bölgesi henüz hariç). Henüz stator sargısı çizilmedi.

### B.2.5.1 — İlk stator sargı çifti doğrulaması (9 Aralık 2026)

Kullanıcı ekranlarında stator_turns=8, coil_pitch=7, parallel_paths=2, stator_coil_w=11.76mm, stator_coil_h=30.24mm, stator_bottom_clear=2.9mm, stator_layer_gap=8.8mm, stator_deep_y=1332.36mm, stator_bore_y=1293.32mm doğru. Measure Data: Stator_Coil_Deep ve Stator_Coil_Bore ayrı ayrı 355.6224 mm² (11.76×30.24), Volume=0, Lumps=1, Sheets=1, Faces=1, Loops=1, Edges=4, CoEdges=4, Vertices=4. İlk çift +Y referans oluğunda görsel olarak doğru konumda; gerçek kenar mesafeleri ve örtüşmesizlik ayrıca ölçülmedi. Sarım sayısı/bağlantılar henüz excitation olarak atanmadı; malzeme vacuum. Native AEDT arşivlenmedi.

### B.2.5.2 — Stator sargılarının çevresel çoğaltılması

Yalnız Stator_Coil_Deep ve Stator_Coil_Bore seç; Edit > Duplicate > Around Axis, Global Z, Angle=2deg, Total Number=180 (orijinal dahil), Attach To Original Object kapalı. İki nesne birlikte çoğaltılarak 360 ayrı sargı bölgesi elde edilir. Fit All, Object seçim modu, Ctrl+A: beklenen toplam 74+360=434 nesne. Stator sargı bölgeleri toplam alanı 360×355.6224=128024.064 mm²; gerçek çıplak bakır kesitlerinin toplamı 360×240=86400 mm². Bu toplamlar eksenel uç bağlantılarını veya hacmi içermez. Bir örnek kopyanın alanı ve yakın görünümde oluk yerleşimi kontrol edilir, seçim kaldırılır, Ctrl+S. Henüz çoğaltma doğrulanmadı. Sonraki B.3 aşamasında model derinliği, uygun B-H malzemeleri, sargı uyartımı, çözüm bölgesi ve sınırlar tanımlanacak. İlk boşta magnetostatik analizde stator akımı sıfır; tam faz bağlantı haritası transient/ yük analizi öncesinde doğrulanacak. Geometrik doğrulama elektromanyetik doğrulama değildir.

### B.2.5.2 — Tam aktif geometri envanter doğrulaması (9 Aralık 2026)

Ekranda '434 objects are selected'. Beklenen 1 stator, 1 rotor boyunduruğu, 24 kutup, 48 rotor ve 360 stator sargı bölgesi envanteriyle uyumlu; B.2 aktif geometri görsel/adet/örnek alan kontrolleri tamamlandı. Tüm kopyalar için örtüşme ve min. aralık kontrolü, Maxwell Validation, native AEDT arşivleme henüz yapılmadı. Malzemeler vacuum, yıldız işareti nedeniyle Ctrl+S önerildi. Sonraki [B.3 malzeme ve sınır koşulları](B03_Malzeme_ve_Sinir_Kosullari.md).
