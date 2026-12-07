# 2,65 MVA Çıkık Kutuplu Senkron Generatör Tasarımı

İTÜ ELK 516 dersi kapsamında Boduroğlu'nun analitik hesap yöntemiyle yürütülen senkron generatör tasarım projesi. Analitik tasarım sırasıyla yeniden yapılıyor; sonrasında CAD ve elektromanyetik doğrulama yapılacak.

| Anma değeri | Değer |
|---|---:|
| Görünür güç | 2,65 MVA |
| Hat gerilimi | 6,3 kV |
| Frekans | 50 Hz |
| Devir | 250 dev/dak |
| Kutup sayısı | 24 |
| Güç faktörü | 0,80 |

Ana rapor: [Documentation/Design_Report.qmd](Documentation/Design_Report.qmd).

```powershell
cd Documentation
quarto preview Design_Report.qmd --to typst
```

[Çalışma kuralları](PROJECT_GUIDELINES.md) · [Çalışma planı](ROADMAP.md) · [Kaynaklar ve yerel kitap görselleri](References/README.md)

Önceki hesap kaydı Analytical_Design altında referans olarak korunur. CAD-000–006 ön tasarım teknik resimleri ve altı AutoCAD A3 PDF görsel kontrolü tamamlandı (v0.64). FEM-001 ilk gerçek çözüm ve FEM-002 ön Fourier analizi tamamlandı (v0.65). Bölge mesh boyutu kriteri sağlandı (v0.67); yay, dış sınır ve yaklaşık +%13,09 gerilim farkı açık. RMxprt temel girişleri başlatıldı. Mekanik konstrüksiyon ve üretim doğrulaması açık.

## Güncel Maxwell çalışma kolları (7 Aralık 2026)

[Imported — teslim odaklı](Maxwell/Imported/README.md) · [Manual — bağımsız öğrenme](Maxwell/Manual/README.md). İki kol aynı analitik tasarımı kullanır. Güncel görevler ilgili kol kayıtlarında, ortak kararlar [ROADMAP](ROADMAP.md) dosyasındadır. Eski FEMM sonuçları korunur; Motor-CAD şimdilik kapsam dışında.
