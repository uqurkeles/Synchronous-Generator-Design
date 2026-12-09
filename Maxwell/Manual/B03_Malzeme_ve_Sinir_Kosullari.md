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
