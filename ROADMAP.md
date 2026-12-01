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
- [ ] E Magnetik devre
- [ ] F Direnç ve reaktanslar
- [ ] G Yükteki uyarma amper-sarımı
- [ ] H Uyarma sargısı
- [ ] I Kayıplar ve verim
- [ ] J Isınma ve soğuma
- [ ] Python parametrik hesapları ve CAD
- [ ] RMxprt, FEMM, Maxwell doğrulamaları
- [ ] Pyleecan ve Motor-CAD (erişim ve model uygunluğuna göre)
- [ ] Nihai rapor

Quarto PDF render doğrulaması henüz yapılmadı. Kitap Şekil 1, 3–16, Cetvel 2–3 ve denklem (39) kesiti ham PDF'den çıkarıldı; 18 PNG olarak depoya eklendi. C.b.5 ile Şekil 21–24, Cetvel 11, Şekil 96 ve s. 180 iletken örneği eklendi (toplam 25 kaynak kesiti; v0.14 ile Şekil 25, 26, 31 dahil 28).
