# Maxwell boşta çalışma sonuçları

`Br_Airgap_NoLoad.csv` referans çözümün, `Br_Airgap_OCC.csv` ise on uyartım noktasının radyal alan verilerini içerir. Çevrenin ilk ve son örneği çakışır. Fourier dönüşümü 3600 bağımsız örnekte yapılır. 24 kutup için 12. mekanik uzay harmoniği elektriksel temel bileşendir.

## Tekrar hesaplama

Proje kökünde Python, NumPy, pandas ve Matplotlib ile çalıştırın.

```sh
python Maxwell/Manual/Scripts/recompute_maxwell.py
```

Betik Maxwell’i çalıştırmadan CSV verilerinden harmonik tablosunu, JSON özetini, OCC tablosunu ve üç SVG grafiği yeniden üretir. 56.78146 A için temel hat EMK tahmini 7106.35 V’tur. 6300 V için 47.59 A değeri 40 ve 50 A arasındaki doğrusal enterpolasyondan gelir.

## Maxwell modelini yeniden çözme

`SG_Maxwell_Manual.aedt` içindeki `SG_Magnetostatic` tasarımında `Setup_NoLoad` kullanılmıştır. Dosyada sonradan eklenen 0.5 mm uzunluk kısıtı etkindir. Referans koşullarına dönmek için yalnızca `Mesh > airgap` işlemini devre dışı bırakın. Fiziksel hava aralığını (5 mm), `Airgap_Probe` ölçüm çemberini ve 10 mm stator ve kutup ağ ayarlarını koruyun. Ek 0.5 mm kısıtı ile tamamlanmış ayrı bir çözüm bulunmamaktadır.

Yakınsama tablosunda 109242 üçgen, dışa aktarılan .mstat kaydında 109044 eleman bulunuyor. Farkın kaynağı doğrulanmadı. Enerji yakınsaması yerel alanın ağ duyarlılığını tek başına doğrulamaz. `NoLoad_Field_Plot_Maxima.csv` içindeki H değeri yalnızca rotor boyunduruğuna aittir.
