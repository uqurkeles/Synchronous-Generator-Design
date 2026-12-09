# Çalışma planı

- [x] Proje deposu ve Türkçe Quarto raporu
- [x] Anma akımı, aktif/reaktif güç, kutup sayısı
- [ ] A.a Faydalanma katsayısı: Şekil 1 okuması ve C seçimi (formüller ve koşullu boyut hesabı raporda)
- [x] A.b Stator silindir boşluğu: eski 330 mm kutup taksimatı ve C=4,5 ile yeniden hesap (grafik okumaları açık)
- [x] A.c Hava aralığı: 5 mm ön seçim, yükleme ve mekanik doğrulamalar açık
- [x] A.d Stator saç paketi uzunluğu: 390 mm toplam, 330 mm kanal hariç, 372,86 mm fiktif
- [x] B Magnetik ve elektriksel zorlanmalar: eski 500 A/cm ve 0,85 T ön kabulleri korundu; C/E kontrolleri açık
- [x] C Stator (ön tasarım)
  - [x] C.a Sargı yapısı ve ortalama sarım boyu: 180 oluk, 7 oluk adımı, 2,0424 m; denklem (33) ve bağlantı doğrulaması açık
  - [x] C.b Stator sargısının boyutlandırılması (ön tasarım; doğrulamalar açık)
    - [x] C.b.1 Endüklenen alternatif EMK: gerilim bağıntısı, eski sarım/faktör ile koşullu akı kontrolü
    - [x] C.b.2 Alan faktörleri ve fiktif kutup örtme faktörü: eski 0,75 ve 0,65 korundu; beta ve gerilim kontrolü koşullu
    - [x] C.b.3 Hava aralığı endüksiyonunun seçimi: koşullu gerilim ve C kontrolü
    - [x] C.b.4 Sarım sayısı ve iletken boyutları: 240 tur, 30 mm², 441,55 A/cm; bağlantı ve AC/ısıl kontrol açık
    - [x] C.b.5 Sargının yalıtılması: 17,76 × 80,58 mm hesap; 18 × 105 mm eski seçim korundu
    - [x] C.b.6 Oluk boyutlandırması ve diş endüksiyonu
    - [x] C.b.7 Bakır ağırlığı
    - [x] C.b.8 İlk hesap kontrolü
  - [x] C.c Stator saçları ve dış çap: 110 mm boyunduruk, 2951 mm dış çap
- [x] D Kutup tekerleği (elektromanyetik ön tasarım)
  - [x] D.a Kutup ayağı şekli: (85), 13,0656 mm uç aralığı
  - [x] D.b Kutup ayağı yayı: 0,75 ve 247,5 mm
  - [x] D.c Amortisör sargısı: işlev ve yerleşim, boyutlar açık
  - [x] D.d Kutbun boyutlandırılması: 247,103 mm, 380 mm, 39,4 mm, 197 mm, 171,5 mm; bobin ve mekanik doğrulama açık
  - [x] D.e Kutup tekerleği boyunduruğu: 105 mm, dış çap 2117 mm, iç çap 1907 mm; mukavemet açık
- [x] E Magnetik devre (yaklaşık malzeme modeli; doğrulama açık)
  - [x] E.a giriş, faydalı akı ve Carter faktörü: 1,206633; iki hava aralığı MMK 8494,694 A·sarım
  - [x] E.a.2 stator dişleri ve boyunduruk: yaklaşık 1890 ve 204,73 A·sarım; B–H doğrulaması açık
  - [x] E.a.2 kutup kaçak akısı: yaklaşık %19,18; geometri/FEM doğrulaması açık
  - [x] E.a.2 rotor MMK ve OCC: yaklaşık 11169 A·sarım/çift kutup, Şekil 98 yaklaşık modeli; doğrulama açık
