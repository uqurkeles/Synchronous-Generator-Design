# B.4 — Magnetostatic analiz ve sonuçlar

## B.4.1 — İlk boşta alan çözümü

9 Aralık 2026: B.3.5 Validation 7/7 PASS. 360 derece, 24 kutup, 180 oluk, 435 beklenen nesne, 372.857143 mm model depth, If=56.78146 A, her rotor bobin kenarında işaretli 5848.49038 A, stator uyartımı yok. Rotor sabit. Magnetostatic denklemler curl H=J, div B=0; B-H nonlinear malzemeler. Bu çözüm gerilim zaman dalga şeklini doğrudan hesaplamaz.

Ctrl+S; Analysis > Setup_NoLoad sağ tık > Analyze. Message Manager ve Progress izle. Dökme çelik son B-H eğimi 6e-5 H/m olduğundan ekstrapolasyon uyarısı beklenebilir; uyarıyı sakla, hata varsa çözümü incele. Setup_NoLoad sağ tık > Convergence; son pass, mesh elemanları, Energy Error ve Delta Energy (%) ve hedef yakınsama durumu kaydedilecek. Max pass'e ulaşma yakınsama garantisi değildir. Mesh Statistics ayrıca kaydedilecek. Çözüm varsa Object modunda tüm model sheet'lerini seç, Maxwell 2D > Fields > Fields > B > Mag_B (veya Field Overlays sağ tık), Setup_NoLoad : LastAdaptive; T biriminde ilk dağılımı göster. Önce otomatik renk ölçeği ve tüm makine, sonra hava aralığına yakınlaştır. Mag_B büyüklüğü N/S işaretini göstermez; B_Vector veya radyal Br daha sonra. Dökme çelik Mag_H ve 5000 A/m veri sınırı, demir doyumu, mesh ve Br temel bileşeni r=1258 mm sonraki kontroller. Gerçek sonuç henüz yok. Native AEDT kullanıcıya ait, değiştirilmedi.

Kaynaklar: https://ansyshelp.ansys.com/public/views/secured/electronics/v261/en/subsystems/maxwell/content/Maxwell/AnalysisParameters.htm ; https://ansyshelp.ansys.com/public/views/secured/electronics/v261/en/Subsystems/Maxwell/Content/ReportsandPostProc/ViewingConvergenceData.htm ; https://ansyshelp.ansys.com/public/views/secured/electronics/v261/en/subsystems/maxwell/content/Maxwell/PlottingStandardFieldQuantities.htm .

### B.4.1.1 — İlk çözüm ve yakınsama (9 Aralık 2026)

Kullanıcı ekranında SOLVED, Setup_NoLoad, yeşil yakınsama işareti, 3 tamamlanan geçiş (min 3, max 10), hedef Energy Error/Delta Energy=(1,1) %. Gerçek veriler:

| Pass | Triangles | Total Energy (J) | Energy Error (%) | Delta Energy (%) |
|---:|---:|---:|---:|---:|
| 1 | 63764 | 16717 | 0.4465 | N/A |
| 2 | 84032 | 16765 | 0.26104 | 0.2845 |
| 3 | 109242 | 16793 | 0.13554 | 0.16749 |

[CSV — ekrandan aktarılmış değerler](Results/NoLoad_Convergence_Baseline.csv). Mesh ilk-son +71.32%, Energy Error yaklaşık -69.64%. Minimum pass ve iki enerji kriteri sağlandı. Bu global sayısal yakınsamadır, yerel Br ve EMK doğruluğunun kanıtı değildir.

Solver uyarısı: SG_Rotor_Cast_Steel son B-H eğimi 47.7465*mu0, 2*mu0 üstünde; non-physical solution riski. 4000 A/m 1.50 T ve 5000 A/m 1.56 T arasındaki eğim 6e-5 H/m. Maxwell son iki noktadan ekstrapole eder; uyarı yalnız başına işletim noktasının 5000 A/m aştığını göstermez. Kaynak: https://ansyshelp.ansys.com/public/Views/Secured/Electronics/v261/en/Subsystems/Maxwell/Content/Maxwell/SpecifyingBHCurvesforNonlinearRelativePermeability.htm . Baseline B-H korunur. Rotor_Yoke üzerinde ayrı Mag_H ve maksimum H kontrolü yapılacak; 5000 A/m üstündeki alanın büyüklüğü ve dağılımı incelenecek. Gerekirse doğrulanmış malzeme eğrisi veya açıkça varsayımsal doyum duyarlılığı ayrı modelde değerlendirilecek. Uyarıyı kaldırmak amacıyla ölçülmemiş B-H noktaları gerçek veri gibi eklenmez.

