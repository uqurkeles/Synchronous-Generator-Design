# B.3 — Malzeme ve sınır koşulları

## B.3.1 — Manyetik malzemeler, ilk stator malzemesi

Referans: [B–H verileri](../../Analytical_Design/bh_approximate.json), [FEMM üreticisi](../../AutoCAD/generate_geometry.cjs). Boduroğlu Şekil 98 yaklaşık okumalarıdır, üretici ölçümü değildir. FEMM referansında StatorSteel ve PoleSteel aynı lamination eğrisini, RotorSteel cast_steel eğrisini kullanır. Stator istif faktörü 0.91, kutup 0.96 (önceki FEMM modelinin kabulleri). 390 mm brüt boy, 330 mm kanalsız paket ve 372.857 mm fiktif boy ayrı kavramlardır; model derinliği daha sonra kararlaştırılmalı. İstif faktörünü eksenel kanal payıyla çift sayma.

| Bölge | Maxwell malzeme adı | Referans |
|---|---|---|
| Stator_Core | SG_Stator_Steel | lamination, SF=0.91 |
| Rotor_Pole* | SG_Pole_Steel | lamination, SF=0.96 |
| Rotor_Yoke | SG_Rotor_Cast_Steel | cast_steel, solid |
| Field_Coil*, Stator_Coil* | copper | eşdeğer stranded bölge; gerçek bakır doluluğu/kayıplar ayrı |

B=mu0 H hava için; demirde nonlinear B-H. H=1000 A/m için hava 0.0012566 T, sac 1.3407 T, dökme çelik 1.2 T. Kaynaktaki H A/cm, Maxwell A/m için 100 ile çarpılır; veri sırası H,B.

### Sayısal uyumluluk

ANSYS 2026 R1 Normal B-H eğrisi her aralıkta dB/dH >= mu0 ve artan B ister. Ham sac son aralığı 2.075 T @40000 A/m -> 2.1 T @60000 A/m; eğim 1.25e-6 H/m, mu0=1.256637e-6 değerinin çok az altında. Manual model için yalnız son B değeri 2.1002 T olarak yükseltildi (delta=0.0002 T, yaklaşık %0.00952); yeni eğim 1.26e-6 H/m. Tüm aralıklar sayısal kontrol edildi. Bu yuvarlama uyarlaması üretici verisi değildir ve orijinal ortak JSON değiştirilmedi. [Ham sac](Materials/lamination_original.tab), [Maxwell uyumlu aday](Materials/lamination_maxwell.tab). Dökme çelik eğrisinin son eğimi 6e-5 H/m, 2*mu0 üzerinde; ileride extrapolasyon uyarısı ve H aralığı ayrıca değerlendirilecek, doğrulanmamış uzatma yapılmadı.

### İlk uygulama

Ctrl+S; Select by Name veya ağaçtan yalnız Stator_Core seç. Modeler > Assign Material > Add Material. Name=SG_Stator_Steel, Cartesian, Relative Permeability Type=Nonlinear, BH Curve. Normal, All, H=A_per_meter, B=tesla. Import Dataset ile Materials/lamination_maxwell.tab dosyasını dene; başlık satırı H ve B, 28 veri noktası, ilk (0,0), son (60000,2.1002). Gerekirse Swap X-Y Data. Import gerçek AEDT arayüzünde henüz test edilmedi; doğru tablo ve grafiği kontrol et. Composition=Lamination, Stacking Factor=0.91, Stacking Direction=V(3) (Z), önceki FEMM kabulünü taşır. Magnetostatic ön modelde Bulk Conductivity=0 S/m geçici kabul (FEMM ile uyumlu), gerçek elektriksel iletkenlik ve demir kaybı katsayıları sonraki transient kayıp modelinde doğrulanmalıdır. Hc=0, core loss tanımı yok. Validate Material ardından OK; yalnız stator atanacak. Stacking faktörü <1 ise Maxwell grafiği sac ve izolasyonun ortalama B değeridir. Diğer malzemeler henüz tanımlanmadı.

