# MAX-001: Maxwell 2D aktarım incelemesi

İnceleme tarihi: 5 Aralık 2026. Uygulama: ANSYS Electronics Desktop Student 2025 R2.4. Teslim önceliği: 10 Aralık için mevcut çalışan FEMM ve CAD çıktıları. Maxwell ek doğrulama olarak tutuluyor.

## Gerçekte yapılan işlem

Bilgisayar kontrolü başladığında Create Maxwell Design penceresi açık değildi. `SG_RMxprt_Standard / Maxwell2DDesign1 (Transient, XY)` zaten oluşturulmuştu ve otomatik `I_dq` grafiği açıktı. Grafik boştu. Tekrarlayan bir aktarım oluşturulmadı. Bu gözlem, önceki pencerede OK düğmesine kimin bastığını veya Variation alanının o anda boş olduğunu kanıtlamaz.

Asıl `C:/ELK516/ANSYS/RMxprt/SG_RMxprt_Standard.aedt` dosyası önce yedeklendi, ardından açık proje kaydedildi. Kaydedilmiş modelin kesit görünümü açıldı ve ekrana sığdırıldı. 30 derecelik sektör, stator olukları, iki rotor kutbu ve bobin bölgeleri ekranda görüldü. Ayrıntılı kayıt ayarları AEDT metin arşivinden salt okunur olarak çıkarıldı. Sayısal alan çözümü yapılmadı.

## Aktarılan tanımlar

| Konu | Kaydedilmiş modelde bulunan değer | İncelemenin sınırı |
|---|---|---|
| Çözüm | Maxwell 2D, Transient, XY | Kurulum mevcut, çözüm yok |
| Simetri | `fractions=12`, model çarpanı `fractions`, 30° sektör | 24 kutuplu ve 180 oluklu kaynak makinede iki kutup ve 15 oluk içerir |
| Geometri | Stator, Rotor, Pole, Band, Shaft, OuterRegion, InnerRegion ve 34 bakır bobin bölgesi | Görsel kesit görüldü, kesişim/bozuk yüzey denetimi tamamlanmadı |
| Hava aralığı | Kaynak stator iç çapı 2521 mm, rotor dış çapı 2511 mm, minimum radyal fark 5 mm | Yerel kutup kenarı hava aralığı ayrıca geometrik olarak ölçülmedi |
| Derinlik | 363,238 mm | RMxprt FEA derinliğiyle uyumlu. FEMM'nin 372,857 mm kabulüyle aynı değil |
| Stator malzemesi | `ELK516_Stator_Steel_2DSF0.827` | Projede doğrusal olmayan B–H eğrisi mevcut |
| Rotor gövdesi | `ELK516_Rotor_Steel_2DSF1.046` | Projede doğrusal olmayan B–H eğrisi mevcut |
| Kutup malzemesi | `ELK516_Rotor_Steel_2DSF1.004` | Ayrı bir aktarılmış eğri. Malzeme adındaki sayılar fiziksel laminasyon doluluk oranı diye yorumlanmadı |
| İletken ve hava | Bobinlerde copper, Band/Shaft/InnerRegion/OuterRegion için vacuum | Mil manyetik çelik olarak modellenmiyor |
| Stator bobinleri | Faz başına 10 bobin kesiti, 5 pozitif ve 5 negatif, `conds=8` | Üç fazın kesit sayıları dengeli. Bağlantı yönlerinin fiziksel alanla doğrulaması açık |
| Faz sargıları | PhaseA/B/C, Voltage, stranded, iki paralel kol, yıldız bağlantı | 5143,93 V tepe faz gerilimi, 50 Hz, fazlar 120° ayrık |
| Faz devresi | R1=0,181954600966633 Ω, Le1=0,00241015670855813 H, delta=-20,6116940782006° | Gerilim tepesinden hesaplanan hat RMS değeri yaklaşık 6300 V |
| Uyartım | Field, Current, stranded, 128,61 A | Dört bobin kesiti, ikişer pozitif/negatif, her kesitte 103 iletken |
| Dış sınır | VectorPotential1, A=0, kenar 18 | Kenar eşlemesinin GUI kontrolü açık |
| Periyodik sınır | Independent1 kenar 19, Dependent1 kenar 20, SameAsMaster=true, ReverseU=true | İki kutupluk sektör için aynı işaretli periyodik tanım mevcut |
| Hareket | MotionSetup1, Band, Z ekseni, pozitif yön, başlangıç 17,5°, 250 rpm | Mekanik geçici rejim kapalı. Moving1 sekiz nesne içerir |
| Zaman çözümü | Setup1, 0,2 s son zaman, 0,0002 s sabit adım | 50 Hz için dönem başına 100 adım, en çok 1000 zaman aralığı. Zamansal yakınsama gösterilmedi |
| Yakınsama | NonlinearSolverResidual=0,0001, hızlı kararlı rejim ve otomatik kararlı rejim algılama açık | Gerçek çözücü yakınsaması ölçülmedi |
| Mesh | SurfApprox_Main ve CylindricalGap1 aktarılmış | Üretilmiş Maxwell eleman sayısı ve mesh kalitesi bilinmiyor |

