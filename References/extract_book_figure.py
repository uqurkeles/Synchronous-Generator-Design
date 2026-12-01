"""Kişisel Boduroğlu PDF kopyasından raporun kullandığı şekil ve cetvelleri çıkarır."""
from pathlib import Path
import argparse
import fitz

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("pdf", type=Path)
args = parser.parse_args()
root = Path(__file__).resolve().parents[1]
out = root / "Documentation" / "Figures" / "Private"
out.mkdir(parents=True, exist_ok=True)
# PDF sayfası (1 tabanlı), sayfaya göre normalize edilmiş kesim koordinatları.
# Düşük çözünürlüklü önizlemeye göre seçilmiştir; PNG'leri gözle kontrol edin.
figures = {
    1: (8, (0.025, 0.50, 0.465, 0.76)),
    3: (9, (0.07, 0.49, 0.45, 0.95)),
    4: (9, (0.52, 0.25, 0.97, 0.65)),
    5: (10, (0.025, 0.075, 0.465, 0.51)),
    6: (10, (0.56, 0.58, 0.97, 0.89)),
    7: (12, (0.025, 0.41, 0.465, 0.66)),
    8: (13, (0.04, 0.025, 0.45, 0.26)),
    'cetvel-02': (13, (0.015, 0.52, 0.47, 0.97)),
    9: (14, (0.55, 0.075, 0.97, 0.68)),
    'cetvel-03': (14, (0.54, 0.69, 0.97, 0.96)),
    10: (17, (0.025, 0.32, 0.47, 0.69)),
}
with fitz.open(args.pdf) as doc:
    if len(doc) != 129:
        raise SystemExit("Bu kesimler 129 sayfalık, iki basılı sayfa bir PDF sayfasında olan sürüm içindir.")
    for number, (p, coords) in figures.items():
        page = doc[p - 1]
        b = page.rect
        x0, y0, x1, y1 = coords
        clip = fitz.Rect(b.x0+x0*b.width,b.y0+y0*b.height,b.x0+x1*b.width,b.y0+y1*b.height)
        name = f"sekil-{number:02}" if isinstance(number, int) else number
        target = out / f"boduroglu-{name}.png"
        page.get_pixmap(matrix=fitz.Matrix(3,3),clip=clip,alpha=False).save(str(target))
        print(f"Yerel görsel: {target}")
print("Raporu açmadan önce görsellerin tüm grafik eksenlerini ve açıklamalarını içerdiğini kontrol et.")
