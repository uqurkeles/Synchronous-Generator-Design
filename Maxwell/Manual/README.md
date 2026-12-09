# Maxwell Manual — Kol B

Güncelleme: 9 Aralık 2026. Durum: Manual ilk çözüm yakınsadı; Mag_B plot max 2.123267 T, Rotor_Yoke Mag_H plot max 13845.473 A/m. Cast steel özgün veri aralığı aşılıyor; yerel H konumu ve yayılımı kontrol edilecek. Native AEDT checkpoint bekliyor.

## Amaç

Boduroğlu hesaplarından hareketle Maxwell 2D modelini boş bir projeden başlayarak kendimiz oluşturuyoruz. RMxprt aktarımı ve FEMM geometrisi bu modelin başlangıç noktası değildir. Öğrenme önceliklidir; bu kolun bitmesi 10 Aralık tesliminin ön koşulu değildir.

## Ortak referanslar

- [Ana plan](../../ROADMAP.md), [proje kuralları](../../PROJECT_GUIDELINES.md)
- [Analitik parametreler](../../Analytical_Design/parameters.json), [ana rapor](../../Documentation/Design_Report.qmd)
- [AutoCAD](../../AutoCAD/README.md), [RMxprt](../../RMxprt/README.md)
- [Kol A — Imported](../Imported/README.md)

## Çalışma planı

| Kod | Aşama | Beklenen çıktı | Durum |
|---|---|---|---|
| B.1 | Program parametrelerinin girilmesi (5. hafta) | Çözüm türü, ölçü birimleri, tasarım değişkenleri | İlk grup tamamlandı |
| B.2 | FEM geometrisi (7. hafta) | Stator, oluklar, rotor, kutuplar, sargı bölgeleri | Aktif geometri doğrulandı |
| B.3 | Malzeme ve sınır koşulları (8. hafta) | B–H, sargı akımları, sınırlar, mesh | Başladı |
| B.4.1 | Magnetostatic (9. hafta) | Boşta alan, akı çizgileri, hava aralığı B, doyum | Bekliyor |
| B.4.2 | Transient (9. hafta) | Rotor hareketi, boşta EMK ve nominal yük sonuçları | Bekliyor |
| B.5 | Sonuç değerlendirme (10. hafta) | Grafikler ve fiziksel yorum | Bekliyor |
| B.6 | Karşılaştırma (11. hafta) | Boduroğlu, RMxprt, Imported ve Manual | Bekliyor |

### Şimdi yapılacak

- [x] B.1.1 başlangıç çözüm türü seçimi: Maxwell 2D Magnetostatic, Cartesian XY.
- [x] Boş proje, Magnetostatic XY, mm ve SG_Maxwell_Manual proje adı ekran görüntülerinden doğrulandı; yerel kayıt kullanıcı tarafından bildirildi.
- [x] İlk bağımsız değişkenler Dsi, Dso, gap, Qs, Np doğrulandı.
- [x] Maxwell2DDesign1 tasarımını SG_Magnetostatic olarak yeniden adlandır; dört türetilmiş değişkeni gir ve Evaluated Value kontrolü yap.
- [x] B.1 tasarım değişkenlerini gir ve kontrol et.
- [x] B.2.1 iki daire ve Boolean Subtract ile Stator_Core halkası görsel olarak doğrulandı.
- [x] B.2.2 ilk kesici, 180 adet çevresel çoğaltma, Subtract ve stator alan/topoloji doğrulaması.
- [x] B.2.3.1 rotor boyunduruğu değişkenleri ve halka alan/topoloji doğrulaması.
- [x] B.2.3.2 ilk kutup gövdesi ve boyundurukla örtüşmesiz temas kontrolü.
- [x] B.2.3.3 ilk kutup pabucu profil eğrisi, kapalı sheet, alan ve topoloji doğrulaması.
- [x] B.2.3.4 ilk kutbu birleştir ve çevresel çoğaltmayı görsel olarak kontrol et (toplam adet ayrıca doğrulanacak).
- [x] B.2.4.1 ilk rotor bobininin iki sargı bölgesini oluştur ve alan/topoloji kontrolü yap.
- [x] B.2.4.2 iki sargı bölgesini çoğalt ve toplam 74 nesneyi kontrol et.
- [x] B.2.5.1 ilk olukta Deep ve Bore eşdeğer bobin kenarlarını oluştur ve alanlarını doğrula.
- [x] B.2.5.2 iki sargı bölgesini 180 oluğa çoğalt, toplam 434 nesneyi doğrula.
- [x] B.3.1.1 SG_Stator_Steel nonlinear B-H ve laminasyon tanımı, statora atama (ayrı Validate sonucu görülmedi).
- [x] B.3.1.2 SG_Pole_Steel tanımı ve Validate Material (görünen kutuplara atandı).
- [ ] SG_Pole_Steel grubunda 24 kutbun tamamını kontrol et.
- [x] B.3.1.3 SG_Rotor_Cast_Steel tanımı ve Rotor_Yoke ataması (ayrı Validate ekranı yok).

