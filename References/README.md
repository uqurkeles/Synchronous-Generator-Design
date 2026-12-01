# Kaynaklar

Boduroğlu, Elektrik Makinaları Dersleri, Cilt III, Kısım 2, ikinci baskı. Kitap sayfa numaraları raporda belirtilir.

## Orijinal kitap görsellerini kişisel rapora eklemek

Kitabın 129 sayfalık PDF sürümünü kendi bilgisayarında sakla. Proje kök dizininde:

```powershell
python -m pip install pymupdf
python References/extract_book_figure.py "C:\kitaplar\Senkron Mak Kitap (Hesap Kısmı)-1_compressed.pdf"
cd Documentation
quarto preview Design_Report.qmd --to typst
```

PDF yolunu kendi dosyana göre değiştir. Üretilen PNG'leri açıp grafiğin eksenlerinin ve açıklamasının kesilmediğini kontrol et. Ham PDF ve yerel tarama görseli açık GitHub deposuna yüklenmez. Görsel mevcut değilse rapor kaynak ve sayfa bilgisiyle açılır. Kesim koordinatları önizleme üzerinden belirlenmiştir, gerçek PDF üzerinde burada test edilmemiştir.

## Kaynak görseli kontrolü (v0.9)

A.a–C.b.1 için Şekil 1, 3–10, Cetvel 2–3 ve denklem (39) kaynak kesiti tanımlıdır. Kullanılmayan Şekil 2 (yuvarlak rotorlu makineler) ve Cetvel 4–6 (bizim sargı düzenine doğrudan uygulanmayan tablolar) dahil edilmemiştir. Kesimler sayfa önizlemelerine göre genişletildi; ham PDF bu ortamda erişilebilir olmadığından gerçek PNG ve PDF çıktısı kontrol edilmedi. Betik tek çalıştırmada tüm kesitleri günceller. Yeni PNG'leri kişisel bilgisayarında açıp başlık ve eksenlerin tam göründüğünü kontrol et. Raporun filtresi mevcut PNG'leri otomatik ekler.

C.b.2 için Şekil 11–15 (basılı s. 24–27) kesimleri eklendi. Ham PDF erişimi olmadığından bu kesimlerin gerçek çıktısı doğrulanmadı.

C.b.3: Şekil 16 kesimi eklendi. Ham dosya aktarımı tekrar denenmiş ancak kaynak için yetkili ham dosya aktarım yolu bulunmamıştır. PDF doğrudan konuşmaya yüklenirse gerçek kesimler yeniden denenebilir.

## v0.12 — ham PDF doğrulaması

Kullanıcının doğrudan yüklediği PDF'den 18 gerçek kaynak PNG'si çıkarıldı ve görsel olarak kontrol edildi. Yerel ZIP paketini proje köküne açmak yeterlidir. Açık depoya kitap taramaları eklenmedi; kesim betiği güncellendi. Quarto render doğrulaması henüz yapılmadı.
