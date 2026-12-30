# Statik rotor eksantrikliği (MAX-006)

## Model ve çalışma koşulları

Rotor ve stator merkezleri çakıştığında karşılıklı kutupların manyetik çekme kuvvetleri birbirini dengeler. Rotor gövdesini, kutupları ve uyartım sargılarını birlikte +X yönünde kaydırarak bu simetriyi bozduk. Stator sabit, stator akımı sıfır ve uyartım akımı 56,78146 A'dir. 360° Maxwell 2D magnetostatik modeli, 103 sarım/kutup ve 372,857 mm etkin derinlik ile beş ayrı çalışma noktasında çözüldü.

Nominal kutup tepesi hava aralığı $\delta_0=5$ mm, rotorun merkez kayması $e$ ve bağıl eksantriklik $\varepsilon=e/\delta_0$ olarak tanımlanır. İdeal dairesel zarf için ilk mertebe yaklaşımı:

$$
\delta(\theta)\simeq\delta_0-e\cos\theta
$$

2 mm kaymada dar ve geniş taraftaki ideal aralıklar 3 ve 7 mm olur. Gerçek çıkık kutup profilini bu denklemle değiştirmedik. %40 eksantriklik bir test noktasıdır, izin verilen mekanik tolerans değildir.

## Dengesiz manyetik çekme kuvveti (UMP)

| Kayma (mm) | Eksantriklik (%) | Fx (kN) | Fy (N) |
|---:|---:|---:|---:|
| 0 | 0 | -0,000019 | -0,019 |
| 0,5 | 10 | 24,929 | -23,847 |
| 1 | 20 | 49,805 | -3,067 |
| 1,5 | 30 | 74,751 | -2,899 |
| 2 | 40 | 100,124 | 13,954 |

![Rotor kaymasına karşı Maxwell çözümünden elde edilen X yönündeki net kuvvet.](../../Documentation/Figures/01_UMP.svg){width=90%}

Dar aralıkta relüktans azalır ve alan yoğunlaşır. Manyetik gerilme alanın karesiyle ilişkili olduğundan karşılıklı kutupların kuvvetleri artık dengelenmez. Merkezdeki net kuvvet yaklaşık 0,027 N iken 2 mm kaymada X bileşeni 100,124 kN olur. Y bileşeni eksantrik noktalarda X bileşeninin %0,10'undan küçüktür. 0–2 mm aralığında sekant gradyanı:

$$
k_m=\frac{100{,}124-(-0{,}000019)}{2}
\simeq50{,}062\ \mathrm{kN/mm}
$$

Bu kuvvet kaymanın yönünde arttığından mekanik geri çağırıcı rijitliği azaltır. Doğrusal regresyon eğimi 50,014 kN/mm ve $R^2=0{,}999986$ bulunmuştur. Bunlar sabit rotor konumu ve boşta çalışma sonuçlarıdır; yatak reaksiyonu veya dinamik kararlılık hesabı değildir.

## Alan dağılımı ve uzaysal harmonikler

Stator merkezine göre sabit 1,258 m yarıçaplı çemberde 0,1° adımla 3600 örnek alındı. Global Kartezyen alan bileşenlerinden radyal ve teğetsel bileşenler hesaplandı:

$$
B_r=B_x\cos\theta+B_y\sin\theta,\qquad
B_\theta=-B_x\sin\theta+B_y\cos\theta
$$

Merkezde ve 2 mm kaymada tepe alan sırasıyla 1,213 T ve 1,421 T, tepe radyal gerilme 575 kPa ve 804 kPa olarak elde edildi. 24 kutuplu makinenin elektriksel temel bileşeni bir mekanik turda 12. uzaysal mertebedir. Eksantriklik alanı birinci uzaysal mertebede modüle ettiğinden 11 ve 13. yan harmonikler oluşur. Temel alan yaklaşık aynı kalırken yan bantlar büyür.

## Maxwell gerilme tensörü ile kuvvet kontrolü