- [x] F Direnç ve reaktanslar (analitik ön hesap; rotor/AC/FEM doğrulaması açık)
  - [x] F.a Stator omik direnci: 0,142968 Ω (20 °C), 0,173804 Ω (75 °C); AC katsayısı açık
  - [x] F.b Stator dağılma reaktansı (ön hesap)
    - [x] F.b.1 Oluk: eski 1,67708 Ω; tabakalı kontrol 1,65751 Ω; kanal ve AC doğrulaması açık
    - [x] F.b.2 Diş başı: 0,09635 Ω
    - [x] F.b.3 Bobin başı: 1,01741 Ω
    - [x] F.b.4 Toplam: 2,79084 Ω; ayrı tabakalı 2,77124 Ω
  - [x] F.c.1 Esas ve sürekli rejim reaktansları: Xah 21,26784 Ω; Xd 21,09918 Ω; Xq 11,29114 Ω (geçici kd/kq)
  - [x] F.c.2 Geçici rejim reaktansları (koşullu)
    - [x] α Transiyent: 4,986 Ω koşullu 30 mm örneği; eski 5,16 Ω ters kontrolü; rotor bobini H bölümünde doğrulanacak
    - [x] β Sübtransiyent: X″d ≈ 3,347 Ω ampirik, X″q ≈ 3,476 Ω koşullu; amortisör geometrisi açık
  - [x] F.c.3–4 Ters ve sıfır reaktansları: X2 ≈ 3,412 Ω, X0 ≈ 2,233 Ω
  - [x] F.c.5 Zaman sabiteleri: Ta ≈ 62,485 ms koşullu; rotor dirençlerine bağlı ifadeler, H ve amortisör tasarımı açık
- [x] G Yükteki uyarma amper-sarımı (koşullu ön hesap)
  - [x] G.a.1 Yükte fazör ve OCC: 23,835 kA·sarım/çift kutup (0,8 gecikmeli, yükte kaçak düzeltmesi hariç)
  - [x] G.a.2–3 Yükte kutup kaçak akısı: nominal 26,165 kA·sarım/çift kutup
  - [x] G.a.4 ±%5 gerilim kontrolü: +%5 için 29,668 kA·sarım/çift kutup, H hedefi; doyum doğrulaması açık
- [x] H Uyarma sargısı (ön tasarım): 103 sarım/kutup, 34×1 mm, 151,22 A paylı; mekanik/termik açık; H sonrası F geri kontrolü yapıldı
- [x] H sonrası F kontrolü: X′d 5,014 Ω; T′d0 2,192 s, T′d 0,521 s (75 °C, koşullu birim yorumu); amortisör açık
- [x] I Kayıplar ve verim (koşullu ön hesap)
  - [x] I.a Kayıp grupları ve sistem sınırı
  - [x] I.b.1 Özgül demir kaybı (223), III tipi 0,5 mm örneği
  - [x] I.b.2 Diş ve boyunduruk kayıpları: 22,394 kW, 6300 V boşta, III tipi 0,5 mm örneği
  - [x] I.b.3 Kutup ayağı yüzey kayıpları: 6,686 kW, 1 mm dinamo sacı örneği ve Şekil 61 ortalaması
  - [x] I.b.4 Diş pulsasyonu: parametrik; amortisör geometrisi açık; birleşik (241) alternatif 19,786 kW
  - [x] I.b.5 Cephe bağlantıları: 9,108 kW, Şekil 68 (b), koşullu
  - [x] I.c Yatak ve hava sürtünmesi: 9,010 kW, Şekil 69 yaklaşık
  - [x] I.d AC bakır: KR=1,030462, RAC=0,179099 Ω, 31,689 kW
  - [x] I.e Koşullu toplam: 113,203 kW, %94,931 (uyartıcı %95 senaryosu); açık kayıplar doğrulanmadı
