# AutoCAD

İlk enine ve eksenel ön tasarım çizimleri. DXF R12 ASCII, koordinatlar mm. AutoCAD'de UNITS ile Decimal ve millimeters ayarla, ZOOM Extents uygula. Assembly dosyasında geometrik oluk, kutup ve sargı paketleri ayrı katmanlarda. DWG olarak kaydedebilirsin. Slot ve rotor detay çizimlerinde açıklamalar mevcut. Mil, amortisör, kama/dolgu malzemesi ve gerçek bobin başı çıkıntısı açık. Eksenel kesit şematik ve üretim çizimi değildir.

- Generator_Assembly.dxf: 180 açık oluk, 24 kutup, bobin bölgeleri.
- Stator_Section.dxf ve Rotor_Section.dxf: bileşen kesitleri.
- Stator_Slot_Detail.dxf ve Rotor_Coil_Detail.dxf: sarım yerleşimi.
- Axial_Section.dxf: 7 paket ve 6 kanal. Bobin başı gerçek eksenel taşması verilmediği için çizilmedi.

Kaynak parametreleri değiştirmeden yeniden üretmek için Node.js ile depo kökünde `node AutoCAD/generate_geometry.cjs`. Bu sürüm mevcut geometriye özgü, üretim toleranslarını doğrulamaz. Geometry checks: ../Validation/cad_geometry_checks.json.

Rotor alın bobinleri eksenel kesitte kutup boyunun dışında gösterilir. Boyunduruk eksenel boyu geçici olarak 380 mm kabul edildi. DXF R12 birim bilgisi saklamaz, sayısal koordinatlar mm olarak hazırlanmıştır.

## CAD-000

`python Validation/check_geometry.py` gerçek DXF ölçülerini denetler (ezdxf gerekli). AutoCAD'de Generator_Assembly.dxf aç, ZOOM Extents ve AUDIT çalıştır. Stator_Slot_Detail.dxf ve Rotor_Coil_Detail.dxf ayrıntılarını gözden geçir. Geometrik ön kontrol üretim onayı değildir.

## CAD-001

Stator_Technical_Drawing.dxf sunum dosyasıdır. Stator_Section.dxf temiz geometri olarak kalır. Ana geometri 1:1, A detayı 6x. R12 çizgi/metin ölçüleri ilişkisel değildir. `node AutoCAD/generate_stator_sheet.cjs` ile yeniden üretilebilir. AutoCAD'de ZOOM Extents, AUDIT ve plot ön izlemesi yapılacak.

CAD-001 A3 plot kontrolü tamamlandı, özgün PDF kullanıcının bilgisayarında. Doğrulama: ../Validation/CAD-001_plot.md.

## CAD-002

Rotor_Technical_Drawing.dxf sunum dosyasıdır. Rotor_Section.dxf ham geometri olarak korunur. B detayı 4x büyütülmüştür. `node AutoCAD/generate_rotor_sheet.cjs` ile yeniden üretilebilir. CAD-001 A3 yatay baskı ayarlarını kullan. Gerçek AutoCAD PDF kontrolü tamamlandı. Doğrulama: ../Validation/CAD-002_plot.md.

## CAD-003

Stator_Slot_Technical_Drawing.dxf, 32 kısmi iletken ve iki bobin yanının ölçülendirilmiş ön tasarım çizimi. `node AutoCAD/generate_slot_sheet.cjs` ile yeniden üret. Ana görünüş 1:1, D detayı 8x. A3 yatay plot. CAD-002 gerçek PDF doğrulaması ../Validation/CAD-002_plot.md.

## CAD-004

Rotor_Coil_Technical_Drawing.dxf, 103 aktif ve bir ölü sarımlı bobinin iki kesit yüzü. `node AutoCAD/generate_rotor_coil_sheet.cjs` ile yeniden üret. Ana görünüş 1:1, F detayı 16x ve kırpılmış şerit genişliği. A3 yatay plot. Pabuç mekanik uyumu açık. CAD-003 gerçek PDF doğrulaması ../Validation/CAD-003_plot.md.

## CAD-005

Axial_Technical_Drawing.dxf, yedi stator paketi ve altı kanal ile rotorun eksenel ön tasarım kesiti. Ana görünüş 1:1, G detayı 4x. `node AutoCAD/generate_axial_sheet.cjs` ile yeniden üret. Fiktif boy yalnız bilgi. Gerçek bobin başı, mil, yatak ve destekler açık. CAD-004 PDF kaydı ../Validation/CAD-004_plot.md.

## CAD-006

Generator_Technical_Drawing.dxf birleşik sunum resmidir. Generator_Assembly.dxf temiz geometri olarak korunur. Parça işaretleri ve CAD-001–005 referansları ayrı sunum katmanlarında. `node AutoCAD/generate_assembly_sheet.cjs` ile yeniden üret. CAD-005 PDF kaydı ../Validation/CAD-005_plot.md.

CAD-006 gerçek AutoCAD 2027 A3 PDF görsel kontrolü tamamlandı: ../Validation/CAD-006_plot.md. CAD-000–006 ön tasarım çizimleri doğrulandı. Orijinal PDF'ler kullanıcıda saklanır. Üretim onayı değildir. Sıradaki aşama FEM-001.
