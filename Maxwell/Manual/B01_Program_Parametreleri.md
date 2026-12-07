# B.1 — Program parametrelerinin girilmesi

Durum: eğitim notu. Yeni AEDT projesinin ve kullanıcı girişlerinin gerçekleştiği henüz doğrulanmadı.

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

Bu değişkenler henüz programa girilmiş değildir. Hava aralığı rotor ve stator yarıçap farkıdır. gap 6 mm olursa Dsi sabitken Dro 2509 mm olur. Bu yalnız bağımlılık örneğidir, tasarım değişikliği değildir.

## Kaynaklar

- [ANSYS 2026 R1 InsertDesign](https://ansyshelp.ansys.com/public/Views/Secured/Electronics/v261/en/Subsystems/Maxwell/Subsystems/Maxwell%20Scripting/Content/InsertDesign.htm)
- [ANSYS 2026 R1 Solution Type](https://ansyshelp.ansys.com/public/Views/Secured/Electronics/v261/en/Subsystems/Maxwell/Subsystems/Maxwell%20Scripting/Content/SetSolutionTypeMaxwell.htm)
- [ANSYS 2026 R1 Maxwell 2D Technical Notes](https://ansyshelp.ansys.com/public/Views/Secured/Electronics/v261/en/Subsystems/Maxwell/Content/Maxwell/Maxwell2DTechnicalNotes.htm)
- [ANSYS 2026 R1 Design Variables](https://ansyshelp.ansys.com/public/views/secured/electronics/v261/en/subsystems/maxwell/content/Variables/DefiningLocalVariablesatDesignLevel.htm)
- [Ortak tasarım kayıtları](README.md)