- [ ] J Isınma ve soğuma
  - [x] J.a Soğutma türleri; bağımsız hava soğutma 40 °C ön kabulü
  - [x] J.b.1 Bobin bileşke iletkenliği, ısı üretimi ve iç sıcaklık farkları: AC merkez–dış kılıf 19,624 K (koşullu)
  - [x] J.b.1 devamı: sonlu kesit ve seri yalıtım/temas duyarlılığı
  - [x] J.b.2 Serbest konveksiyon (310–313)
  - [x] J.b.3 Cebri konveksiyon (koşullu ön hesap)
    - [x] J.b.3 giriş ve α radyal kanallar (HESAP-156–158): 5 m/s koşullu; h=33,203/39,405 W/(m²·K), l=21,5 cm; fan ve hidrolik çap doğrulaması açık
    - [x] J.b.3 β Bobin başları (HESAP-159–161): (323)+(324) / (326) katsayı uyuşmazlığı; 38,199 / 63,332 W/(m²·K) koşullu; ξw ve gerçek hız açık
    - [x] HESAP-162: 0,655194 m² toplam ön çıkış kesiti, 5 m/s için 3,276 m³/s; gerçek fan debisi, basınç kaybı ve sıcaklık açık
  - [x] J.c Rotor soğutma (HESAP-163–167): 29,774 m/s çevre; 6,754 m/s koşullu yan akış; h1≈150, h2≈55; 94,05 K sabit kayıp yüzey–hava ön kontrolü, gerçek akış/sıcaklık açık
  - [ ] J.d Demir, hava, bobin ve rotor sıcaklığı; birleşik termik model ve iterasyon
    - [x] J.d giriş ve J.d.1.α (HESAP-168–172): (328)–(338), sıcaklığa bağlı Joule kaybı, bobin başı parametrik çözümü; birleşim sıcaklığı açık
    - [x] J.d.1.β (HESAP-173–178): bir saç paketi 3199,14 W demir kaybı, (339)–(354) ısıl ağ; koşullu demir profili, enerji dengesi doğrulandı
    - [x] J.d.1.γ–δ (HESAP-179–184): kanal bobini, gerçek uzunluk ağırlıklı (359)–(369), birleşim ve enerji dengesi; Model 1 stator 99,165 °C, ortalama 90,760 °C; Model 2 92,226 / 80,933 °C; koşullu hava/temas
    - [x] J.d.2–3 (HESAP-185–191): rotor nominal 163,09 °C ort., 167,03 °C maks.; koşullu hava iterasyonu 170,86 / 174,88 °C; 130 °C sınırı FAIL; gerekli h2≈88,70 sabit 40 °C hava için
    - [x] J termik kapanış ön optimizasyonu (HESAP-192–197): 15 m/s, 9,828 m³/s aday; rotor nominal maks. 115,00 °C, %5 akım paylı 125,09 °C; +%5 gerilim paylı 160,09 °C FAIL; fan hariç %94,727
    - [ ] J doğrulama: gerçek hava ağı ve fan basıncı, rotor demiri ve sıcak nokta, maksimum uyarma görev süresi, ek kayıplar, termik FEM/CFD; aday kesinleşmedi
- [ ] Python parametrik hesapları ve CAD
  - [x] A–J 197 hesap kimliği indeksi, anma/geometri modülü ve sabit E–I referanslı J iterasyonu (v0.48)
  - [ ] E–I formüllerinin yeniden hesaplanması, B–H/grafik verileri, tüm bağımlılıkların doğrulanması
  - [ ] Geometri değişiminde termik yeniden boyutlandırma, CAD üretimi
  - [ ] Python regresyon çalıştırma sonucu ve PDF render doğrulaması
- [ ] RMxprt, FEMM, Maxwell doğrulamaları
- [ ] Pyleecan ve Motor-CAD (erişim ve model uygunluğuna göre)
- [ ] Nihai rapor