## Koruma kontrolü

Kaydetmeden önce alınan yedekle kaydedilmiş AEDT içindeki `RMxprtDesign1` ve `RMxprtDesign2` blokları karşılaştırıldı. Her ikisi metin olarak birebir aynı. Sonuç ve SHA-256 değerleri [transfer_inventory.json](../Maxwell/Results/transfer_inventory.json) içinde. Bu karşılaştırma, inceleme başlamadan önce gerçekleşmiş bir değişiklik olmadığını kanıtlamaz.

Kaydedilmiş birleşik projenin SHA-256 değeri:

```text
983d849c29393086ef8da24d46ebea17992b30268c25a22f556379bd3336c8e7
```

Yerel yedek klasörü: `C:/ELK516/ANSYS/RMxprt/Backups/Maxwell_Review_20261205`. Depoda özgün RMxprt kopyası ve birleşik Maxwell kopyası ayrıca tutuluyor. Asıl sonuç klasöründen 105 dosya ZIP arşivine alındı, geçici semaphore dosyaları hariç bırakıldı. ZIP bütünlük kontrolü başarılı. Mevcut RMxprt eğri ZIP dosyası da `ANSYS/Results/native_RMxprt_curves_20261205.zip` olarak korundu.

Arşivdeki 105 dosyanın SHA-256 değerleri manifestle tek tek karşılaştırıldı. Projenin asıl dosyası ile depo kopyası byte düzeyinde aynı. Bu incelemeyle eklenen üç açıklama dosyasındaki 12 yerel bağlantı mevcut dosyalara gidiyor. Beş B–H eğrisinin H ekseni artan, B ekseni azalmayan sırada. Aktarılan stator/kutup eğrilerinde 29, rotor gövdesi eğrisinde 18 nokta var. Bu denetim malzeme verilerinin fiziksel doğruluğunu veya FEM çözümünü kanıtlamaz. Ana rapor değiştirilmedi ve bu çalışmada yeni PDF render sonucu üretilmedi.

## Engeller ve sonuçların kullanım sınırları