### B.4.1.2 — İlk alan haritaları

Kullanıcı Create Field Plot ekranı: B_NoLoad_Magnitude, Setup_NoLoad : LastAdaptive, Mag_B seçili. In Volume listesinde tüm model nesneleri (Region dahil) hedeflenmeli; Plot on edge only ve Streamline kapalı. Done ile alan haritası oluştur, renk skalası ve tüm makine görünür ekranı kaydet; üst kutup/oluk detayına zoom. Ardından Rotor_Yoke seçip Fields > H > Mag_H, Name=H_Rotor_Yoke_NoLoad, LastAdaptive, yalnız Rotor_Yoke. Otomatik skala ve max değeri kaydet; gerekirse Fields Calculator üzerinden bölge maksimumu. Mag_B mutlak büyüklük, kutup polaritesi için B_Vector veya signed Br gerekli. Sıradaki Br orta hat örneklemesi (r=1258 mm), temel harmonik ve karşılaştırma. Alan haritaları henüz tamamlanmadı. Native AEDT ve çözüm dosyaları kullanıcıda; değiştirilmedi. Kaynak: https://ansyshelp.ansys.com/public/views/secured/electronics/v261/en/subsystems/maxwell/content/Maxwell/PlottingStandardFieldQuantities.htm .

### B.4.1.2.1 — İlk alan grafikleri ve boyunduruk malzeme sınırı (9 Aralık 2026)

Kullanıcı ekranlarından: B_NoLoad_Magnitude, Setup_NoLoad : LastAdaptive, Mag_B, AllObjects ve Region seçimleri görünür, global plot max=2123.267 mT=2.123267 T. H_Rotor_Yoke_NoLoad grafiğinde max=13845.473 A/m, renk aralığı 0–14000 A/m, Surface Smoothing işaretli görünmüyor. Boyunduruğun çoğu koyu mavi; yüksek H bölgesinin konumu ve alan oranı bu genel görünümden belirlenemez. Max değer, 5000 A/m son özgün veri noktasının 2.7691 katı. Önceki doğrusal uzantı varsayımı B=1.56+6e-5*(H-5000) ile bu H için 2.09072838 T; bu hesap fiziksel ölçüm veya aynı noktada doğrudan FEM B çıktısı değildir. Global 2.123267 T maksimumunun konumu henüz bilinmiyor. Mag_B işaretsiz olduğu için N/S polaritesi henüz doğrulanmadı.

Karar: baseline çözüm ve özgün B-H korunur; bu aşamada malzeme değiştirilmez. Önce H plot için Field Overlays > Modify Plots > H folder > Scale > Use Limits, Linear, 0–5000 A/m (üst sınırı aşan değerler en üst renkte gösterilir, çözüm değişmez). Kutup kökü/boyunduruk birleşimlerine zoom; H maksimumunun konumu Fields > Calculator, Quantity H > Mag, Geometry Surface (Rotor_Yoke; XY sheet), Scalar Max/Value > Eval; tekrar Max/Position > Eval. 2D arayüzünde geometri seçeneği farklı görünürse ekran kontrolü gerekir. Gerçek H max ve konum, smoothing/arayüz ve köşe hassasiyeti, yüksek H alanının yayılımı kontrol edilecek. Sonra ayrı yoke Mag_B, gerekirse yerel mesh duyarlılığı ve doğrulanmış B-H veya ayrı varsayımsal doyum modeli karşılaştırması. Veri sınırı aşımı fiziksel doğrulama engelidir fakat global yakınsama geçerliliğini tek başına iptal etmez. AEDT değiştirilmedi. Kaynaklar: https://ansyshelp.ansys.com/public/Views/Secured/Electronics/v261/en/Subsystems/Maxwell/Content/Maxwell/SpecifyingBHCurvesforNonlinearRelativePermeability.htm ; https://ansyshelp.ansys.com/public/Views/Secured/Electronics/v261/en/Subsystems/Maxwell/Content/ReportsandPostProc/MaxCommand.htm ; https://ansyshelp.ansys.com/public/Views/Secured/Electronics/v261/en/Subsystems/Maxwell/Content/ReportsandPostProc/ModifyingtheFieldPlotScale.htm .