Kaynaklar: [Adding New Materials](https://ansyshelp.ansys.com/public/views/secured/electronics/v261/en/subsystems/maxwell/content/maxwell/AddingNewMaterials.htm), [Normal B-H](https://ansyshelp.ansys.com/public/views/secured/electronics/v261/en/subsystems/Maxwell/Content/Maxwell/SpecifyingBHCurvesforNonlinearRelativePermeability.htm), [Lamination Modeling](https://ansyshelp.ansys.com/public/views/secured/electronics/v261/en/subsystems/maxwell/content/Maxwell/LaminationModeling.htm), [Stacking Direction](https://ansyshelp.ansys.com/public/views/secured/electronics/v261/en/subsystems/Maxwell/Content/Maxwell/StackingDirection.htm).

Durum: eğitim ve aday veri hazır, Maxwell malzeme girişi/atanması henüz doğrulanmadı.

### B.3.1.1 — Stator malzemesi giriş kontrolü (9 Aralık 2026)

Kullanıcı ekranlarında BH Curve tablosunun görünen ilk on noktası lamination_maxwell.tab ile eşleşiyor (0,0 ile 800 A/m,1.26 T arası), Normal, All, H=A_per_meter, B=tesla. Grafik 180000 A/m'ye kadar uzanıyor; son iki kaynak noktası eğimi 1.26e-6 H/m ile doğrusal uzantı B(180000)=2.2514 T, görünen grafik ile uyumlu. ANSYS son iki noktadan ekstrapolasyon yapar; son tablo satırı (60000,2.1002) kullanıcı ekranında henüz görülmedi. Relative Permeability Nonlinear, Composition Lamination, Stacking Factor 0.91, Stacking Direction V(3), Bulk Conductivity 0, Coercivity Magnitude 0. Malzeme adı hâlâ Material1. Sıradaki: SG_Stator_Steel olarak adlandır, Validate Material, OK, Assign Material seçiminde onayla, Stator_Core Material alanını kontrol et. Henüz atama ve validation sonucu doğrulanmadı. Native geometri 790103a ile arşivli; kullanıcı AEDT sahibidir, bu commit yalnız not değiştirir. Kaynak: https://ansyshelp.ansys.com/public/Views/Secured/Electronics/v261/en/Subsystems/Maxwell/Content/Maxwell/SpecifyingBHCurvesforNonlinearRelativePermeability.htm

### B.3.1.1 — Stator malzemesi atama doğrulaması (9 Aralık 2026)

Kullanıcı ekranında SG_Stator_Steel malzeme grubu altında Stator_Core görülüyor; Properties Material=SG_Stator_Steel, Solve Inside işaretli, Orientation=Global. Atama PASS. Önceki ekranlarda nonlinear B-H, Normal, H A/m, B T, Lamination, SF=0.91, V(3), conductivity=0 ve Hc=0 doğrulanmıştı. Validate Material sonucunun ayrı ekranı ve son B-H tablo satırı görülmedi; FEM çözümü henüz yapılmadı. Native AEDT değişiklikleri kullanıcıda, kaydetme ve yeni checkpoint push henüz doğrulanmadı.

### B.3.1.2 — Rotor kutup sacı

Aynı referans sac B-H eğrisi kullanılacak; rotor kutbu istif faktörü 0.96, stator 0.91 (ön tasarım/FEMM kabulleri). Brüt B=1.5 T örneğinde demir içi yaklaşık B=1.648 T ve 1.5625 T (izolasyon akısı ihmal). Object modunda Select by Name veya History Tree ile yalnız Rotor_Pole ve 23 kopyasını seç (24 nesne); Rotor_Yoke ve Stator_Core hariç. Modeler > Assign Material > Select Definition, SG_Stator_Steel seç > Clone Material(s). Kopyanın adını SG_Pole_Steel, Stacking Factor=0.96 yap; diğer ayarlar korunur: Cartesian, nonlinear normal B-H, Lamination, V(3), conductivity=0 S/m (statik model kabulü), Hc=0. Orijinal stator malzemesini düzenleme. Validate Material > OK, ardından SG_Pole_Steel seç ve ata. Model ağacında bu malzeme altında 24 kutup ve stator altında ayrı SG_Stator_Steel kontrol edilecek. Henüz kutup ataması doğrulanmadı. Kaynaklar: https://ansyshelp.ansys.com/public/Views/Secured/Electronics/v261/en/Subsystems/Maxwell/Content/Materials/CopyingMaterials.htm ve https://ansyshelp.ansys.com/public/views/secured/electronics/v261/en/subsystems/Maxwell/Content/Modeler/SelectingObjectsbyName.htm .

### B.3.1.2 — Rotor kutup malzemesi kontrolü (9 Aralık 2026)

Ekranda SG_Pole_Steel, Cartesian, nonlinear, Lamination, SF=0.96, V(3), conductivity=0, Hc=0 ve Validate Material yeşil tik doğrulandı. Model ağacında SG_Pole_Steel altında Rotor_Pole ve görünen kopyaları (1–12) bulunuyor. Listenin devamı görülmediğinden tüm 24 atama ayrıca kontrol edilmeli. Klon B-H tablosu yeniden açılarak doğrulanmadı. Native AEDT değişikliği kullanıcıda; yeni checkpoint push bekliyor.

### B.3.1.3 — Rotor boyunduruğu dökme çelik malzemesi

Rotor referans sisteminde ana senkron alan sabittir; oluk harmonikleri ve geçici rejimler yine girdap akımı yaratabilir. Boyunduruk komşu kutuplar arasında manyetik dönüş yolu ve mekanik taşıyıcıdır. Referans FEMM/Boduroğlu modelindeki cast_steel eğrisi korunur. [cast_steel_maxwell.tab](Materials/cast_steel_maxwell.tab) 17 özgün noktanın sadece H A/cm → A/m dönüşümü ve H,B sütun sıralamasıdır. İlk (0,0), son (5000,1.56). Hiçbir B değeri değiştirilmedi, veri uydurulmadı. Minimum segment eğimi 0.00005000000000000004 H/m > mu0, son eğim 6e-5 H/m = 47.75 mu0. ANSYS 2026 R1 son eğim >2mu0 ise çözümde uyarı verir ve son iki noktadan tablo dışına ekstrapole eder. 17 nokta tavsiye edilen 20+ noktanın altındadır. Veri 5 kA/m'de bittiğinden yüksek alan doyumu doğrulanmadı; ilk magnetostatik çözümde Rotor_Yoke üzerinde Mag_H ve Mag_B, H>5000 A/m alanları, çalışma aralığı kontrol edilmeli. H=15000 A/m doğrusal uzantıda B=2.16 T, ölçüm değildir. Üretici eğrisi veya açıkça ayrı bir varsayımsal doyum duyarlılık modeli olmadan uzatma yapılmaz.

Uygulama: sadece Rotor_Yoke seç, Assign Material > Add Material, SG_Rotor_Cast_Steel, Cartesian, Relative Permeability Nonlinear, BH Curve Normal, All, H A_per_meter, B tesla; cast_steel_maxwell.tab içe aktar. Composition Solid (laminasyon değil), conductivity=0 S/m (ilk magnetostatik kabulü), coercivity magnitude=0. Validate Material > OK > malzemeyi seç ve ata. Uyarı varsa metni kaydet; hata varsa dur. Yerel AEDT dosyası korunmalı: Ctrl+S, Git Bash git fetch origin, git show origin/main:Maxwell/Manual/Materials/cast_steel_maxwell.tab > "$HOME/Desktop/cast_steel_maxwell.tab" ile yalnız veri dosyası alınabilir (pull gerekmez). Atama henüz yapılmadı.

Kaynak: https://ansyshelp.ansys.com/public/views/secured/electronics/v261/en/subsystems/Maxwell/Content/Maxwell/SpecifyingBHCurvesforNonlinearRelativePermeability.htm .

### B.3.1.4 — Eşdeğer bakır sargı bölgeleri (9 Aralık 2026)

Dökme çelik veri dosyasını masaüstüne çıkarma komutunda Git Bash HOME değişkeni SPB_Data dizinine işaret etti; hedef Desktop bulunamadı. Önceki yanıtta git fetch ve git show ile repo içindeki Maxwell/Manual/Materials/cast_steel_maxwell.tab yoluna dosya çıkarma önerildi. Dosyanın indirilmesi, Rotor_Yoke malzeme ataması ve Validate sonucu henüz kullanıcı ekranında doğrulanmadı. Eğer dosya untracked olarak oluşturulduysa sonraki pull öncesi uzak blob ile byte karşılaştırması yapılıp gerekirse depo dışına taşınmalı; AEDT dosyasına dokunulmaz.

Önkoşul: Stator_Core, 24 Rotor_Pole ve Rotor_Yoke kendi demir malzemelerine atanmış olmalı. Henüz hava Region oluşturulmadığı için vacuum grubu yalnız 48 rotor ve 360 stator sargı bölgesini içermeli. History Tree vacuum grubuna sağ tık > Select All, durum çubuğunda 408 nesne kontrolü; farklı sayı varsa dur. Modeler > Assign Material > kütüphane copper, relative permeability yaklaşık 1, tipik conductivity 5.8e7 S/m (gerçek kütüphane değeri henüz doğrulanmadı). Solve Inside korunmalı. Atama sonrası copper grubu 408 nesne, toplam 434 sheet. Eşdeğer bölgeler: rotor aktif bakır 103×34×1=3502 mm² / 4420 mm² = %79.23; stator 8×2×5×3=240 mm² / 355.6224 mm² = %67.49. Bakır ataması excitation değildir. Magnetostatic akım kaynakları daha sonra amper-sarım ve yön ile tanımlanacak; eşdeğer alanın tamamı saf bakır kabul edilerek kayıp hesaplanmayacak. Native AEDT kullanıcıya ait, değiştirilmedi. Sonraki B.3.2 model derinliği. Kaynak: https://ansyshelp.ansys.com/public/Views/Secured/Electronics/v261/en/Subsystems/Maxwell/Content/GettingStarted/SelectObjectsintheHistoryTree.htm .

### B.3.1.3–4 — Boyunduruk ve bakır ataması doğrulaması (9 Aralık 2026)

Ekranda dökme çelik B-H ilk noktaları referansla uyumlu, Normal, H A/m, B T; grafik 15000 A/m'ye kadar doğrusal uzantı gösteriyor. Rotor_Yoke Properties Material=SG_Rotor_Cast_Steel, Solve Inside aktif. Ayrı Validate sonucu, son veri satırı ve Solid ayarı görülmedi. Son ekranda copper grubunda 408 nesne seçili, Material=copper ve Solve Inside aktif; vacuum grubu kalmamış. Önceki 434 nesne envanteriyle 26 demir + 408 sargı ataması uyumlu. AEDT değişiklikleri kullanıcıda; yeni push doğrulanmadı.

#### Eşdeğer sargı alanı ve gerçek bakır alanı

Stator bobin kenarı: 8 sarım × 2 paralel tel, her çıplak tel 5×3 mm²; A_Cu=240 mm². Çizilen 11.76×30.24=355.6224 mm² zarf, tel izolasyonlarını/boşlukları içerir; 2.4 mm ana izolasyon ve katman ayırıcı dışarıda. Aktif doluluk 67.49%. Rotor: 103 aktif 34×1 mm şerit, A_Cu=3502 mm²; 34×130=4420 mm² paket zarfı, aktif doluluk 79.23%; pasif sarım varsa bu farkın tamamı izolasyon değildir. Kutup izolasyonu ve alt destek zarf dışında. Maxwell'de tüm zarfa copper atanmıştır; ayrı tel/izolasyon geometrisi yoktur. Bu, sabit toplam amper-sarım ile ortalama magnetostatik alan için homojenleştirme kabulüdür. 2D Current uyarımı toplam kesit akımıdır, tek sarım akımı değil. Örneğin 50 A rotor akımında her bobin kenarına ±5150 A toplam kesit akımı (103×50), J_model=5150/4420=1.165 A/mm², J_Cu=50/34=1.471 A/mm². Winding + turns yöntemi kullanılırsa N ikinci kez çarpılmaz. Gerçek akım henüz belirlenmedi. DC direnç/kayıplar için gerçek bakır alanı, toplam tel uzunluğu, sıcaklık, seri/paralel bağlantılar dikkate alınmalı; tüm zarfı tek solid bakır bar kabul etmek doğru değildir. İlk boşta stator akımı sıfır. Kaynak: https://ansyshelp.ansys.com/public/Views/Secured/Electronics/v261/en/Subsystems/Maxwell/Content/Maxwell/AssigningaCurrentExcitationfora2DMagnetostaticSolver.htm .
