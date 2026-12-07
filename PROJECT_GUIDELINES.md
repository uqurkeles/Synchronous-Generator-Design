# Proje çalışma kuralları

Bu ders Türkçe olduğu için ana rapor Türkçe yazılır. Dil doğal, anlaşılır ve teknik olmalı; yapay akademik ifadelerden kaçınılır. Hesaplar Boduroğlu'nun Bölüm I A–J sırasıyla yeniden yapılır; eski dosyalar karşılaştırma içindir.

Her adımda neyi hesapladığımız, fiziksel gerekçesi, kitabın basılı sayfası, orijinal denklem numarası, semboller ve indisler, sayısal yerine koyma, sonuç ve tasarım etkisi gösterilir. Kitaptan alınan bağıntılar ile raporda türetilen bağıntılar açıkça ayrılır. Okunamayan indis ya da grafik değeri tahminle kesinleştirilmez. Tasarım kabulleri ve sonuçlar birbirinden ayrılır.

Raporun ana dosyası Documentation/Design_Report.qmd. Quarto + Typst, A4, varsayılan font, numaralı başlıklar ve önceki tablo düzeni korunur. Geometrik kavramlar çizimlerle, sayısal ilişkiler grafiklerle anlatılır. Kitap şekli/cetveli kullanıldığında orijinal numara ve sayfa yazılır. Kendi çizimlerimiz kaynak görseli gibi sunulmaz. Kullanıcı gerekli orijinal kitap şekillerinin raporda kullanılmasını ve kaynak kesitlerinin depoya eklenmesini ister. Şekil/cetvel numarası ve sayfa belirtilir; ham kitap PDF'si depoya konmaz. Açık paylaşımda kaynak sahibinin hakları gözetilir.

Her tamamlanan hesap grubu GitHub'a anlamlı bir commit ile eklenir. Henüz çalışılmamış bölümlere eski sayısal sonuçlar otomatik taşınmaz. Simülasyon ve ölçümler gerçekten yapılmadan tamamlandı denmez.

Önceki analitik tasarımdaki seçimler yeniden hesaplanarak kontrol edilir. Matematiksel veya fiziksel hata yoksa aynı kabuller korunur. Değişiklik gerekli olduğunda eski ve yeni değer, gerekçe ve etkilenen hesaplar açıkça yazılır; eski sonuca ulaşmak için formül ya da veri değiştirilmez. Öğretici görseller her bölümde artırılır; hesap grafikleri ve kavramsal çizimler gerçek FEM verilerinden ayrılır.

Sohbette hesapları öğretmek için kullanılan açıklayıcı çizimler, karşılaştırma grafikleri ve ölçü şemaları da ilgili rapor bölümünde yer almalı. Etkileşimli sohbet grafikleri rapor için aynı verilerle statik SVG olarak hazırlanır. Kullanıcı yalnızca git pull çalıştırır; tüm dosyalar ve commit işlemleri depoda tamamlanır.

Kullanıcının 1 Aralık 2026 güncellemesi: rapor bizzat ders defteri olarak kullanılacak; yeni bölümlerde ayrı “Defterine yaz” başlığı veya tekrarlı not kutusu kullanılmayacak. Öğretici anlatım ve hesaplar doğrudan bölümde bulunacak.


2 Aralık 2026 güncellemesi: Rapor bir ders defteridir. Doğal Türkçe ve birinci tekil/çoğul kişiyle, önce neyi niçin hesapladığımızı açıklayarak ilerle. Cümlelerde noktalı virgül ve uzun çizgi kullanma. Sembolleri tanımla, kitap formüllerini ve sonuçları koru. Blok denklemleri mutlaka çift dolar işaretli ayrı satırlarla yaz. Her commit öncesi denklem ve görsel yolu kontrolü yap, PDF render sonucunu doğrulamadan tamamlandı deme.

## 7 Aralık 2026 — Maxwell çalışma kollarının senkronizasyonu

İki çalışma oturumunun ortak proje kaydı GitHub main dalıdır. Her oturum başında ROADMAP.md ve ilgili Maxwell/Manual/README.md veya Maxwell/Imported/README.md okunur. Oturum sonunda ilgili kolun ilerleme kaydı, sonraki somut adımı ve doğrulanmış kanıt bağlantıları güncellenir. Ortak tasarım değişiklikleri gerekçesiyle ana rapor ve ROADMAP dosyasına işlenir. Güncel kayıt okunmadan eski metinle dosya üzerine yazılmaz. Manual model bağımsız çizilir; Imported mevcut aktarımı kullanır. Diğer kolun dosyaları gereksiz yere değiştirilmez. Önceki dosyalar yerinde korunur. Gerçek analiz veya PDF render yapılmadıysa yapılmış gibi kaydedilmez.