### B.4.1.2.2 — Kutup kökü yerel H yoğunlaşması (9 Aralık 2026)

Kullanıcının iki yakınlaştırılmış H_Rotor_Yoke_NoLoad görüntüsünde (image(20261209-150430).png ve image(20261209-150438).png) 0–14000 A/m renk skalası korunmuş, 13845.473 A/m global plot maksimumu. Yüksek H renkleri kutup kökü/boyunduruk/hava birleşimindeki iki keskin köşede yoğunlaşıyor; boyunduruğun gözlenen büyük bölümü düşük H. 5000 A/m üzerindeki alan oranı ve mutlak maksimum koordinatı ölçülmedi. Yerel tepenin fiziksel akı yoğunlaşması, malzeme arayüzü veya keskin köşe/mesh hassasiyeti payı henüz ayrıştırılmadı. Bu nedenle sadece maksimuma dayanarak boyunduruk kalınlığı artırılmaz. Orijinal geometri, B-H ve çözüm baseline korunacak. B_Vector/Flux_Lines ile akı yönü kontrolü ve r=1258 mm signed Br dağılımı sırada; ardından ayrı malzeme ve yerel mesh duyarlılığı ile etkili performans sonuçları doğrulanacak. 5000 A/m üzeri malzeme verisi eksikliği açık konu. AEDT değiştirilmedi.

### B.4.1.2.3 — Flux_Lines ekran doğrulaması (9 Aralık 2026)

Kullanıcı ekranlarında Flux_Lines_NoLoad, Setup_NoLoad : LastAdaptive, Quantity=Flux_Lines, AllObjects seçimi; oluşan grafik A [Wb/m], görüntülenen max=0.122 Wb/m. Düzenli kutup aralıklı akı konturları ve stator/rotor üzerinden dönüş yolları görülüyor. 2D XY için Bx=dAz/dy, By=-dAz/dx; sabit Az konturları B'ye teğettir. Renk N/S yönü veya B büyüklüğü değildir; dışarı uzanan sıfıra yakın konturlar büyük kaçak akıyı kanıtlamaz. B_Vector_NoLoad sırada: mevcut Flux_Lines_NoLoad sağ tık Plot Visibility kapat; Object seçimi, Ctrl+A, Maxwell 2D > Fields > Fields > B > B_Vector; LastAdaptive, AllObjects, Streamline ve Plot on edge only kapalı. Done; +Y orijinal kutup ve komşu kutup hava aralığında ok yönleri incelenecek. Gerekirse Modify Plot Attributes ile ok boyutu/yoğunluğu düzenlenecek. Sonra r=(Rs_i+Rr_o)/2=1258 mm signed Br örneklemesi. Dökme çelik uyarısı açık; AEDT değiştirilmedi. Kaynak: https://ansyshelp.ansys.com/public/Views/Secured/Electronics/v261/en/Subsystems/Maxwell/Content/Maxwell/PlottingStandardFieldQuantities.htm .

### B.4.1.2.4 — B_Vector görüntüleme (9 Aralık 2026)

Kullanıcı B_Vector_NoLoad grafiğini oluşturdu; tüm makine ve yakın görünümde oklar aşırı büyük ve üst üste, renk skalası maksimum 2123.267 mT. Bu görüntülerden N/S yönü kesin doğrulanamıyor. Maxwell 2026 R1: Field Overlays altındaki B klasörü sağ tık > Modify Attributes (alternatif Maxwell 2D > Fields > Modify Plot Attributes, B klasörü). Marker/Arrow: Type=Line, Size azalt, Map size açık, Arrow tail açık. Plots sekmesinde B_Vector_NoLoad seç, gerekirse Spacing artır; Apply. Ayarlar B klasöründeki grafiklere ortak olabilir; çözümü değiştirmez. Alternatif Map size kapalı ve Magnitude filtering Min=0.3 T (300 mT, ekrandaki birime göre), küçük alan oklarını gizler; sadece görsel eşik, fiziksel sınır değil. Önce +Y kutbu ile komşu kutuptaki radyal yönleri görsel kontrol et; sonra signed Br çember ölçümü. N/S henüz doğrulanmadı, B-H uyarısı açık. AEDT değiştirilmedi. Kaynak: https://ansyshelp.ansys.com/public/Views/Secured/Electronics/v261/en/Subsystems/Maxwell/Content/ReportsandPostProc/ModifyingVectorFieldPlotArrows.htm

