# FEMM – ilk boşta çözüm

1. FEMM 4.2 veya uyumlu sürümü aç. File > Open Lua Script ile No_Load.lua dosyasını seç.
2. İstenen çıktı klasörünü mevcut bir klasör olarak gir. Örnek: C:/ELK516/FEMM. Betik No_Load.fem oluşturur, çözer ve No_Load.ans dosyasını açar.
3. Çözüm başarılı olursa airgap_B.csv ve No_Load_B.bmp aynı klasöre yazılır. CSV bir elektriksel periyottaki radyal ve teğetsel B değerlerini içerir. Çıktıları rapora eklemek için sakla.

Tam 360 derece, 180 oluk, 24 kutup, 48 homojen rotor bobin bölgesi, ±103 sarım, 56.78146 A. Stator akımı sıfır. Stator olukları hava olarak modellenir (yalıtım ve bakırın manyetik geçirgenliği yaklaşık 1). 372.857 mm etkin derinlik analitik karşılaştırma kabulüdür. B–H verileri yaklaşık, H A/m cinsine dönüştürülmüştür. Dış sınır A=0, 200 mm dış hava bölgesi. Mil ve amortisör yok. İlk mesh, yakınsama çalışması değil. İlk gerçek çözüm 2 Aralık 2026 tarihinde elde edildi. 351556 düğüm, 702750 eleman. Mesh yakınsaması açık. Analitik referans: kutup ortasında 0.888528 T, 71.063 mWb faydalı akı, 6300 V OCC. Analitik referanslar FEM sonucu olarak sunulmaz.

Kaynak: https://www.femm.info/doku/doku.php?id=Documentation

Çözümden sonra depo kökünde `python FEMM/analyze_airgap.py FEMM/airgap_B.csv --output FEMM/airgap_analysis.json` çalıştır. CSV başka klasördeyse o yolu kullan. JSON'da temel harmonik, temel akı, tahmini boşta hat gerilimi ve analitik fark bulunur.

## Mesh çalışması

Mesh_Study.lua dosyasını File > Open Lua Script ile çalıştır. Önce 1.5 (coarse), sonra 0.8 (fine) gir. Her çalışma için önceden oluşturulmuş ayrı klasör kullan; örneğin C:/ELK516/FEMM/Coarse ve C:/ELK516/FEMM/Fine. Orijinal No_Load.lua ve baseline sonuçları korunur. Her koşul için airgap_B.csv ve çözüm düğüm/eleman sayısını sakla. Yay segmentasyonu, malzeme ve akım değişmiyor. İlk mesh ile karşılaştırılacak. Mesh_Study.lua henüz FEMM'de çalıştırılmadı.

Kaba mesh (1.5) kullanıcı ortamında çözüldü: 298413 düğüm, 596464 eleman, B1=1.035367588 T. Başlangıç çözümü ile fark %0.023565. Şimdi aynı betiği 0.8 ve ayrı Fine klasörüyle çalıştır. Bkz. Results/mesh_comparison.csv.

İnce mesh (0.8) çözüldü: 419778 düğüm, 839194 eleman. B1=1.035869705 T; başlangıçtan %0.02492 fark. Bölge mesh kriteri sağlandı. Yay ve sınır duyarlılığı açık.

## Yay ve dış sınır duyarlılığı (iki ardışık çözüm)

FEMM/No_Load_Sensitivity.lua dosyasını FEMM File > Open Lua Script ile aç. Önceden boş bir çıktı klasörü oluştur, örn. C:/ELK516/FEMM/Sensitivity. Betik klasörü bir kez sorar, ardından iki modeli sırayla çözer; solver penceresi minimize edilir. ArcFine: dış sınır hariç yayların maksimum segment açısı yarıya iner, 200 mm dış hava korunur. BoundaryFar: başlangıç yay ayarları korunur, dış hava 200 yerine 600 mm olur (sınır r=2075.5 mm). Her ikisinde baseline bölge mesh boyutları, B–H, uyartım ve iç geometri korunur. Her test için ayrı isimli FEM, ANS, CSV ve BMP dosyası yazılır. İlk testten sonra model ve çözüm pencereleri kapatılır; ikinci çözüm açık kalır. Mevcut dosyaları korumak için boş klasör kullan. Betik statik olarak kontrol edildi, henüz FEMM'de çalıştırılmadı. Testler bağımsız olarak baseline (1.035611628 T) ile karşılaştırılacak. Bu çalışma OCC değildir.

ArcFine CSV ve FEM dosyası incelendi: B1=1.035391940 T; baseline farkı -%0.021213. ANS bekleniyor, BMP 1x1 olduğundan postprocessor görünürken yeniden kaydedilmeli. BoundaryFar bekleniyor.


BoundaryFar gerçek çözümü 6 Aralık'ta incelendi: 354088 düğüm, 707814 eleman, B1=1.035496671 T, başlangıçtan -%0.0111004. %0.1 B1 kriteri PASS. ANS/FEM uyumu ve geçerli bitmap doğrulandı; ham ANS/CSV/BMP kullanıcıda korunur. 

## İlk OCC taraması (FEM-003)

FEMM'de mevcut model pencerelerini kapat. Boş C:/ELK516/FEMM/OCC klasörü oluştur. File > Open Lua Script ile OCC_Sweep.lua çalıştır; ilk prompt'a gerçek BoundaryFar.fem tam yolunu, ikincisine boş çıktı klasörünü gir. 50, 40, 70.653375 A sırayla çözülür. Her tamamlanan nokta için ayrı FEM, ANS, airgap_B.csv, status.txt, BMP yazılır. 56.78146 A hazır. Kaynak model değiştirilmez. Bu ilk OCC B1 tabanlı temel gerilim tahmini içindir; doğrudan sargı akı halkalanması değildir. Betik henüz FEMM içinde test edilmedi. Mevcut dosyaları yeniden çalıştırmamak için yeni boş klasör kullan.