## 7 Aralık 2026 — Eşzamanlı çalışma ve güvenli commit protokolü

Bu protokol iki Maxwell oturumunun aynı anda main dalında çalışabilmesi içindir. Ayrı Git dalları açılmayacak. Aşağıdaki sahiplik kuralları asistanların iş akışı kurallarıdır, GitHub tarafından teknik erişim kısıtlaması olarak uygulanmış değildir.

| Dosya / alan | Manual oturumu | Imported oturumu |
|---|---|---|
| Maxwell/Manual/ (model, sonuç, görsel, çalışma kaydı) | Yazma | Okuma |
| Maxwell/Imported/ (model, sonuç, görsel, çalışma kaydı) | Okuma | Yazma |
| Analytical_Design/, AutoCAD/, RMxprt/, FEMM/ ve eski Maxwell dosyaları | Okuma | Okuma |
| ROADMAP.md, PROJECT_GUIDELINES.md, ana README ve Documentation/Design_Report.qmd | Ortak, kontrollü | Ortak, kontrollü |

Rutin ilerleme yalnız ilgili kolun klasörüne yazılır. Her kol kendi öğretici rapor metnini, görsellerini ve hesap/sonuç kayıtlarını kendi klasöründe hazırlayabilir. Ortak rapora entegrasyon ve ROADMAP güncellemesi yalnız bir ana aşama tamamlandığında veya ortak karar değiştiğinde, aşağıdaki güvenli protokolle yapılır. Ortak analitik tasarım parametreleri ancak gerekçeli ve kullanıcıyla kararlaştırılmış tasarım değişikliği kapsamında güncellenir.

### Her GitHub yazma işlemi için zorunlu protokol

1. main dalının güncel commit SHA değerini oku. Düzenlenecek dosyaları ve ağacı bu SHA üzerinden oku. İstenen değişiklikleri yalnız gerekli dosyalarda hazırla.
2. Commit öncesinde main başını tekrar kontrol et. Baş değişmişse son sürümü oku. Diğer oturumun değişikliklerini koruyarak yalnız kendi düzenlemelerini yeniden uygula. Eski tam dosya veya ağaç üzerinden devam etme.
3. Git data API kullanılıyorsa yeni ağacı güncel ana ağacı temel alarak oluştur, commit'in ebeveyni güncel main commit'i olsun. Dalı yalnız fast-forward güncelle (force=false); mevcut başın beklenen SHA ile eşleşmesini kontrol et. Dosya içerik API'si kullanılıyorsa güncel blob SHA ile güncelle, değişmiş SHA veya çakışma hatasını geçersiz kılma. Birlikte değişmesi gereken dosyalar tercihen tek commit'te güncellenir.
4. Yarış nedeniyle güncelleme reddedilirse güncel main'i tekrar oku ve değişiklikleri yeniden birleştir. Aynı dosyanın farklı bölümlerindeki değişiklikleri koru. Aynı bölümde uyuşmayan değişiklikler veya ikili AEDT dosyasında çakışma varsa otomatik üzerine yazma; sorunu ve iki seçeneği kullanıcıya bildir. Tekrar denemeler sınırlı olsun; çözülmeyen çakışmada dur.
5. Başarılı commit sonrası main ve değişen dosyaları yeniden oku, ilgili güncellemenin gerçekten yayımlandığını doğrula. Commit SHA ve değişen dosyaları bildir. Arada başka commit geldiyse kendi commit'inin main geçmişinde kaldığını ve içeriğin korunduğunu kontrol et.

Force push, geçmişi yeniden yazma, diğer kolun dosyalarını silme, eski bir ağaçtan bütün depoyu yeniden kurma ve çakışmayı gizleme yasaktır. Diğer kolun normal ilerlemesini geri alma. Sonuç dosyalarını birbirinden ayır; ortak dosyalarda mevcut kayıtları silmeden küçük, yerel değişiklik yap.

Bu yöntem aynı anda commit atılması ihtimalini ortadan kaldırmaz, ancak güncel olmayan yazının sessizce diğer çalışmanın üzerine yazılmasını önlemeyi amaçlar. GitHub'ın standart fast-forward denetimi son güvenlik katmanıdır. Kullanıcı main üzerinden git pull ile çalışmaya devam eder.
