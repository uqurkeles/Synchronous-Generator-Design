# FEMM – ilk boşta çözüm

1. FEMM 4.2 veya uyumlu sürümü aç. File > Open Lua Script ile No_Load.lua dosyasını seç.
2. İstenen çıktı klasörünü mevcut bir klasör olarak gir. Örnek: C:/ELK516/FEMM. Betik No_Load.fem oluşturur, çözer ve No_Load.ans dosyasını açar.
3. Çözüm başarılı olursa airgap_B.csv ve No_Load_B.bmp aynı klasöre yazılır. CSV bir elektriksel periyottaki radyal ve teğetsel B değerlerini içerir. Çıktıları rapora eklemek için sakla.

Tam 360 derece, 180 oluk, 24 kutup, 48 homojen rotor bobin bölgesi, ±103 sarım, 56.78146 A. Stator akımı sıfır. Stator olukları hava olarak modellenir (yalıtım ve bakırın manyetik geçirgenliği yaklaşık 1). 372.857 mm etkin derinlik analitik karşılaştırma kabulüdür. B–H verileri yaklaşık, H A/m cinsine dönüştürülmüştür. Dış sınır A=0, 200 mm dış hava bölgesi. Mil ve amortisör yok. İlk mesh, yakınsama çalışması değil. FEMM çalışma ortamında çalıştırılmadı, solver sonucu ve gerçek ekran görüntüsü henüz yok. Analitik referans: kutup ortasında 0.888528 T, 71.063 mWb faydalı akı, 6300 V OCC. FEM sonucu olarak sunulmaz.

Kaynak: https://www.femm.info/doku/doku.php?id=Documentation

Çözümden sonra depo kökünde `python FEMM/analyze_airgap.py FEMM/airgap_B.csv --output FEMM/airgap_analysis.json` çalıştır. CSV başka klasördeyse o yolu kullan. JSON'da temel harmonik, temel akı, tahmini boşta hat gerilimi ve analitik fark bulunur.
