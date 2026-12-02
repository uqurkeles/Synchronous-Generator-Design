# CAD, FEM ve ileri doğrulama planı

Analitik A–J modeli (v0.54) ve ilk DXF/Lua paketi (v0.56) korunur. Kullanıcı teslimden önce hazır dosyaları çalıştırarak kontrol edecek, elle çizim eğitimi daha sonra yapılacak. Öncelikli teslim ile ileri doğrulama ayrı tutulur. Bir kontrol tamamlanmadan bağlı aşamada sonuç kesinleştirilmez.

| Adım | Araç | Çıktı ve geçiş koşulu |
|---|---|---|
| CAD-000 | Python | Geometri, ölçü kaynakları, kesişme ve açıklık kontrolü. Bilinmeyen konstrüksiyon ölçüleri ayrı. |
| CAD-001–006 | AutoCAD, ortak geometri | Stator, rotor, oluk, rotor bobini, eksenel ve birleşik kesit. Ölçülendirme, DWG ve PDF. |
| FEM-001 | FEMM | İlk gerçek boşta çözüm. Bölge, malzeme, sarım işareti, sınır ve mesh kontrolleri. |
| FEM-002 | FEMM | Hava aralığı Br ve Bt, Fourier analizi, akı ve EMK. Mesh ve dış sınır duyarlılığı. |
| FEM-003 | FEMM | Birden fazla uyarma akımıyla OCC. 6300 V için gereken akımı çöz. |
| FEM-004 | FEMM | d/q akı halkalanması ve reaktans. Doymuş/doymamış ve diferansiyel/sekant ayrımı, bobin başı düzeltmesi. |
| FEM-005 | FEMM | Nominal yük. Faz dağılımı, RMS/tepe akımı ve rotor açısı doğrulanmalı. |
| VAL-001 | Python | Analitik ile FEM karşılaştırması ve farkların fiziksel açıklaması. |
| ANS-001 | RMxprt | Rotating-Field Synchronous Machine, SALNT_POLE. Bağımsız analitik kontrol. Şablonun profil ve sargı sınırlamalarını kaydet. |
| ANS-002 | Maxwell 2D | FEMM ile aynı geometri ve B–H ile magnetostatik karşılaştırma. 30° sektörün elektriksel periyodikliği doğrulanmalı. |
| ANS-003 | Maxwell 2D | Lisans izin verirse geçici analiz, gerilim dalga şekli, harmonikler ve moment. Amortisör ancak geometrisi belirlenince. |
| CAD-007 | FreeCAD | Parametrik 3B ön model, STEP. Mekanik ölçü eksikleri ayrıca işaretli. |
| TH-001 | Mechanical Steady-State Thermal | J kayıpları ve konveksiyon katsayılarıyla sıcaklık dağılımı. |
| CFD-001 | Fluent | Hava kanalı debisi, basınç kaybı, fan eğrisi ve termik geri kontrol. |
| MECH-001 | Mechanical | Rotor desteği, malzeme, bağlantı ve çalışma/overspeed şartları belirlenince gerilme ve deformasyon. |
| TH-002 | Motor-CAD (isteğe bağlı) | Lisans ve makine tipi uygun olduğunda bağımsız termik karşılaştırma. |
| REV-001 | Python ve rapor | Geometri değişikliği gerekiyorsa A–J yeniden değerlendirilir. Önceki referans korunur. |

## Kurulum

- AutoCAD (eğitim erişimi): https://www.autodesk.com/education/edu-software/overview
- FEMM 4.2: https://www.femm.info/doku/doku.php?id=download
- Ansys Electronics Desktop Student: https://ansys.synopsys.com/academic/students/ansys-electronics-desktop-student
- FreeCAD kararlı sürümü: https://www.freecad.org/downloads.php?lang=en
- Ansys Student (Workbench, Mechanical, Fluent): https://ansys.synopsys.com/academic/students/ansys-student
- Python, Git, Quarto mevcut kurulumları korunur. pyFEMM ve PyAEDT otomasyon gerektiğinde kurulur. Node.js yalnız mevcut DXF üreticisini tekrar çalıştırmak için gerekir.

2 Aralık 2026 tarihli kontrol: Ansys Electronics Desktop Student öğrenci doğrulaması gerektiriyor. 2026 R1 Maxwell yardımında 2B 2000 üçgen, 3B 64000 hacim elemanı sınırı, DXF/STEP içe aktarma ve Workbench bağlantısının desteklenmediği belirtiliyor. Transient seçenekleri kurulu sürüm ve lisansa göre ayrıca kontrol edilir. Tam makine veya 30° sektör mesh sınırına sığmazsa kaba mesh ile sonuç kesinleştirilmez. İTÜ akademik lisansı veya FEMM kullanılır.

Kaynak: https://ansyshelp.ansys.com/public/Views/Secured/Electronics/v261/en/Subsystems/Maxwell/Content/GettingStarted/MaxwellStudentLimitations.htm

## Kontrol durumu

v0.56 DXF bağımsız okuyucu testi başarılı: https://github.com/uqurkeles/Synchronous-Generator-Design/actions/runs/46855619070

Bu kontrol AutoCAD görsel kontrolü veya FEM çözümü değildir. Gerçek FEM çıktısı henüz yok. B–H ve kayıp katsayıları yaklaşık. İlk hedef CAD-000 ayrıntılı mühendislik kontrolüdür. Modelin 130 °C sıcaklık sınırı ve 15 m/s hava hızı ön kabuldür. Fan ve amortisör doğrulaması açık. Analitik ile FEM arasında fark varsa sebebi araştırılır, hedefe uydurmak için parametre değiştirilmez.