Quarto PDF render doğrulaması henüz yapılmadı. Kitap Şekil 1, 3–16, Cetvel 2–3 ve denklem (39) kesiti ham PDF'den çıkarıldı; 18 PNG olarak depoya eklendi. C.b.5 ile Şekil 21–24, Cetvel 11, Şekil 96 ve s. 180 iletken örneği eklendi (toplam 25 kaynak kesiti; v0.14 ile Şekil 25, 26, 31 dahil 28).

- [x] E bölümü parametrik boşta manyetik devre (HESAP-060–074, v0.50): yaklaşık B–H, Carter, diş doyumu, kaçak akı, OCC. F–I yükte model ve doğrulama açık.

- [x] F parametrik direnç, sürekli rejim reaktansları ve H sonrası koşullu geçici model (v0.51). Amortisör geometrisi/direnci, gerçek dq faktörleri ve G–I yükte model açık.

- [x] G–H yükte MMK, kaçak akı, ±%5 gerilim ve rotor sargısı parametrik modeli (v0.52). I kayıpları ve J ortak bağlantısı açık.

- [x] I kayıp ve verim modeli (v0.53), HESAP-125–147 bilinen kayıplar. J ortak çözümü, gerçek malzeme, amortisör, fan ve açık kayıplar bekliyor.

- [x] Ortak E–J elektriksel-termik çözüm (v0.54), mevcut geometri ve yaklaşık katsayılarla. CAD, gerçek akış ağı ve FEM doğrulaması bekliyor.

- [x] CAD-000–006: 6 DXF ön tasarım kesiti, ortak geometri ve ölçü kontrol JSON (v0.55).
- [x] FEM-001: boşta tam makine Lua model kurucusu hazır.
- [ ] FEM-001 çözüm, mesh yakınsaması ve sonuç doğrulaması. FEM-002–005 bekliyor.

- [x] FEM hava aralığı CSV Fourier işleme ve karşılaştırma tablosu hazır. Sayısal FEM sonuçları bekliyor.

## Güncel CAD ve ileri doğrulama sırası

[Validation/VALIDATION_PLAN.md](Validation/VALIDATION_PLAN.md) adım adım CAD, FEMM, RMxprt, Maxwell, FreeCAD, termik, CFD ve mekanik doğrulama planıdır. DXF okuyucu testi başarılı. CAD-000 mühendislik kontrolü ve gerçek solver çıktıları bekliyor. Bu güncelleme hesapları değiştirmez.

- CAD-000: gerçek DXF kontur, ölçü, rotor bakır açıklığı ve paket aralığı kontrolü eklendi. AutoCAD görsel kontrolü ve açık konstrüksiyon ayrıntıları devam ediyor. Sonraki adım CAD-001 stator ölçülendirmesi.

- [x] CAD-000: kullanıcının AutoCAD 2027 AUDIT kontrolü, 0 hata.
- [x] CAD-001: gerçek AutoCAD 2027 A3 PDF görüntü kontrolü başarılı. Doğrulama: Validation/CAD-001_plot.md.
- [x] CAD-002: gerçek AutoCAD A3 PDF kontrolü tamamlandı. Validation/CAD-002_plot.md.
- [x] CAD-003: gerçek AutoCAD A3 PDF kontrolü tamamlandı. Validation/CAD-003_plot.md.
- [x] CAD-004: gerçek AutoCAD A3 PDF kontrolü tamamlandı. Validation/CAD-004_plot.md.
- [x] CAD-005: gerçek AutoCAD A3 PDF kontrolü tamamlandı. Validation/CAD-005_plot.md.
- [x] CAD-006: gerçek AutoCAD 2027 A3 PDF kontrolü tamamlandı. Validation/CAD-006_plot.md (v0.64).
- [x] CAD-000–006 ön tasarım teknik resim aşaması kapandı. Üretim ve mekanik ayrıntılar açık.
- [ ] Sıradaki: FEM-001 ilk boşta magnetostatik çözüm ve mesh doğrulaması.

