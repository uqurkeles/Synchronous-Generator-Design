> **Tarihsel kayıt (30 Kasım 2026):** Bu dosyadaki eski değerler güncel tasarım girdisi değildir. v0.47 raporundan türetilen `parameters.json` ve `calculation_index.csv` kullanılır. E–I referansları henüz yeniden hesaplanmıyor.

# ELK 516 — Senkron generatör analitik tasarım ana kaydı

**Durum:** Ön tasarım, 30 Kasım 2026. Bu kayıt güncel Boduroğlu hesaplarından derlenmiştir; eski R06–R11 sayısal sonuçları yeni analitik sonuçların yerine geçirilmemiştir. Tam A–J hesap defteri değildir.

## 1. Kaynaklar
- Kullanıcının bu konuşmada paylaştığı B, C.c ve E bölümü metinleri.
- `Pasted text.txt`: F.b.1–F.b.4, oluk geometrisi ve dağılma reaktansları.
- `Pasted text(1).txt`: F.c.1, sürekli rejim reaktansları.
- `Pasted text (2).txt`: J.a–J.b.1, I bölümünden aktarılan toplam kayıp.
- Önceki hesap sohbetinden erişilen F.c.2α özeti: geçici reaktans. Bu bölümün tam türetimi elde değil.
- Dersin anma verileri ve önceki proje kayıtları: yalnız yeni metinle çelişmeyen ortak parametreler için.

## 2. Ana parametreler

| Parametre | Sembol | Değer | Birim | Durum / kaynak |
|---|---|---:|---|---|
| Görünür güç | S_n | 2650 | kVA | Anma |
| Hat gerilimi | U_n | 6300 | V | Anma |
| Aktif güç | P_n | 2120 | kW | S_n cosφ |
| Frekans | f | 50 | Hz | Anma |
| Devir | n_n | 250 | rpm | Anma |
| Güç faktörü | cosφ | 0.8 | — | Anma |
| Faz sayısı | m | 3 | — | Anma |
| Çift kutup sayısı | p | 12 | — | Anma |
| Hat akımı | I_n | 242.853685 | A | S_n/(√3 U_n) |
| Faz gerilimi | U_0 | 3637.3067 | V | Y bağlantısı eşdeğeri |
| Empedans bazı | Z_base | 14.9773585 | Ω | U_n²/S_n |
| Faydalanma katsayısı | C | 4.5 | kitap birim sistemi | B, ön seçim |
| Başlangıç elektriksel yükleme | A_n | 500 | A/cm | B, ön seçim |
| Sargıya göre elektriksel yükleme | A_a | 441.55 | A/cm | Türetilen, F.c.2 özeti |
| Başlangıç kutup ortası endüksiyonu | B_δ | 0.85 | T | B, ön seçim |
| Sonraki kutup ortası endüksiyonu | B_δ | 0.88 | T | E, yuvarlatılmış çalışma değeri |
| Stator iç çapı | D | 2521 | mm | C.c |
| Stator dış çapı | D_dış | 2951 | mm | C.c, (84) |
| Rotor kutup tepe çapı | D_r | 2511 | mm | D−2δ |
| Fiziksel minimum hava aralığı | δ | 5 | mm | D/E |
| Stator toplam eksenel boyu | L | 390 | mm | C/J |
| Kanallar hariç demir paketi | L_Fe | 330 | mm | C.c |
| Fiktif eksenel boy | L_i | 372.86 | mm | C.c/F.c |
| Demir doldurma katsayısı | k_Fe | 0.91 | — | C.c |
| Stator paket sayısı | — | 7 | — | J.a |
| Radyal kanal sayısı | — | 6 | — | J.a |
| Kanal genişliği | — | 10 | mm | J.a |
| Oluk sayısı | N | 180 | — | F.b |
| Oluk genişliği | b_o | 18 | mm | F.b |
| Oluk derinliği | h_o | 105 | mm | F.b |
| Boyunduruk yüksekliği | h_b | 110 | mm | C.c |
| Kutup adımı | τ_p | 330 | mm | C/F, yuvarlatılmış |
| Oluk adımı | — | 44 | mm | πD/N, yuvarlatılmış |
| Kutup/faz başına oluk | q | 2.5 | — | F.b |
| Bobin adımı | y | 7 | oluk | F.b |
| Kirişlenme oranı | y/τ_p | 0.93333 | — | F.b, adımlar aynı birimde |
| Bobin başına tur | — | 8 | tur | F.b |
| Faz başına paralel kol | a | 2 | — | F.b |
| Kol başına seri tur | w_a | 240 | tur | F.b |
| Sargı faktörü | ξ_a | 0.95144 | — | F.c |
| Aktif iletken sayısı | Z_a | 2880 | — | F.b, (50) |
| Oluk başına aktif iletken | z_o | 16 | — | F.b, (51) |
| Oluk başına kısmi iletken | — | 32 | — | F.b |
| Kısmi iletken kesiti | — | 3×5 | mm | F.b |
| Yalıtılmış kısmi iletken kesiti | — | 3.6×5.6 | mm | F.b, ön kabul |
| Aktif iletken bakır kesiti | q_cua | 30 | mm² | F.b/J |
| Paralel kol akımı | I_a | 121.425 | A | J, yuvarlatılmış |
| Akım yoğunluğu | s | 4.0475 | A/mm² | J.b |
| Ana kılıf kalınlığı | δ_k | 2.4 | mm | F.b, ön kabul |
| Ara şerit | δ_aş | 4 | mm | F.b, ön kabul |
| Genişlik işleme payı | δ_b | 1.2 | mm | F.b |
| Yükseklik işleme payı | δ_h | 1 | mm | F.b |
| Kama altı şerit | — | 0.5 | mm | F.b |
| Kama | — | 5 | mm | F.b, ön kabul |
| Gerekli oluk genişliği | — | 17.76 | mm | F.b, (65) |
| Gerekli oluk derinliği | — | 80.58 | mm | F.b, (66) + kama |
| İlave destek yüksekliği | — | 24.42 | mm | F.b, geçici yerleşim |
| Kutup örtme oranı | b_p/τ_p | 0.75 | — | F.c |
| Fiktif kutup örtme faktörü | α_i | 0.65 | — | C.c |
| Toplam faydalı kutup akısı | Φ_0 | 0.07038 | Wb | C.c, (43a) |
| Stator boyunduruk endüksiyonu | B_b | 1.065 | T | C.c, (83) |
| Carter katsayısı | k_c | 1.2066 | — | F.c güncel; eski 1.136512 kullanılmadı |
| Fiktif hava aralığı | δ′ | 6.033 | mm | F.c |
| İki hava aralığı MMK | 2V_δ | 8495 | A·sarım | E, (120), yuvarlatılmış |
| Boşta toplam MMK | Θ_m | 11210.7 | A·sarım | F.c.1, çift kutup esası kontrol edilmeli |

