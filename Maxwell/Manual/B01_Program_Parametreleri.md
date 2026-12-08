# B.1 — Program parametrelerinin girilmesi

Durum: 8 Aralık 2026 itibarıyla boş proje ve ilk beş bağımsız değişken ekran görüntülerinden doğrulandı. Native AEDT ve türetilmiş değişkenler henüz doğrulanmadı.

## B.1.1–B.1.3 — Fiziksel problem

Maxwell, tanımlanan geometri, malzeme, uyartım ve sınır koşullarına göre elektromanyetik alan denklemlerini sonlu elemanlar yöntemiyle çözer. Boduroğlu'nun analitik ön tasarımı geometrik girdilerimizi sağlar; FEM sonucu ayrı bir doğrulama yöntemidir.

Magnetostatic çözümde sabit rotor konumu ve sabit akımlar için Ampère yasası ve manyetik akının sürekliliği kullanılır.

$$
\nabla\times\mathbf H=\mathbf J
$$

$$
\nabla\cdot\mathbf B=0
$$

Transient çözümde zamana bağlı elektromanyetik indüksiyon da dikkate alınır.

$$
\nabla\times\mathbf E=-\frac{\partial\mathbf B}{\partial t}
$$

Önce Magnetostatic ile rotor uyartım alanını, sonra Transient ile dönme ve endüklenen gerilim davranışını inceleyeceğiz. Magnetostatic çözüm tek başına dönen makinenin zaman dalga biçimini vermez.

Cartesian XY radyal kesitinde makine ekseni Z doğrultusundadır. 2D model eksen boyunca alanın yaklaşık değişmediği kabulüne dayanır. Bobin başları, eksenel kaçak akılar ve havalandırma kanalları doğrudan temsil edilmez. Model derinliği ve istifleme temsili daha sonra ayrı ele alınacak. Çıkık kutup ve oluklar nedeniyle sürekli eksenel simetri (RZ) uygun değildir.

![Temsili FEM akışı ve çözüm düzlemi](Figures/b1-principles.svg)

## B.1.4 — Boş proje oluşturma

1. ANSYS Electronics Desktop 2026 R1: File > New.
2. Project > Insert Maxwell 2D Design.
3. Maxwell 2D > Solution Type: Magnetostatic, Cartesian XY.
4. Modeler > Units: mm. Boş modelde yeniden ölçeklendirme gerekli değil.
5. Tasarım adı: SG_Magnetostatic. Proje adı: SG_Maxwell_Manual.aedt. Yeni dosya Maxwell/Manual altında tutulacak; Imported projesinden bağımsız.
6. Kaydedilmiş proje ağacı ve Solution Type ekranı kullanıcıdan doğrulama için beklenecek.

## B.1.5 — İlk tasarım değişkenleri

Maxwell 2D > Design Properties > Local Variables > Add > Add Property. Değişkenler bağımlılık sırasıyla tanımlanır. Uzunluklar mm, sayılar boyutsuz. Birim değer içinde verilmişse ikinci kez eklenmez. Türetilen boyutlarda sayısal değer yerine ifade girilir.

| Name | Value | Beklenen değer |
|---|---|---|
| Dsi | 2521mm | 2521 mm |
| Dso | 2951mm | 2951 mm |
| gap | 5mm | 5 mm |
| Qs | 180 | 180 |
| Np | 24 | 24 |
| Dro | Dsi-2*gap | 2511 mm |
| Rs_i | Dsi/2 | 1260,5 mm |
| Rs_o | Dso/2 | 1475,5 mm |
| Rr_o | Dro/2 | 1255,5 mm |

İlk beş bağımsız değişken 8 Aralık ekran görüntüsünde doğru girilmiş; son dört bağımlı değişken henüz doğrulanmadı. Hava aralığı rotor ve stator yarıçap farkıdır. gap 6 mm olursa Dsi sabitken Dro 2509 mm olur. Bu yalnız bağımlılık örneğidir, tasarım değişikliği değildir.

## Kaynaklar