Başlangıçta 360° model öğrenme amacıyla tercih edildi. Çözüm maliyeti yüksek çıkarsa periyodik sektör ayrı bir karar olarak değerlendirilecek. Magnetostatic çözüm tek başına dönen makinenin zamana bağlı EMK'sını üretmez. Transient ayrı tasarım olarak kurulacak.

## İlk tasarım girdileri

| Değişken | Değer / ifade | Anlamı |
|---|---|---|
| Dsi | 2521mm | Stator iç çapı |
| Dso | 2951mm | Stator dış çapı |
| gap | 5mm | Minimum hava aralığı |
| Dro | Dsi-2*gap | Kutup tepe çapı |
| Qs | 180 | Oluk sayısı |
| Np | 24 | Toplam kutup sayısı |
| Rs_i | Dsi/2 | Stator iç yarıçapı |
| Rs_o | Dso/2 | Stator dış yarıçapı |
| Rr_o | Dro/2 | Kutup tepe yarıçapı |
| slot_w | 18mm | Oluk genişliği |
| slot_h | 105mm | Oluk derinliği |
| pole_core_w | 171.5mm | Kutup gövde genişliği |
| pole_shoe_h | 39.4mm | Kutup pabucu yüksekliği |
| field_turns | 103 | Kutup başına rotor sarımı |

Ek girişler: 7 oluk bobin adımı, 8 tur/bobin, faz başına 2 paralel kol. Bunlar başlangıç referanslarıdır; programda girilmiş değerler değildir. Eksenel fiziksel boy 390 mm, kanalsız paket 330 mm, fiktif boy yaklaşık 372,86 mm; 2D model derinliği ve istifleme temsili ayrıca gerekçelendirilecek.

## İlerleme kaydı

| Tarih | İş | Kanıt / sonuç | Sıradaki adım |
|---|---|---|---|
| 2026-12-07 | Kol B kapsamı ve başlangıç planı belirlendi | Bu kayıt; yeni çözücü sonucu yok | Boş Maxwell 2D tasarımı oluştur |
| 2026-12-08 | B.1.4 ve B.1.5 kısmi uygulama | Kullanıcının beş ekran görüntüsünde Magnetostatic XY, mm, SG_Maxwell_Manual, Dsi=2521mm, Dso=2951mm, gap=5mm, Qs=180, Np=24; tasarım adı Maxwell2DDesign1 | Tasarım adını düzelt ve Dro, Rs_i, Rs_o, Rr_o ifadelerini gir |

Her adımda neyi, neden ve nasıl yaptığımız, elde edilen gerçek çıktı ve rapora aktarılacak içerik açıklanır. Yeni çalışma dosyaları ve sonuçlar bu kol altında tutulur. [Sonuç kayıtları](Results/README.md).

## Eşzamanlı GitHub çalışması