## 3. Reaktanslar ve alan katsayıları

| Parametre | Sembol | Değer | Birim | Durum |
|---|---|---:|---|---|
| Kirişlenme düzeltmesi | k_cu | 0.9625 | — | F.b, literatür yaklaşımı |
| Kirişlenme düzeltmesi | k_o | 0.95 | — | F.b |
| Eşdeğer iletken bölgesi | h_1 | 69.28 | mm | F.b, yaklaşık |
| Eşdeğer oluk ağzı bölgesi | h_2 | 32.82 | mm | F.b, yaklaşık |
| Oluk dağılma katsayısı | λ_σo | 2.967 | — | F.b |
| Oluk dağılma iletkenliği | Λ_o | 44.25 | cm | F.b |
| Diş başı dağılma iletkenliği | Λ_db | 2.5422 | cm | F.b |
| Bobin başı dağılma iletkenliği | Λ_bb | 26.845 | cm | F.b |
| Oluk dağılma reaktansı | X_σo | 1.677 | Ω | F.b |
| Diş başı dağılma reaktansı | X_σdb | 0.096 | Ω | F.b |
| Bobin başı dağılma reaktansı | X_σbb | 1.017 | Ω | F.b |
| Toplam dağılma reaktansı | X_σa | 2.791 | Ω | F.b, (154) |
| Toplam dağılma endüktansı | L_σ | 8.884 | mH | F.b, (153) |
| Esas referans reaktansı | X_ah | 21.27 | Ω | F.c, (155) |
| İdeal referans endüvi endüksiyonu | B_δ | 1.300 | T | F.c, (158), boşta rotor alanı değil |
| Referans manyetik iletkenlik | Λ_hy | 8.656e-7 | H | F.c, (159) |
| Endüvi döner MMK | Θ_a | 12481.5 | A·sarım/çift kutup | F.c, (201) |
| Boyuna alan faktörü | k_d | 0.84 | — | Kitap örneğinden geçici kabul |
| Enine alan faktörü | k_q | 0.39 | — | Kitap örneğinden geçici kabul |
| Boyuna endüvi reaktansı | X_ad | 18.495 | Ω | F.c, doymamış ön hesap |
| Enine endüvi reaktansı | X_aq | 8.587 | Ω | F.c, ön hesap |
| Boyuna senkron reaktans | X_d | 21.286 | Ω | F.c |
| Enine senkron reaktans | X_q | 11.378 | Ω | F.c |
| Boyuna senkron reaktans p.u. | x_d | 1.4212 | — | F.c |
| Enine senkron reaktans p.u. | x_q | 0.7596 | — | F.c, yuvarlatılmış |
| Geçici boyuna reaktans | X′_d | 5.16 | Ω | Eski sohbetten yeni hesap özeti, türetim eksik |