- [ANSYS 2026 R1 InsertDesign](https://ansyshelp.ansys.com/public/Views/Secured/Electronics/v261/en/Subsystems/Maxwell/Subsystems/Maxwell%20Scripting/Content/InsertDesign.htm)
- [ANSYS 2026 R1 Solution Type](https://ansyshelp.ansys.com/public/Views/Secured/Electronics/v261/en/Subsystems/Maxwell/Subsystems/Maxwell%20Scripting/Content/SetSolutionTypeMaxwell.htm)
- [ANSYS 2026 R1 Maxwell 2D Technical Notes](https://ansyshelp.ansys.com/public/Views/Secured/Electronics/v261/en/Subsystems/Maxwell/Content/Maxwell/Maxwell2DTechnicalNotes.htm)
- [ANSYS 2026 R1 Design Variables](https://ansyshelp.ansys.com/public/views/secured/electronics/v261/en/subsystems/maxwell/content/Variables/DefiningLocalVariablesatDesignLevel.htm)
- [Ortak tasarım kayıtları](README.md)

## 8 Aralık 2026 — Uygulama kontrolü

Kullanıcının ekran görüntülerinde proje adı SG_Maxwell_Manual ve tasarım adı Maxwell2DDesign1. Proje ve tasarım farklı nesnelerdir; Save As proje adını dosya adına göre değiştirir. Tasarım düğümünü SG_Magnetostatic olarak yeniden adlandırmak yalnız düzen içindir. Yerel kayıt kullanıcı tarafından bildirildi. Model extents −10000 ile +10000 mm; mevcut 2951 mm dış çap için yeterli. İlk beş değişkenin Evaluated Value sütunu doğru. Dro=Dsi-2*gap, Rs_i=Dsi/2, Rs_o=Dso/2, Rr_o=Dro/2 girilecek; birimler ifadelerden türetilir, ikinci bir mm çarpanı eklenmez. Beklenen sonuçlar sırasıyla 2511, 1260.5, 1475.5, 1255.5 mm. Henüz geometri veya analiz yok. Ekran görüntülerinin kendisi ve yerel kullanıcı yolu depoya eklenmedi.

## B.1.5 — Değişken sözlüğü ve birim kontrolü (8 Aralık)

| Ad | İngilizce açılım | Fiziksel anlam / kullanım |
|---|---|---|
| Dsi | Stator Inner Diameter | Stator iç çapı, rotorun yerleştirildiği açıklık |
| Dso | Stator Outer Diameter | Stator demirinin dış çapı, muhafaza hariç |
| gap | Air Gap | Kutup tepesi ile stator dişi arasındaki minimum radyal açıklık; manyetik relüktansı etkiler |
| Qs | Number of Stator Slots | 180 oluk, çevresel oluk adımı 360°/180=2° |
| Np | Number of Poles | 24 kutup (12 çift), kutup adımı 360°/24=15°; 120f/n |
| Dro | Rotor Outer Diameter | Kutup tepe çapı; Dsi-2*gap=2511 mm |
| Rs_i | Stator Inner Radius | Stator iç çemberinin yarıçapı; Dsi/2=1260.5 mm |
| Rs_o | Stator Outer Radius | Stator dış çemberinin yarıçapı; Dso/2=1475.5 mm |
| Rr_o | Rotor Outer Radius | Kutup tepe yarıçapı; Dro/2=1255.5 mm |

D, R çap ve yarıçap; s, r stator ve rotor; i, o iç ve dış anlamındadır. Bunlar kullanıcı tanımlı isimlerdir. Yeni ekran görüntüsünde tasarım adı SG_Magnetostatic doğru. Rs_i birim sütunu boş ve hesaplanan değer 1260.5mm doğru. Dro, Rs_o, Rr_o satırlarında ayrı mm birimi nedeniyle sonuçlar 2.511mm, 1.4755mm, 0.0012555mm. Önceki eğitimde bağımlı değişken için Length/mm seçimi önerilmişti; bu ekranla yanlış olduğu görüldü. Bağımlı ifadelerde Unit boş bırakılacak (gerekirse yeniden oluştur); sayısal bağımsız uzunlukların mm birimi korunacak. Dro önce düzeltilmeli, ardından Rs_o ve Rr_o. Evaluated Value sütunundaki fiziksel boyutlar doğrulanmadan geometriye geçilmez. Kaynak: [ANSYS 2026 R1 Local Variables](https://ansyshelp.ansys.com/public/views/secured/electronics/v261/en/subsystems/maxwell/content/Variables/DefiningLocalVariablesatDesignLevel.htm). Native AEDT ve düzeltme henüz doğrulanmadı.

## B.1.5 — Düzeltme doğrulaması

8 Aralık üçüncü ekran görüntüsünde dokuz değişkenin tamamı, tasarım adı ve Description açıklamaları doğru. Bağımlı değişkenlerin Unit sütunu boş bırakılmış. B.1 ilk parametre grubu tamamlandı; native AEDT arşivlenmedi. Diğer geometrik ve elektriksel parametreler ilgili aşamalarda eklenecek.