- [x] FEM-001: ilk gerçek boşta çözüm, 351556 düğüm ve 702750 eleman. Validation/FEM-001_evidence.md (v0.65).
- [x] FEM-002: ilk CSV Fourier ve temel gerilim tahmini, 7122,59 V (+%13,057). Mesh ve fiziksel doğrulama açık.
- [ ] FEM-001/002: 1,5 ve 0,8 bölge mesh katsayıları, yay ve sınır duyarlılığı, malzeme ve alan farkı araştırması.
- [ ] FEM-003 OCC, FEM-004 dq, FEM-005 nominal yük, FEM-006 parametrik optimizasyon, VAL-001 karşılaştırma.

- [x] FEM-001.5 kaba mesh (1,5): 596464 eleman, B1=1,035368 T, başlangıçtan %0,023565 fark (v0.66).
- [x] FEM-001.5 ince mesh (0,8): 839194 eleman, B1=1,035870 T; başlangıç–ince farkı %0,02492, bölge mesh kriteri sağlandı (v0.67).
- [ ] Yay ve sınır duyarlılığı, fiziksel model farkı.
- [x] ANS-001.1: RMxprt makine seçimi ve temel parametreler.
- [ ] ANS-001.2: stator core ve malzeme girildi; oluk ve kanal temsili açık.

- [ ] FEM-001.6: No_Load_Sensitivity.lua ile bağımsız ArcFine (yay açısı ×0,5) ve BoundaryFar (dış hava 600 mm) testleri hazır; gerçek sonuçlar bekleniyor.

- [x] FEM-001.6 ArcFine: temel B farkı %0,021213; CSV kriteri sağlandı. ANS ve geçerli görsel açık.
- [ ] BoundaryFar çözümü ve fiziksel model farkı.
- [x] ANS-001.3–12: stator/rotor girişleri ekran görüntülerinden kaydedildi; sargı, malzeme ve geometri doğrulaması açık.
- [ ] ANS-001.13–: Shaft, kanal temsili, Analysis Setup, Validation ve Results.

- [x] ANS-001.14–17: Vent, Rated_Load ve Validation; yeniden başlatma sonrası GRM baseline Solved.
- [x] ANS-001.19: İlk Design Sheet incelendi (v0.69); performans sonucu yok, rotor yerleşimi başarısız, bazı girişler uyuşmuyor.
- [ ] Standard Three-Phase Synchronous Machine performans şablonu testi; GRM baseline korunacak.
- [ ] Rotor sargı yerleşimi, pole malzemesi/stacking, half-turn, inter-turn ve güç etiketi kontrolü.

- [x] ANS-002.1–6: Standard model, 68/70 readback, GUI düzeltmeleri, Vent, Rated_Load; Bs0=17,9 mm ile performans raporu alındı (v0.70).
- [x] Standard ilk karşılaştırma: 103/103 sarım yerleşimi, If yük +%1,26, If boşta +%24,43, Xd -%13,15, Xq -%10,47, verim -0,2895 yüzde puan.
- [ ] Standard native AEDT/RES ve otomasyon betiklerini arşivle; Limited Fill Factor ve fiziksel sargı toleransları açık.
- [ ] FEMM BoundaryFar ve OCC, aynı çalışma koşullarında B/THD, MMK, reaktans, kayıp ve derinlik tanımlarını karşılaştır.

- [x] ANS-002.7–8: 19 CSV, 4754 geçerli çift, OCC/ZPF, V eğrisi, FFT ve yük açısı denetimi; grafikler rapora eklendi (v0.71).
- [ ] Tam SCC ve FEMM OCC/akı halkalanması; BoundaryFar, MMK ayrılığı ve fiziksel doğrulama. Ham ZIP/AEDT ve betikler arşivlenecek.

## 5 Aralık 2026 bilgisayar üzerinden kontrol