## 4. Termal hesap ve kayıplar

| Parametre | Değer | Birim | Durum |
|---|---:|---|---|
| Toplam kayıp | 114.915 | kW | J girişinde I bölümünden aktarılmış; bileşenleri eksik |
| Verim | 94.8582 | % | P_out/(P_out+ΣP_k); toplam kaybın aynı sistem sınırına ait olması koşuluyla |
| Soğutma | Cebri hava, radyal kanallar | — | J.a, fan türü kesin değil |
| Giriş havası | 40 | °C | J.a, geçici |
| Bakır özgül direnci (75 °C) | 0.0212745 | Ω·mm²/m | J.b |
| İletken paketi doldurma oranı | 0.7440 | — | J.b |
| Hacimsel ısı üretimi | 0.2593 | W/cm³ | J.b, (304), DC kayıp |
| Isı iletkenliği düzeltme katsayısı | 7.7778 | — | J.b, (306) |
| Bobin bileşke ısıl iletkenliği | 1.944 | W/(m·K) | J.b, (305), geçici |
| Kılıf ısıl iletkenliği | 0.22 | W/(m·K) | J.b, örnek malzeme |
| Bobin içi maksimum sıcaklık farkı | 2.09 | K | J.b |
| Bobin içi ortalama sıcaklık farkı | 1.39 | K | J.b, (302) |
| Kılıf sıcaklık farkı | 15.84 | K | J.b, (291) |
| Merkez–kılıf dışı sıcaklık farkı | 17.93 | K | J.b, toplam makine sıcaklık artışı değil |

## 5. Kontrol ve açık noktalar
- F.c metninde x_ad=0.12349 satırı ondalık basamak hatasıdır. X_ad/Z_base≈1.23486; sonraki X_d hesabı doğru mertebeyi kullanmıştır.
- k_c=1.2066 ve δ=5 mm için δ′=6.033 mm; 2V_δ≈8494.46 A·sarım. Eski k_c=1.136512 ile sonuç ≈8001 A·sarım olur. Açık oluk geometrisine göre Carter yeniden doğrulanacak.
- Boşta MMK ile stator MMK için kutup/çift kutup ve tur/iletken konvansiyonu çözücüye aktarılmadan kesinleştirilecek.
- Φ_0≈0.070381 Wb; B_b≈1.0653 T; D_dış=2951 mm aritmetik olarak tutarlı.
- 500 A/cm ve 441.55 A/cm başlangıç ve gerçekleşen değerlerdir. C ve EMK hesabıyla kapanış kontrolü yapılacak.
- Fiktif eksenel boy 372.86 mm, fiziksel paket boyu 390 mm ve kanalsız paket 330 mm farklı büyüklüklerdir; FEM modelinde ayrı ele alınacak.
- k_d, k_q ve oluk dağılma geometrisi geçici. X_d/X_q sonuçları ön tasarım, bağımsız doğrulama değil.
- D bölümünün ayrıntılı kutup profili, kutup çekirdeği boyutları ve rotor boyunduruğu; E bölümünün bütün B–H/MMK tablosu; F.a ve F.c.2–5 tam sonuçları; G ve H; I kayıp bileşenleri; J.b.2–J.d henüz tam kaynak metniyle elde değil.
- Rotor bobini turu, akımı, kesiti ve fiziksel pencere son güncel H bölümünden gelmeden eski R10 değerleriyle doldurulmayacak.
- Çizim ve simülasyon dosyası henüz üretilmedi. İlk iş stator 2D kesiti, ardından rotorun güncel boyutları ve sargı yerleşimi; sonrasında RMxprt/FEMM/Maxwell karşılaştırması.