### B.4.1.2.4 — B_Vector ekran kontrolü (9 Aralık 2026)

Ok boyutları düzenlenmiş; tüm makine ve üst kutupların yakın görünümünde akı yönleri okunabilir. +Y kutbu dışa ve komşu kutuplar içe yönelim ile görsel olarak uyumlu, tüm 24 kutbun işareti henüz sayısal doğrulanmadı. Global renk skalası maksimum 2123.267 mT. B-H uyarısı açık.

## B.4.1.3 — Hava aralığı radyal alan örneklemesi

r=(1260.5+1255.5)/2=1258 mm, çevre 7904.247 mm (yaklaşık). Ölçüm çemberi fiziksel nesne değildir, mevcut çözümü korumak için çizmeden önce Modeler > New Object Type > Non Model. Tools > Options > General Options > 3D Modeler > Operation > Polyline Creation > Automatically cover closed polylines kapalı; Draw > Circle, Global XY, center (0,0,0), radius=(Rs_i+Rr_o)/2, Number of Segments=0, Name=Airgap_Probe, Model=False, 1D Lines. SOLVED durumunu kontrol et; fiziksel model değişmemeli. Çizim sonrası varsayılan New Object Type=Model ve önceki auto-cover ayarını geri al. Br=Bx*cos(theta)+By*sin(theta); Mag_B yerine işaretli Br, 12 mekanik uzaysal periyot. Fields Calculator Quantity B > Vector X Form ToCylindrical > ScalarX > Add B_radial; Global CS orijini. Sonraki Fields Report Rectangular Plot, Geometry Airgap_Probe, Distance, B_radial, önerilen 3601 nokta (0.1 derece, uç noktalar dahil), CSV; 360 derece tekrar noktası FFT'de çıkarılır. Henüz çember/ifade/rapor oluşturulmadı. Kaynaklar: https://ansyshelp.ansys.com/public/Views/Secured/Electronics/v261/en/Subsystems/Maxwell/Content/Modeler/DrawingNonModelObjects.htm ; https://ansyshelp.ansys.com/public/Views/Secured/Electronics/v261/en/Subsystems/Maxwell/Content/Modeler/DrawingaCircle.htm ; https://innovationspace.ansys.com/forum/forums/topic/about-radial-electromagnetic-force/ . AEDT değiştirilmedi.

### B.4.1.3.1 — Airgap_Probe ekran kontrolü (9 Aralık 2026)

3D Modeler > **Drawing** (Operation değil) altında Automatically cover closed polylines kapalı. Airgap_Probe Lines altında, Model=False ve SOLVED korunmuş. CreateCircle radius=1258 mm, center=(0,0,0) ve axis Z henüz ayrı özellik ekranıyla doğrulanmadı. Çizim varsayılanlarını geri al. 

### B.4.1.3.2 — Radyal B ifadesi

Maxwell 2D > Fields > Calculator; stack Clear; Input Quantity B; Vector X Form > ToCylindrical, offsets X/Y/Z=0; Vector Scal? > ScalarX; Named Expressions Add, B_radial. Bu dönüşüm sonrası ScalarX radyal bileşendir (global Bx değil), işaret korunur; Mag uygulanmaz. Br=(x Bx+y By)/r. Tek scalar field ifadesi olarak kaydet, henüz Eval/integral/geometry gerekmez. Sonraki adım Fields report boyunca Distance ve B_radial. Kaynak: https://ansyshelp.ansys.com/public/views/secured/electronics/v261/en/subsystems/maxwell/content/ReportsandPostProc/XForm.htm . Henüz ifade kullanıcı ekranıyla doğrulanmadı. AEDT değiştirilmedi.