Manual oturumu yalnız bu klasöre rutin yazma yapar; Imported dosyaları salt okunur referanstır. Ortak rapor ve plan yalnız ana aşama/ortak karar değişiminde güncellenir. Her commit öncesi güncel main ve ilgili dosyalar okunur, force push yapılmaz. Çakışmada güncel sürümle birleştir veya kullanıcıya bildir. Ayrıntılı zorunlu protokol: [PROJECT_GUIDELINES.md](../../PROJECT_GUIDELINES.md#7-aralık-2026--eşzamanlı-çalışma-ve-güvenli-commit-protokolü).

## B.1 eğitim notları

[Program parametreleri ve boş proje kurulumu](B01_Program_Parametreleri.md). Eğitim adımları hazır; kullanıcı ekran görüntüsüyle gerçek uygulama doğrulanmadan B.1 tamamlandı sayılmaz.

### B.1.5 ikinci ekran kontrolü (8 Aralık)

Tasarım adı SG_Magnetostatic doğrulandı. Dokuz değişken tanımlı; ilk beş ve Rs_i doğru, Dro=2.511mm, Rs_o=1.4755mm ve Rr_o=0.0012555mm hatalı. Bağımlı ifadelerde ayrı Unit alanına mm verilmemeli; Rs_i satırı örnek alınmalı. Bu sorun aşağıdaki üçüncü ekran kontrolünde giderildi. Bundan sonra her yeni parametrenin İngilizce açılımı, Türkçe anlamı, fiziksel önemi ve kullanılacağı geometri açıklanacak. İkinci ekran kontrolünde B.2 henüz başlamamıştı.

### B.1.5 üçüncü ekran kontrolü ve B.2.1 geçişi (8 Aralık)

SG_Maxwell_Manual / SG_Magnetostatic ve dokuz değişkenin tamamı ekran görüntüsünden doğrulandı. Bağımlı değişkenlerin Unit sütunları boş; Dro=2511mm, Rs_i=1260.5mm, Rs_o=1475.5mm, Rr_o=1255.5mm. Açıklama sütunları da doldurulmuş. B.1 başlangıç parametre grubu tamamlandı. [B.2.1 stator halkası eğitim notu](B02_Geometri.md) hazır; gerçek çizim henüz doğrulanmadı.

### B.2.1 — Dış daire doğrulaması

Kullanıcı ekran görüntülerinden Stator_Core sheet nesnesi, Global koordinat sistemi, merkez (0,0,0) mm, Z ekseni, Radius=Rs_o ve Evaluated Value=1475.5mm, Number of Segments=0, CreateCircle ve CoverLines işlemleri doğrulandı. Fit All sonrasında ölçek binlerce mm mertebesinde. Dış daire tamamlandı; Stator_Bore ve Subtract henüz doğrulanmadı. Native AEDT arşivlenmedi.

### B.2.1 halka kontrolü ve B.2.2 geçişi

8 Aralık ekran görüntülerinde Blank Parts=Stator_Core, Tool Parts=Stator_Bore, Clone tool objects kapalı. Subtract sonrası tek halka Stator_Core sheet ve Subtract geçmişi görünüyor. B.2.1 görsel olarak tamamlandı. İç dairenin sayısal CreateCircle kaydı ve gerçek alan ölçümü ayrıca gösterilmedi; native AEDT henüz arşivlenmedi. Yeni aşama B.2.2: ilk açık dikdörtgen oluk kesicisini oluştur. [Geometri notları](B02_Geometri.md).

### B.2.2 — İlk oluk kesicisi doğrulaması

Kullanıcının CreateRectangle ekranında Global koordinat sistemi, Position=(-slot_w/2, Rs_i-slot_overlap, 0mm), Axis=Z, XSize=slot_w (18mm), YSize=slot_h+slot_overlap (106mm) doğrulandı. Başlangıç X=-9mm, Y=1259.5mm. Nominal taban Y=1365.5mm ve merkez hattındaki boyunduruk 110mm. Nesne adı ve nihai kayıt dosyası bu ekranda bağımsız doğrulanmadı. slot_angle değişkeni de bu ekranda gösterilmedi. Sıradaki işlem yalnız Slot_Cutter nesnesini seçerek Edit > Duplicate > Around Axis: Global Z, 2deg, Total Number=180 (orijinal dahil), Attach to Original Object kapalı. Alanlar kabul ediyorsa slot_angle ve Qs ifadeleri kullanılır; kabul etmiyorsa 2deg/180 sayısal girilir ve ileride çoğaltma parametresi ayrıca güncellenir. Çoğaltma ve Subtract henüz yapılmış kabul edilmedi. [ANSYS Maxwell Duplicate Around Axis](https://ansyshelp.ansys.com/public/views/secured/electronics/v251/en/Subsystems/Maxwell/Content/Modeler/DuplicatingObjectsAroundanAxis.htm).

### B.2.2 — Çevresel çoğaltma kontrolü

Kullanıcının Duplicate Around Axis ekranında Z ekseni, 2 deg, Total Number=180 ve Attach To Original Object kapalı. Sonraki görünümde çevre boyunca kesici kopyaları görülüyor. Sayısal nesne sayısı henüz ayrı kontrol edilmedi. Measure Data ilk Slot_Cutter için Area=1908 mm², Volume=0 mm³, 1 sheet, 1 face, 4 edge gösteriyor. Analitik kesici alanı 18×106=1908 mm²; doğrulandı. Çoğaltma sayısal 2° ve 180 ile yapılmış; Qs değişirse çoğaltma ayarı ayrıca güncellenmeli. Sıradaki adım: Object seçim modunda tüm nesneleri seç, 181 nesne beklendiğini kontrol et. Modeler > Boolean > Subtract; Blank Parts yalnız Stator_Core, Tool Parts 180 kesici, Clone tool objects kapalı. Sonuç tek oluklu stator sheet olmalı. Subtract ve native AEDT henüz doğrulanmadı.

Beklenen analitik alan kontrolü: oluksuz halka 1848010.46 mm²; tek oluğun çıkarılan alanı düz taban ve paralel yan duvarlar için yaklaşık 1890.1928 mm² (105×18 mm² ve iç daire eğriliğinden gelen 0.1928 mm²). 180 oluk sonrası beklenen stator alanı 1507775.76 mm². 1 mm kesici taşmasının stator boşluğunda kalan kısmı demir alanından çıkarılmaz. Bu değer gerçek Maxwell ölçümü değildir.

### B.2.2.4 — Stator geometrisi doğrulaması (8 Aralık ekran görüntüsü)

PASS: Maxwell Measure Data alanı 1507775.762 mm², analitik referans 1507775.761766632 mm². Mutlak fark 0.000233368 mm², bağıl fark yaklaşık 1.5478e-8 %. Gösterilen 0.001 mm² hassasiyetinde eşleşir. Volume=0 mm³, Lumps=1, Sheets=1, Faces=1, Loops=2, Edges=721, CoEdges=721, Vertices=720. Her açık oluk üç düz kenar ve iki ağız/iki taban köşesi, oluklar arasında bir iç daire yayı; 180×4=720 köşe, 180×4+1=721 kenar (tek dış çember). Sonuç tek Stator_Core sheet ve iki Subtract geçmişi. Malzeme hâlâ vacuum; bu yalnız geometrik doğrulamadır. Native AEDT arşivlenmedi; ekran görüntüsünde kaydedilmemiş değişiklik işareti var. Ctrl+S yapılmalı.

Sıradaki adım: B.2.3.1 Rotor_Yoke halkası. pole_h=197mm, ryoke_h=105mm, Rry_o=Rr_o-pole_h, Rry_i=Rry_o-ryoke_h. [Geometri ders notları](B02_Geometri.md).

### B.2.3.1 — Rotor boyunduruğu doğrulaması (9 Aralık)

PASS: kullanıcı değişken ekranında pole_h=197mm, ryoke_h=105mm, Rry_o=1058.5mm, Rry_i=953.5mm ve slot_angle=2deg doğru. Measure Data Rotor_Yoke=663692.864 mm²; analitik pi*(1058.5²−953.5²)=663692.86399738 mm². Volume=0, Lumps=1, Sheets=1, Faces=1, Loops=2, Edges=2, CoEdges=2. Stator_Core korunmuş. Native AEDT depoda yok; yıldız işareti nedeniyle Ctrl+S önerildi.

Sıradaki adım: B.2.3.2 Pole_Core, +Y referansı, parametrik dikdörtgen ve boyunduruğu koruyarak Subtract. [Geometri ders notları](B02_Geometri.md).

### B.2.3.2 — Kutup gövdesi doğrulaması (9 Aralık)

PASS: ekran görüntülerinde pole_core_w=171.5mm, pole_shoe_h=39.4mm, pole_core_h=157.6mm, pole_core_top=1216.1mm ve pole_root_overlap=5mm. Rotor_Yoke alanı 663692.864 mm² olarak korunmuş. Pole_Core ölçümü 27227.15524 mm²; analitik 27227.155240627 mm². Tek sheet, tek face, tek loop, 4 edge, 4 vertex. Kutup kökü kırpması geometrik olarak doğrulandı. Malzemeler vacuum, native AEDT henüz arşivlenmedi.

Sıradaki adım: B.2.3.3 Equation Based Curve ile pabuç profili, henüz geometri oluşturulmadı. [Geometri notları](B02_Geometri.md).

### B.2.3.3 — Equation Based Curve ilk deneme (9 Aralık)

Kullanıcı ekranında pole_pitch_ref=330mm, pole_cover=0.75, pole_half_arc=123.75mm doğru. Equation Based Curve penceresinde 'You need to input an equation' hatası görülüyor; modal pencere diğer alanları kapattığı için kesin neden bilinmiyor. Önceki PI yazımı Maxwell dokümantasyonundaki küçük harfli pi ile değiştirilecek. X/Y ifadeleri ayrı alanlara, Z(_t)=0, Start_t=-1, End_t=1, Points=33 girilecek; gerekirse ... Edit Equation ile onaylanacak. Hata devam ederse yalnız sayısal eşdeğer ifadeler ile teşhis yapılacak. 2026 R1 yardımında birim dönüşümü uyarısı olduğundan merkez (0,1255.5) mm ve uçlar (±122.270641,1241.427565) mm ölçülmeden eğri kabul edilmeyecek. Sayısal test parametrik model yerine kalıcı çözüm değildir. Profil henüz oluşmadı. Kaynaklar: https://ansyshelp.ansys.com/public/Views/Secured/Electronics/v242/en/Subsystems/Maxwell/Content/DefininganExpression.htm ve https://ansyshelp.ansys.com/public/views/secured/electronics/v261/en/subsystems/Maxwell/Content/Modeler/DrawinganEquationBasedCurve.htm .

### B.2.3.3 — Eğri görsel kontrolü (9 Aralık)

Z(_t)=0 girildiğinde hata kalktı (kullanıcı bildirimi). EquationCurve Lines altında görsel olarak oluştu. Koordinat ölçümü, kapatma polyline, Unite ve Cover Lines bekliyor. [Geometri notları](B02_Geometri.md). Native AEDT arşivlenmedi.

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

Sıradaki adım: B.2.3.4 Rotor_Pole Unite, 24 kutup çevresel çoğaltma. [Geometri ders notları](B02_Geometri.md).

### B.2.3.4 — Rotor kutbu ve çevresel çoğaltma kontrolü (9 Aralık)

Kullanıcı ekranlarında Rotor_Pole alanı 35922.28608 mm² (referans 35922.286078 mm²), Volume=0, Lumps=1, Sheets=1, Faces=1, Loops=1, Edges=39, CoEdges=39, Vertices=39. Unite başarılı. pole_angle=360deg/Np=15deg doğru. Fit All ekranında tam çevresel kutup dizilimi ve DuplicateAroundAxis geçmişi görülüyor; 24 kutup hedefiyle görsel olarak uyumlu. Duplicate ayar penceresi ve toplam 26 nesne sayısı ayrıca ölçülmedi. B.2.3 demir geometrisi görsel/örnek alan kontrolü tamamlandı; tüm kopyaların alanı, min. hava aralığı, örtüşme ve model validation daha sonra kontrol edilecek. Malzemeler vacuum. Native AEDT arşivlenmedi; Ctrl+S gerekli.

Sıradaki adım: B.2.4 Field_Coil_L ve Field_Coil_R, 34×130 mm; [geometri ders notları](B02_Geometri.md).

### B.2.4.1 — İlk rotor sargı çifti doğrulaması (9 Aralık 2026)

Kullanıcı ekran görüntülerinde field_turns=103, field_coil_w=34mm, field_coil_h=130mm, field_ins=2.5mm, field_support=9.5mm, field_coil_y0=1068mm, field_coil_x=88.25mm doğrulandı. Measure Data: Field_Coil_L ve Field_Coil_R ayrı ayrı 4420 mm², Volume=0 mm³, Lumps=1, Sheets=1, Faces=1, Loops=1, Edges=4, CoEdges=4, Vertices=4. Alan referansı 34×130=4420 mm² ile eşleşir. İlk çift görsel olarak +Y kutbunun iki yanında, demirden ayrı. Açıklıklar sayısal mesafe ölçümüyle ayrıca doğrulanmadı. 103 sarım yalnız tasarım değişkenidir; excitation henüz atanmadı. Malzemeler vacuum. Native AEDT arşivlenmedi.

### B.2.4.2 — Rotor sargılarının çevresel çoğaltılması

Yalnız Field_Coil_L ve Field_Coil_R birlikte seçilir. Edit > Duplicate > Around Axis: Z, 15deg, Total Number=24 (orijinal dahil), Attach To Original Object kapalı. İki nesne birlikte çoğaltıldığı için toplam 48 ayrı eşdeğer sargı kesiti oluşması beklenir; 48 değeri Total Number alanına girilmez. Toplam eşdeğer sargı alanı 48×4420=212160 mm²; bu saf bakır alanı değildir. Beklenen model envanteri 1 stator + 1 rotor boyunduruğu + 24 kutup + 48 sargı bölgesi = 74 sheet nesnesi. Fit All ve Object seçim modunda Ctrl+A ile toplam nesne sayısı kontrol edilir; seçimi kaldırıp Ctrl+S yapılır. Örnek kopya alanı 4420 mm² olmalı. Çoğaltma henüz doğrulanmadı. B.3 aşamasında ilk +Y kutbu için örnek N yönü sol +Z, sağ −Z; sonraki kutupta terslenir. Tüm bölgeler için net eksenel amper-sarım toplamı sıfır olmalı. Akım yönleri ve gerçek excitation ayrı aşamada doğrulanacak. Sonraki B.2.5 stator çift katmanlı sargıları.

### B.2.4.2 — Rotor sargıları adet doğrulaması (9 Aralık 2026)

Ekran görüntüsünde durum çubuğu '74 objects are selected' gösteriyor. Tam çevresel geometri ve Rotor_Pole_23 görünümüyle birlikte beklenen 1 stator + 1 boyunduruk + 24 kutup + 48 sargı bölgesi envanteriyle uyumlu. Toplam nesne adedi PASS; her kopyanın alanı ve örtüşmesizliği ayrı ayrı ölçülmedi. B.2.4 geometrik aşaması tamamlandı. Native AEDT arşivlenmedi; proje yıldız işareti nedeniyle Ctrl+S önerildi. Excitation ve malzeme henüz atanmadı.

### B.2.5.1 — İlk stator sargı çifti doğrulaması (9 Aralık 2026)

Kullanıcı ekranlarında stator_turns=8, coil_pitch=7, parallel_paths=2, stator_coil_w=11.76mm, stator_coil_h=30.24mm, stator_bottom_clear=2.9mm, stator_layer_gap=8.8mm, stator_deep_y=1332.36mm, stator_bore_y=1293.32mm doğru. Measure Data: Stator_Coil_Deep ve Stator_Coil_Bore ayrı ayrı 355.6224 mm² (11.76×30.24), Volume=0, Lumps=1, Sheets=1, Faces=1, Loops=1, Edges=4, CoEdges=4, Vertices=4. İlk çift +Y referans oluğunda görsel olarak doğru konumda; gerçek kenar mesafeleri ve örtüşmesizlik ayrıca ölçülmedi. Sarım sayısı/bağlantılar henüz excitation olarak atanmadı; malzeme vacuum. Native AEDT arşivlenmedi.

### B.2.5.2 — Stator sargılarının çevresel çoğaltılması

Yalnız Stator_Coil_Deep ve Stator_Coil_Bore seç; Edit > Duplicate > Around Axis, Global Z, Angle=2deg, Total Number=180 (orijinal dahil), Attach To Original Object kapalı. İki nesne birlikte çoğaltılarak 360 ayrı sargı bölgesi elde edilir. Fit All, Object seçim modu, Ctrl+A: beklenen toplam 74+360=434 nesne. Stator sargı bölgeleri toplam alanı 360×355.6224=128024.064 mm²; gerçek çıplak bakır kesitlerinin toplamı 360×240=86400 mm². Bu toplamlar eksenel uç bağlantılarını veya hacmi içermez. Bir örnek kopyanın alanı ve yakın görünümde oluk yerleşimi kontrol edilir, seçim kaldırılır, Ctrl+S. Henüz çoğaltma doğrulanmadı. Sonraki B.3 aşamasında model derinliği, uygun B-H malzemeleri, sargı uyartımı, çözüm bölgesi ve sınırlar tanımlanacak. İlk boşta magnetostatik analizde stator akımı sıfır; tam faz bağlantı haritası transient/ yük analizi öncesinde doğrulanacak. Geometrik doğrulama elektromanyetik doğrulama değildir.

### B.2.5.2 — Tam aktif geometri envanter doğrulaması (9 Aralık 2026)

Ekranda '434 objects are selected'. Beklenen 1 stator, 1 rotor boyunduruğu, 24 kutup, 48 rotor ve 360 stator sargı bölgesi envanteriyle uyumlu; B.2 aktif geometri görsel/adet/örnek alan kontrolleri tamamlandı. Tüm kopyalar için örtüşme ve min. aralık kontrolü, Maxwell Validation, native AEDT arşivleme henüz yapılmadı. Malzemeler vacuum, yıldız işareti nedeniyle Ctrl+S önerildi. Sonraki [B.3 malzeme ve sınır koşulları](B03_Malzeme_ve_Sinir_Kosullari.md).

### Native geometri sürümü — 9 Aralık 2026

Kullanıcı 6 DWG ve SG_Maxwell_Manual.aedt dosyasını depo dışında yedekledi; git pull --ff-only başarılı oldu. [790103a](https://github.com/uqurkeles/Synchronous-Generator-Design/commit/790103aa4e51374632ec423c2d1040309c1e1461) ile yedi dosya main'e gönderildi; kullanıcı git status -sb çıktısı temiz. GitHub dizininde [SG_Maxwell_Manual.aedt](SG_Maxwell_Manual.aedt) 2201658 byte olarak ayrıca doğrulandı. Bu sürüm nominal aktif geometrinin arşividir; AEDT yeniden açılışı veya solver doğrulaması burada yapılmadı. Native AEDT/DWG dosyalarının sahibi kullanıcıdır; sohbetler bunların üzerine yazmayacak. Sonraki kilometre taşlarında kaydet/kapat, yalnız ilgili native dosyaları stage ve commit et, uzak değişiklik varsa fetch ve kontrollü entegrasyon, ardından push. Force push ve git add . kullanılmaz. Eski kayıtlardaki 'native AEDT arşivlenmedi' ifadeleri tarihsel durumdur. B.3.1 malzeme verisi zaten yerel depoya alınmıştır.

9 Aralık: SG_Stator_Steel ataması ekranla doğrulandı. Sıradaki: SG_Pole_Steel klonlama ve 24 kutba atama. [B.3 ders notları](B03_Malzeme_ve_Sinir_Kosullari.md).

9 Aralık: SG_Pole_Steel doğrulama yeşil tik; sıradaki SG_Rotor_Cast_Steel. [B.3 ders notları](B03_Malzeme_ve_Sinir_Kosullari.md).

- [x] B.3.1.4 408 copper sargı nesnesi ekranla doğrulandı.

9 Aralık: Rotor_Yoke dökme çelik ataması ve 408 copper nesnesi doğrulandı. Eşdeğer sargı ve gerçek bakır kesiti ayrımı B.3 notlarına eklendi. Ayrı malzeme doğrulaması/solver kontrolü açık.

- [x] B.3.2 Model Depth=372.857143 mm gir ve doğrula; [gerekçe](B03_Malzeme_ve_Sinir_Kosullari.md#b32--model-depth-eksenel-model-derinliği).

- [ ] B.3.3 İlk +Y kutbunda ±5848.49038 A kesit akımını doğrula; sonra 48 rotor bölgesini N–S dizilimiyle tamamla.

- [x] B.3.3.1 İlk iki parametrik rotor akım kaynağı ekranla doğrulandı.
- [x] B.3.3.2 48 kaynak ismi ve işaret isim dizilimi ekranla doğrulandı (özellikler ayrıca kontrol edilecek).

- [x] B.3.4 Region ve Outer_Balloon oluşturuldu; sayısal offset ve kenar ataması ayrıca kontrol edilecek.

- [x] B.3.5 Yerel mesh, Setup_NoLoad ve Validation Check 7/7 PASS.

- [x] B.4.1.1 İlk çözüm ve global yakınsama (cast steel B-H uyarısı açık).
- [ ] B.4.1.2 Mag_B, Rotor_Yoke Mag_H, kutup polaritesi ve hava aralığı Br: [analiz notları](B04_Analiz.md).

- [x] B.4.1.2.1 İlk Mag_B ve Rotor_Yoke Mag_H grafikleri alındı.
- [ ] B.4.1.2.2 Boyunduruk H>5000 A/m bölgesini ve maksimum konumunu doğrula; sonra malzeme duyarlılığı ve Br.

- [x] B.4.1.2.2 H yoğunlaşması kutup kökü köşelerinde görsel olarak tespit edildi; maksimum koordinatı/alan oranı ve malzeme duyarlılığı açık.
- [ ] B.4.1.2.3 Flux_Lines / B_Vector ve ardından signed Br dağılımı.

- [x] Flux_Lines_NoLoad grafiği ekranla doğrulandı, Az max 0.122 Wb/m.
- [ ] B_Vector ile N/S polaritesi, ardından signed Br.

- [x] B.4.1.4 Airgap Br CSV analyzed: B1=1.033249 T, estimated no-load LL fundamental=7106.35 V; FEMM baseline difference -0.2281%.
- [x] OCC sweep 0–80 A and baseline analyzed; 6.3 kV no-load target interpolated at 47.59 A; material/mesh sensitivity remains open.

- [x] 9 Aralık kapanışı: magnetostatik OCC tamamlandı; transient ve optimizasyon ertelendi. Native AEDT ve ham CSV kullanıcı tarafından arşivlenecek.