1. Model görünümü incelenirken ANSYS hata penceresi açtı ve uygulama kapandı. Hata, kaydetme işleminden sonra gerçekleşti. Daha önce açık Message Manager içinde de genel `Error in command execution` mesajları vardı. Bunların tamamının bu aktarıma ait olduğu veya çökme sebebini açıkladığı doğrulanmadı.
2. Yeniden açma denemesinde asıl proje için başka oturumda açık olabileceği uyarısı çıktı. Asıl dosya zorla açılmadı ve dosya kilidi silinmedi. Ayrı depo kopyası açıldı. Üç tasarım da Project Manager içinde görüldü ve kopya yolu uygulamada doğrulandı. Maxwell tasarımı çift tıklanarak etkinleştirildiğinde aynı hata penceresi ikinci kez açıldı. Yeniden açılış sorunu tekrarlanabilir durumda. Başarılı GUI validation kontrolü henüz yok. Çökme nedeni belirlenmedi.
3. `SaveFieldsType='None'`. Bu ayarla kalıcı B alanı görselleri alınabileceği varsayılmamalı. Alan kaydı planı ilk çözümden önce ayrıca değerlendirilmelidir.
4. `CoreLossObjectIDs[0:]` boş. `OutputPerObjectCoreLoss=true` tek başına doğrulanmış demir kaybı hesabı anlamına gelmez.
5. Otomatik `Pcu` çıktı değişkeni `3*Irms^2*0` içeriyor. Bu ifade mevcut haliyle sıfır verir. Sargı direnci R1 tanımlı olsa da bu çıktı değişkeni bakır kaybı kanıtı değildir. Parametre değiştirmeme talimatı gereği ifade düzeltilmedi.
6. FEMM no-load modeli ile bu Rated_Load modeli farklı çalışma noktalarında. Uyartım FEMM'de 56,78146 A, Maxwell'de 128,61 A. Derinlikler de farklı. B, moment ve kayıplar doğrudan aynı koşul sonucu gibi karşılaştırılmamalı.
7. Student lisansı için uygunluk gerçek mesh ve çözüm denemesiyle belirlenmedi. Herhangi bir lisans reddi gözlenmedi. Çökme lisans sınırı hatası diye kaydedilmedi.

## FEMM ve ilk çözüm kararı

BoundaryFar çözücüsü çalışmaya devam ediyor. Gözlenen istatistik: 354088 düğüm, 707814 eleman, hassasiyet 1e-8. Son gözlemde Newton iterasyonu 5, Relax=1. CG çubuğu %60, Newton çubuğu %50. Bu çubuklar toplam tamamlanma yüzdesi veya süre tahmini değildir.

`C:/ELK516/FEMM/BoundaryFar` klasöründe henüz yalnızca BoundaryFar.fem var. Yeni ANS/CSV/BMP tamamlanmış diye kaydedilmedi. Girdi dosyasının kopyası `FEMM/Results/boundary_far/BoundaryFar.fem` altında. Çalışan çözüm durdurulmadı ve tekrar başlatılmadı. Mevcut No_Load, Coarse, Fine ve ArcFine dosyalarına dokunulmadı.

FEMM devam ettiği için ikinci ağır analiz ve Maxwell mesh/çözümü başlatılmadı. Sıradaki işlem, BoundaryFar tamamlanınca ANS/CSV/BMP dosyalarını korumak ve Fourier karşılaştırmasını yapmak. Maxwell ancak kullanılabilir oturum, GUI validation ve mesh/lisans uygunluğu sağlandığında denenmeli. Maxwell'in açık kalması veya ilk çözümünün alınması 10 Aralık tesliminin tamamlanma şartı yapılmıyor.


## 6 Aralık 2026 — MAX-001.4 GUI Validation Check

Kullanıcının ekran görüntüsünde Maxwell2DDesign1 (Transient, XY) başarıyla açıldı. Validation Check: 1 hata, 0 uyarı. Design Settings FAIL; 3D Model, Boundaries and Excitations, Parameters, Mesh Operations, Analysis Setup ve Optimetrics PASS. Message Manager: `Ansys Electronics Desktop Student does not support Maxwell Transient solution.` Bu sürümde Transient çözümü lisans nedeniyle bloke; önceki uygulama çökmesinin nedeni bu kayıtla kanıtlanmış değildir. Gerçek mesh/alan çözümü alınmadı. Resmî 2025 R2 kaynak: https://ansyshelp.ansys.com/public/Views/Secured/Electronics/v252/en/Subsystems/Maxwell/Content/GettingStarted/MaxwellStudentLimitations.htm (2D 2000 üçgen sınırı ve Transient kısıtı). Kaynak Transient modeli korunacak. İsteğe bağlı ayrı Magnetostatic kopyasıyla boşta anlık alan çözümü denenebilir; çözüm tipi değişince setup ve uyartımlar yeniden denetlenmeli. FEMM OCC teslim için öncelikli. Bu kayıt model veya ana rapor parametrelerini değiştirmez.