- [x] MAX-001 aktarım kaydı: açık Maxwell2DDesign1 kaydedildi. 30° sektör, malzemeler, 34 bobin kesiti, periyodik sınırlar, 250 rpm hareket ve Setup1 dosyadan incelendi. İki RMxprt tasarımı yedekle birebir aynı.
- [x] Native AEDT, özgün RMxprt kopyası, 105 native sonuç dosyası ve mevcut eğri ZIP dosyası arşivlendi. Ayrıntılar: [Validation/MAX-001_transfer_review.md](Validation/MAX-001_transfer_review.md).
- [ ] Maxwell GUI validation, mesh ve ilk çözüm. ANSYS model incelemesinde çöktü, ayrı kopyada Maxwell etkinleştirilince hata tekrarlandı. SaveFieldsType=None, boş core-loss ataması ve sıfır katsayılı Pcu ifadesi ayrıca açık. Parametreler değiştirilmedi.
- [ ] BoundaryFar hâlâ çözümde. 354088 düğüm, 707814 eleman. Çalışan süreç korundu, eşzamanlı Maxwell analizi başlatılmadı. ANS/CSV/BMP tamamlanınca arşiv ve Fourier karşılaştırması yapılacak.
- 10 Aralık teslim önceliği çalışan FEMM ve CAD sonuçları. Maxwell ek doğrulama, teslimi bloke eden şart değil. Bu kontrolde ana rapor denklemleri ve PDF'si değiştirilmedi.

## 6 Aralık 2026 — BoundaryFar ve ilk OCC
- [x] BoundaryFar gerçek ANS/FEM/CSV/BMP incelendi; 354088 düğüm, 707814 eleman, B1=1,035496671 T, mutlak fark %0,0111004; sayısal kriter PASS (v0.72).
- [ ] FEM-003: OCC_Sweep.lua ile 50, 40, 70,653375 A; 56,78146 A mevcut. İlk eğri B1 tabanlı, doğrudan sargı akı halkalanması açık.
- [x] BoundaryFar ham FEM/ANS/CSV/BMP dosyaları yerelde ZIP olarak arşivlendi ve SHA-256 ile doğrulandı.
- [ ] Teslim raporu hazırlığı.

- [x] MAX-001.4 GUI Validation: 6 bölüm PASS, Design Settings FAIL, 1 hata / 0 uyarı. Student Maxwell Transient desteklemiyor.
- [ ] İsteğe bağlı bağımsız Magnetostatic kopyası; 2000 üçgen sınırı nedeniyle sonuç garanti değil. Transient modeli akademik lisans için koru.

## 7 Aralık 2026 — FEMM OCC ve Maxwell ilk transient
- [x] FEM-003.1: 40/50/70,653375 A çözümleri; model ve ANS eşleşmesi, FFT, 4 noktalı temel EMK OCC; 47,236794 A enterpolasyon (v0.73).
- [ ] FEMM 47,24 A doğrulama, doğrudan akı halkalanması, fiziksel model farkı ve genişletilmiş OCC.
- [x] MAX-003/004: İTÜ lisansı, 2026 R1 aktarım, Validation 7/7 PASS, ilk transient normal tamamlandı.
- [ ] Maxwell sonuçları/mesh, rotor B–H son eğim uyarısı ve kayıp ataması doğrulaması; ardından boşta/yükte, SCC ve optimizasyon.
- [ ] Motor-CAD kuruldu; gerçek lisans alımı ve termik model açık. Ham dosya arşivi ve PDF render açık.

- [x] MAX-004.1–2: 9 CSV/1001 örnek, 200 ms, son periyot RMS/FFT/güç kontrolü. İlk çalışma noktası 2,898 MW / 306,18 A; anma üstü, fiziksel doğrulama açık (v0.74).
- [ ] Baseline sakla; rotor BH ve alan H aralığı, kayıp atamaları, mesh/zaman adımı yakınsaması. Sonrasında yük açısı/uyartım ile anma P/Q çalışma noktası; ham dosya arşivi ve PDF render açık.

