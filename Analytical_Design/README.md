# Parametrik analitik model — ilk çalışan kapsam

Kaynak: Documentation/Design_Report.qmd v0.47; hesap indeksi v0.47 sabit commit 2820c8fbe208575e593cffff44c2224d79639a25 satır numaralarına bağlıdır. Eski tasarım kayıtları önceki Git commitlerinde saklıdır; güncel parametreler parameters.json içindedir.

Python 3.10+ standart kütüphane; ek paket yok. Depo kökünden:

```powershell
python Analytical_Design/design_model.py
python Analytical_Design/design_model.py --channel-speed 15 --case margin --output results.json
python Analytical_Design/design_model.py --geometry-only
python -m unittest discover -s Analytical_Design -v
```

parameters.json: anma, seçilmiş geometri, termik varsayımlar ve henüz yeniden hesaplanmayan EM/kayıp referansları ayrı. Geometri mm, termik denklemler SI. Geometri değişirse E–I çözümü tamamlanmadığı için termik hesap bilerek engellenir. --parameters ile alternatif JSON okunabilir. Model sadece mevcut 24 kutup/180 oluk tasarımının termik dalı için geçerlidir. Geometri çıktısı CAD girdisi olacak; detaylı oluk ve pabuç profili henüz çizilmedi.

Kapsam: HESAP-001–003, 006, 011, 014–016, 018–020, 031–035, 048–052, 053–059'un ilgili geometrik türetimleri, 119, 162, 165, 187–189 ve 192–197'nin birleşik termik kısmı. 197 hesap indekslendi; tümü kodlanmış değildir. E–I manyetik devre, reaktans, yükte MMK, kayıp ve AC düzeltmeleri gelecek aşama. 130 °C kriteri yalnız koşullu model kontrolüdür. Testler gerçek FEM/CFD veya deney değildir.

`baseline_v047.json` dondurulmuş referanstır; tasarım denemeleri için `parameters.json` veya ayrı JSON düzenlenir. Varsayılan parametre dosyası değiştirilse bile eski EM/kayıp değerleriyle termik hesap engellenir.

## E: boşta manyetik devre

`python Analytical_Design/magnetic_model.py` ile 6300 V boşta nokta hesaplanır. `--B-gap 0.88`, `--gap-mm 6` ve `--occ --output occ.json` seçenekleri vardır. Yaklaşık B–H düğümleri `bh_approximate.json` içindedir. HESAP-060–074 yeniden hesaplanır. Alan ve sargı faktörleri mevcut düzen için sabit kabul edilir. Yükte uyarma ve F–I henüz yeniden hesaplanmadığından termik koruma sürer.

## F: direnç ve reaktans

`python Analytical_Design/electrical_model.py` mevcut H adayına göre DC direnç, iki oluk modeli, doymamış dq, koşullu geçici ve ampirik amortisör sonuçlarını hesaplar. `--slot-model layers`, `--temperature 130`, `--gap-mm 6 --steady-only` seçenekleri vardır. Gerçek damper direnci olmadan alt geçici zaman sabitleri null olarak kalır. F–I termik koruması devam eder.

## G–H: yükte uyarma

`python Analytical_Design/excitation_model.py` nominal yükü hesaplar. `--leading`, `--load 0.5`, `--voltage 6615`, `--rotor-temperature 130`, `--sweep` seçenekleri var. `--sweep voltage` anma geriliminin ±%5 noktalarını, `--sweep load` seçilen gerilimde 21 yük noktasını hesaplar. Model mevcut geometriyle sınırlıdır. Yaklaşık genişletilmiş B–H verisi ve DC stator direnci kullanılır. J henüz dondurulmuş kayıplarla çalışır.

## I: kayıplar ve verim

`python Analytical_Design/loss_model.py` nominal 75 °C bütçesini hesaplar. `--load 0.5`, `--leading`, `--iron-method combined`, `--stator-temperature 80 --rotor-temperature 115`, `--fan-W 5000`, `--sweep --output loss_curve.json` seçenekleri var. Doğrudan ve birleşik demir kayıpları alternatif. KR sıcaklıktan bağımsız kabul edilir ve G DC fazör modeli korunur. J henüz dondurulmuş referansla çalışır.

## Ortak E–J çözümü

`python Analytical_Design/coupled_model.py` nominal ortak çözüm. `--margin 0.05`, `--voltage 6615 --margin 0.05`, `--include-metal-air`, `--load 0.5`, `--sweep --output coupled_sweep.json` seçenekleri var. Üç ayrı sıcaklık, 1/255 katsayısı ve I–J enerji kapanışı kullanılır. Eski `design_model.thermal` korunur. Gerçek fan ve malzeme, FEM/CFD, sıcak nokta ve mekanik doğrulama açık.
