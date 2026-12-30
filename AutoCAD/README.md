# AutoCAD

Altı özgün A3 PDF pafta doğrudan bu klasördedir.

- Geometry/: altı temiz DXF geometri dosyası (mm, 1:1).
- Technical_Drawings/: altı DWG ve altı ölçülendirilmiş DXF pafta.
- Scripts/: yedi Node.js çizim üretme kodu.
- Generated_Previews/: kod çalıştırıldığında üretilen geçici SVG önizlemeleri (Git dışında).

Geometriyi üretmek için depo kökünde `node AutoCAD/Scripts/generate_geometry.cjs` çalıştırın. Pafta kodları aynı klasördedir. Validation/ altında ölçü ve DXF kontrolleri bulunur. Paftalar üretim toleransları doğrulanmış çizimler değildir.