## 7 Aralık 2026 — Güncel iki kollu Maxwell çalışma düzeni

Bu bölüm önceki Maxwell/FEMM çalışma sırasına göre güncel kapsamı tanımlar. Önceki sonuçlar ve açık maddeler tarihsel kayıt olarak korunur; sayısal tasarım değiştirilmedi.

- **Kol A — [Maxwell Imported](Maxwell/Imported/README.md):** teslim odaklı mevcut RMxprt aktarımını tamamla. Son doğrulanmış çıktı: ilk transient, anma üstü. Sıradaki iş A.2 model/malzeme kontrolü.
- **Kol B — [Maxwell Manual](Maxwell/Manual/README.md):** öğrenme odaklı bağımsız model. Sıradaki iş B.1 boş Magnetostatic XY projesi ve tasarım parametreleri. Henüz yeni model veya sonuç yok.
- Ortak temel: Boduroğlu A–J ön tasarımı, Python, AutoCAD ve RMxprt. Sonuçları aynı fiziksel koşullarda karşılaştır; ardından parametrik optimizasyon ve nihai tasarım seçimi.
- FEMM mevcut sonuçları arşivde; yeni analiz planlanmıyor. Motor-CAD şimdilik ana kapsam dışında. Manual kolunun tamamlanması 10 Aralık tesliminin ön koşulu değil.
- Her oturumda ilgili kolun README ilerleme tablosunu güncelle, gerçek kanıtlara bağlantı ver. Ortak karar değiştiğinde bu ROADMAP ve ana raporu güncelle. İki kolun model ve sonuç dosyalarını karıştırma. Eski dosyaları taşımadan yeni dosyaları ilgili kol altında sakla.

Planlanan öncelik: 7–8 Aralık Imported kontrol ve çalışma noktaları, 9 Aralık karşılaştırma/optimizasyon, 10 Aralık rapor/teslim. Manual bağımsız paralel öğrenme akışı; çözücü, lisans ve donanım uygunluğuna göre ilerle. Bu tarihler hedef, tamamlanma kanıtı değildir.

**Paralel çalışma güvenliği:** İki Maxwell kolu main üzerinde ayrı klasörlerde rutin yazma yapar. Ortak plan ve rapor yalnız ana aşama/ortak karar değişiminde güncellenir. Her commit güncel main üzerinden hazırlanır; yalnız fast-forward, çakışmada güncel sürümle birleştirme ve yayımlama sonrası doğrulama uygulanır. [Dosya sahipliği ve güvenli commit protokolü](PROJECT_GUIDELINES.md#7-aralık-2026--eşzamanlı-çalışma-ve-güvenli-commit-protokolü) geçerlidir.

## 9 Aralık 2026 — Maxwell Manual kapanışı ve 10 Aralık teslimi (v0.75)

- [x] Manual 360° bağımsız geometri, malzeme, uyartım, mesh, ilk magnetostatik çözüm ve alan raporları.
- [x] Manual radyal B/FFT ve 10 noktalı OCC; 6300 V temel EMK için 47,58956 A enterpolasyon. FEMM baseline B1 farkı %0,2281.
- [x] Native Manual AEDT ve ham CSV dosyaları main'e gönderildi (f6bb258); .aedtresults yerelde korunur.
- [x] Ana Quarto kaynak raporuna Manual sonuçları ve Imported 8 Aralık malzeme kontrolleri eklendi. PDF render açık.
- [ ] Manual B–H/yerel mesh duyarlılığı, her OCC varyasyonunun yakınsaması; Imported nominal yük ve zaman adımı doğrulaması; optimizasyon. 10 Aralık sunumunda mevcut ön tasarım ve sonuçlar gösterilecek, yeni analiz zorunlu değil.
