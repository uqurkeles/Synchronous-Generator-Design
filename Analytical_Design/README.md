# Parametrik analitik model

Güncel rapor `Documentation/Design_Report.qmd` dosyasındadır. `calculation_index.csv` içindeki satır numaraları v0.47 sabit commit 2820c8fbe208575e593cffff44c2224d79639a25 sürümüne aittir. Güncel raporda HESAP kimliğiyle arama yapılabilir.

Python 3.10+ standart kütüphane; ek paket yok. Depo kökünden:

```powershell
python Analytical_Design/design_model.py
python Analytical_Design/design_model.py --channel-speed 15 --case margin --output results.json
python Analytical_Design/design_model.py --geometry-only
python -m unittest discover -s Analytical_Design -v
```

Model, 24 kutup ve 180 oluklu mevcut tasarım için hazırlanmıştır. Geometri mm, termik denklemler SI birimleriyle tanımlıdır. `parameters.json` tasarım girişlerini, `baseline_v047.json` önceki modelin sabit referansını içerir. `design_model.py` ilk termik hesabı yeniden üretir. Güncel elektriksel ve termik hesap için `coupled_model.py` kullanılmalıdır.

197 hesap kaydının tamamı indekste bulunur. Kod, parametrik olarak yeniden hesaplanan adımları kapsar. 130 °C rotor sıcaklığı sınırı modelde kullanılan bir tasarım ölçütüdür. Testler hesap tutarlılığını kontrol eder.

## E: boşta manyetik devre

`python Analytical_Design/magnetic_model.py` ile 6300 V boşta nokta hesaplanır. `--B-gap 0.88`, `--gap-mm 6` ve `--occ --output occ.json` seçenekleri vardır. Yaklaşık B–H düğümleri `bh_approximate.json` içindedir. HESAP-060–074 yeniden hesaplanır. Alan ve sargı faktörleri mevcut düzen için sabit kabul edilir.

## F: direnç ve reaktans

`python Analytical_Design/electrical_model.py` mevcut H adayına göre DC direnç, iki oluk modeli, doymamış dq, koşullu geçici ve ampirik amortisör sonuçlarını hesaplar. `--slot-model layers`, `--temperature 130`, `--gap-mm 6 --steady-only` seçenekleri vardır. Gerçek damper direnci olmadan alt geçici zaman sabitleri null olarak kalır.

## G–H: yükte uyarma

`python Analytical_Design/excitation_model.py` nominal yükü hesaplar. `--leading`, `--load 0.5`, `--voltage 6615`, `--rotor-temperature 130`, `--sweep` seçenekleri var. `--sweep voltage` anma geriliminin ±%5 noktalarını, `--sweep load` seçilen gerilimde 21 yük noktasını hesaplar. Model mevcut geometriyle sınırlıdır. Yaklaşık genişletilmiş B–H verisi ve DC stator direnci kullanılır.

## I: kayıplar ve verim

`python Analytical_Design/loss_model.py` nominal 75 °C bütçesini hesaplar. `--load 0.5`, `--leading`, `--iron-method combined`, `--stator-temperature 80 --rotor-temperature 115`, `--fan-W 5000`, `--sweep --output loss_curve.json` seçenekleri var. Doğrudan ve birleşik demir kayıpları alternatif. KR sıcaklıktan bağımsız kabul edilir ve G DC fazör modeli korunur.

## Ortak E–J çözümü

`python Analytical_Design/coupled_model.py` nominal ortak çözüm. `--margin 0.05`, `--voltage 6615 --margin 0.05`, `--include-metal-air`, `--load 0.5`, `--sweep --output coupled_sweep.json` seçenekleri var. Üç ayrı sıcaklık, 1/255 katsayısı ve I–J enerji kapanışı kullanılır. Eski `design_model.thermal` korunur. Gerçek fan ve malzeme, FEM/CFD, sıcak nokta ve mekanik doğrulama açık.
