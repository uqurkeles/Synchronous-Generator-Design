# Kaynaklar

Boduroğlu, Elektrik Makinaları Dersleri, Cilt III, Kısım 2, ikinci baskı. Her alıntıda şekil/cetvel numarası ve basılı sayfa belirtilir.

## Kitap görselleri

Rapor, gerekli kaynak kesitlerini Documentation/Figures/Private/ klasöründen doğrudan kullanır. Klasör adı mevcut rapor bağlantılarıyla uyumluluk için korunmuştur. Kullanıcının isteğiyle gerekli alıntıların Git'e eklenmesine izin verilir; kitabın tamamı depoya eklenmez. Açık paylaşım için kaynak sahibinin hakları gözetilmelidir.

v0.12 için 18 PNG ham PDF'den çıkarılmış ve kontrol edilmiştir. Görsel paketinin GitHub'a aktarılması henüz tamamlanmamıştır. Paketi proje köküne açtıktan sonra:

```powershell
git add Documentation/Figures/Private/*.png
git commit -m "Add referenced Boduroglu figures"
git push
```

Yeni bölümlerde gerekirse orijinal PDF'den yeni kesitler üretmek için References/extract_book_figure.py kullanılabilir. PDF render doğrulaması henüz yapılmadı.