### B.4.1.3.3 — B_radial kaydı ve alan raporu (9 Aralık 2026)

Ekranda Named Expressions altında B_radial = ScalarX(ToCylindrical(<Bx,By,0>,...)) görünüyor; dönüşüm ve bileşen seçimi doğrulandı, offset değerleri görüntüde kesik, Airgap_Probe yarıçapı ayrıca teyit edilmeli. SOLVED korunuyor. Fields Calculator Done; Results sağ tık > Create Fields Report > Rectangular Plot; Solution Setup_NoLoad : LastAdaptive, Geometry Airgap_Probe, Primary Sweep Distance, Category Calculator Expressions (veya Named Expressions), Quantity B_radial, Function boş/none. Point count seçeneği mevcutsa 3601 (0.1 mekanik derece örnekleme), yoksa report dialog ekranını incele. New Report, Close; rename Br_Airgap_NoLoad; Export CSV Maxwell/Manual/Results/Br_Airgap_NoLoad.csv. Beklenen çevre 2*pi*1258=7904.247 mm, 12 uzaysal periyot ve 24 işaretli kutup bölgesi. Bu beklenen davranıştır, sonuç henüz alınmadı. CSV'de mesafe birimi, nokta sayısı, uç tekrar ve işaretler kontrol edilmeden FFT yapılmaz. Kaynaklar: https://ansyshelp.ansys.com/public/views/secured/electronics/v261/en/subsystems/Maxwell/Content/ReportsandPostProc/Creating2DReportsFromNamedExpressions.htm ; https://ansyshelp.ansys.com/public/Views/Secured/Electronics/v261/en/Subsystems/Maxwell/Content/Variables/ExportingReports.htm . AEDT değiştirilmedi.

### B.4.1.4 — Gerçek Maxwell Br CSV, FFT ve ilk EMK tahmini (9 Aralık 2026)

Kullanıcı Br_Airgap_NoLoad.csv ve rapor ekranını gönderdi. CSV 3601 satır veri, Distance [meter], B_radial []; fiziksel birim B için T (calculator etiketi boş). s=0..7.904247 m, eşit adım 0.00219562416666667 m; ilk/son Br=0.538480608998678 T. FFT için son tekrar çıkarıldı (N=3600), tek taraflı genlik 2|FFT|/N, DC ve Nyquist yarım ağırlık. 24 işaret değişimi; 12 uzaysal mekanik periyot. Br min=-1.19093560215515 T, max=1.20757927946434 T, mean=0.000321500563206411 T, RMS=0.752637585760626 T. B1=1.0332493733898773 T peak (mekanik order 12), B1 RMS=0.730617638580733 T. Temel dışı AC RMS/temel RMS=%24.73584 (uzaysal alan THD; gerilim THD değil). Elektriksel 14/16 ve 29/31 harmonikleri 15 oluk/elektriksel periyot nedeniyle oluk geçirgenlik yan bantlarıyla uyumlu. [Seçili harmonikler](Results/Br_Airgap_NoLoad_Harmonics.csv). Ham CSV kullanıcıda; bu commit yalnız türetilmiş sonuçları içerir.

Boduroğlu (41), (45) ve rapor FEM-001.4 ile ortak nominal tau_p=0.330 m, Li=0.372857143 m, wa=180*8/(3*2)=240 seri tur/kol, xi_a1=0.951436445, f=50 Hz, Y. Phi1=(2/pi)*tau_p*Li*B1=0.0809359895506478 Wb; E_phase=4.44*f*wa*xi_a1*Phi1=4102.850385 V RMS; U_LL1=sqrt(3)*E_phase=7106.345323 V RMS. 6300 V hedefe göre +12.799132%. Ölçüm yarıçapı üzerinden tam geometrik tau=pi*1.258/12=0.3293436 m kullanılırsa Phi1=0.080775007831 Wb, yaklaşık 7092.21 V; karşılaştırmada nominal 330 mm tanımı korundu. Analitik B1=0.9160083 T, FEMM baseline=1.035611628 T, Maxwell B1=1.033249373 T; Maxwell-FEMM farkı=-0.228102%. Analitik fark iki FEM modelinde de benzer; bağımsız fiziksel doğrulama değil (ortak malzeme/geometri/model varsayımları). Cast steel uyarısı, yerel mesh duyarlılığı, etkin derinlik ve gerçek faz bağlantıları açık. EMK temel harmonik tahmini; transient terminal gerilimi değil. If=56.78146 A baseline. Doğrusal orantı ile 6300 V için kaba If=50.33856 A; doygunluk nedeniyle gerçek OCC ölçümü gerekir. Sonraki adım baseline AEDT/CSV koru, ayrı If=50 A çözümü ile aynı Br raporunu çıkar, sonra OCC/mesh/malzeme duyarlılığı. Native AEDT değiştirilmedi.

