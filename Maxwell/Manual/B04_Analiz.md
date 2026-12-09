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