Hava bölgesinde radyal ve teğetsel manyetik gerilme bileşenleri:

$$
t_r=\frac{B_r^2-B_\theta^2}{2\mu_0},\qquad
t_\theta=\frac{B_rB_\theta}{\mu_0}
$$

Çember üzerindeki gerilmeler Kartezyen doğrultulara dönüştürülüp etkin derinlikle integre edilerek net kuvvetler elde edildi:

$$
F_x=RL\int_0^{2\pi}(t_r\cos\theta-t_\theta\sin\theta)\,d\theta
$$

$$
F_y=RL\int_0^{2\pi}(t_r\sin\theta+t_\theta\cos\theta)\,d\theta
$$

X yönünde Maxwell Rotor_Force raporu ile aynı FEM alanından yapılan integral arasında en fazla %1,37 fark bulundu. Bu, iki hesap yönteminin tutarlılığıdır; bağımsız deneysel doğrulama değildir. Basit birinci mertebe analitik modelde kuvvet gradyanı 125,19 kN/mm, FEM'de 50,06 kN/mm; %20 eksantriklikte basit model yaklaşık 2,51 kat yüksek kuvvet verir. Gerçek çıkık kutup geometrisi, oluklar, doğrusal olmayan manyetik devre ve teğetsel alan basit modelde ihmal edilmiştir; fark tek bir nedene atfedilemez.

## Değerlendirme ve sınırlar

Bu çalışma rotor merkezleme hatasının alan dağılımı, uzaysal yan harmonikler ve net manyetik kuvvet üzerindeki etkisini gösterir. Literatürdeki statik eksantriklik mekanizmasıyla nitel uyum gözlenmiştir. Amortisör sargısı ve paralel stator kollarındaki dolaşım akımları magnetostatik modelde çözülmedi. Yerel mesh yakınsaması ve rotor çeliğinin B–H uyarısı henüz kapatılmadı. Dinamik rotor hareketi, sıcaklık, mil ve yatak rijitliği ayrıca incelenmelidir; bu sonuçla güvenli montaj toleransı belirlenemez.

Kaynak: 16 Aralık 2026 tarihli MAX-MAN-006 açıklamalı analiz raporu (ECC_Rapor.pdf). Aşağıdaki literatür kaynakları bu çalışmada kullanılan rapordan alınmıştır: Perers vd., DOI 10.1109/TMAG.2007.903275; Zhang vd., DOI 10.3390/pr11030899; Wallin vd., IEEE Transactions on Magnetics 47(12), 4827–4833, 2011; Wallin vd., DOI 10.1109/TMAG.2013.2259633.

Sayısal özet: [force_summary.csv](force_summary.csv). Native model ve iki tamamlanmış dışa aktarım arşivi bu klasörde bulunur. İlk eksik dışa aktarım Git geçmişinde kaldı.

## Özgün çalışma dosyaları

- [Açıklamalı 18 sayfalık PDF raporu](ECC_Rapor.pdf)
- [Quarto kaynak dosyaları ve özgün grafikler](ECC_Quarto.zip)

16 Aralık 2026 tarihli özgün dosyalar değiştirilmeden arşivlenmiştir. ZIP içinde ECC_Report.qmd, özgün alan/kuvvet grafikleri ve açıklamalar vardır; native AEDT veya ham alan CSV dosyaları bulunmaz.


## Kuvvet ve harmonik kontrolü

Depo kökünde NumPy ile `python Maxwell/Eccentricity/check_forces.py` çalıştırıldığında beş rotor konumunun hava aralığı alanları üzerinden gerilme tensörü integrali ve 11–13. mekanik harmonikler hesaplanır. Betik, açılmış alan dosyalarını veya depodaki v3 alan ve v2 kuvvet arşivlerini okuyabilir. Çıktı `Results/force_crosscheck.csv` dosyasıdır. Merkezli rotorda referans kuvvet sıfıra yakın olduğu için bağıl fark sütunu boş bırakılır.