### B.4.1.7 — OCC (Open Circuit Characteristic), 9 Aralık 2026

Optimetrics > Add > Parametric, OCC_Sweep: field_current 0–80 A, 10 A step, Setup_NoLoad. Save Fields And Mesh ve Copy geometrically equivalent meshes açık; continue adaptive passes seçildi. Ekran günlüğü 21:49:34–22:09:12 arası 9 varyasyonun tamamlandığını gösterdi; SG_Rotor_Cast_Steel B-H uyarısı devam etti. Results > Create Fields Report > Rectangular Plot; LastAdaptive, Airgap_Probe, 3601 points, Distance, Calculator Expressions > B_radial, Families > field_current=All, Br_Airgap_OCC.csv. Kullanıcı CSV'sinde 10 çalışma noktası (9 tarama + 56.78146 A nominal), 36010 veri satırı; eksik değer yok, her grupta 3601 örnek, 0–7.904247 m, eşit aralık ve aynı ilk/son B. Her grupta son nokta çıkarılıp N=3600 FFT uygulanmıştır; B1=2|FFT[12]|/3600. CSV'de B birim etiketi boş; fiziksel B birimi Tesla kabul edildi. Phi1=(2/pi)*0.330*0.372857143*B1; E_LL1=sqrt(3)*4.44*50*240*0.951436445*Phi1. Önceki analitik nominal kutup taksimatı ve efektif derinlik korundu.

![OCC](Figures/b04-occ.svg)

| If (A) | B1 (T, peak) | Phi1 (mWb) | E_LL1 (V RMS) |
|---:|---:|---:|---:|
| 0 | 0.000000 | 0.000 | 0.00 |
| 10 | 0.197893 | 15.501 | 1361.04 |
| 20 | 0.399601 | 31.301 | 2748.32 |
| 30 | 0.601083 | 47.084 | 4134.05 |
| 40 | 0.794395 | 62.226 | 5463.58 |
| 50 | 0.954633 | 74.778 | 6565.65 |
| 56.78146 | 1.033249 | 80.936 | 7106.35 |
| 60 | 1.059467 | 82.990 | 7286.66 |
| 70 | 1.129971 | 88.512 | 7771.56 |
| 80 | 1.177511 | 92.236 | 8098.53 |

6300 V, 40 ve 50 A arasında; doğrusal yerel interpolasyon If=40+(6300-5463.583776)/(6565.645103-5463.583776)*10=47.589562 A. Analitik 56.78146 A referansından %16.19 daha düşük. 20–30 A sekant eğimi 138.57 V/A, 40–50 A 110.21 V/A, 70–80 A 32.70 V/A: doyumla artımsal geçirgenlik ve gerilim kazancı düşüyor. 0 A sonucu sıfır, remanans/histerezis modellenmedi. 56.78146 A önceki referans çözüm ve diğer 9 noktanın mesh geçmişleri farklı olabilir; her varyasyonun yakınsama tablosu ayrıca incelenmedi. 47.59 A yeni çözüm değil, interpolasyon; 6.3 kV boşta temel hat EMK tahmini, nominal yükte uyartım değil. 80 A termik olarak doğrulanmadı. B-H ekstrapolasyon uyarısı, yerel mesh duyarlılığı ve stator gerçek faz bağlantıları açık. Bu aşama bugünkü Maxwell Manual kapanış noktası; transient, optimizasyon, ileri doğrulama ertelendi. Kullanıcı native AEDT ve ham CSV'yi kendisi kaydedip push edecek; bu commit yalnız türetilmiş sonuç ve dokümantasyon içerir.
