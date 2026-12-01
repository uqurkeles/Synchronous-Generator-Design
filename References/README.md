# Kaynaklar

Boduroğlu, Elektrik Makinaları Dersleri, Cilt III, Kısım 2, ikinci baskı. Kitap sayfa numaraları raporda belirtilir.

## Orijinal Şekil 1, 3–10 ve Cetvel 2–3'ü kişisel rapora eklemek

Kitabın 129 sayfalık PDF sürümünü kendi bilgisayarında sakla. Proje kök dizininde:

```powershell
python -m pip install pymupdf
python References/extract_book_figure.py "C:\\kitaplar\\Senkron Mak Kitap (Hesap Kısmı)-1_compressed.pdf"
cd Documentation
quarto preview Design_Report.qmd --to typst
```

PDF yolunu kendi dosyana göre değiştir. Üretilen PNG'leri açıp grafiğin eksenlerinin ve açıklamasının kesilmediğini kontrol et. Ham PDF ve yerel tarama görseli açık GitHub deposuna yüklenmez. Görsel mevcut değilse rapor kaynak ve sayfa bilgisiyle açılır. Kesim koordinatları önizleme üzerinden belirlenmiştir, gerçek PDF üzerinde burada test edilmemiştir.
