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
    1: (8, (0.018, 0.50, 0.47, 0.83)),
    3: (9, (0.11, 0.52, 0.38, 0.89)),
    4: (9, (0.52, 0.27, 0.98, 0.65)),
    5: (10, (0.025, 0.085, 0.47, 0.53)),
    6: (10, (0.55, 0.58, 0.97, 0.91)),
    7: (12, (0.04, 0.425, 0.45, 0.67)),
    8: (13, (0.035, 0.025, 0.46, 0.275)),
    'cetvel-02': (13, (0.015, 0.545, 0.48, 0.97)),
    9: (14, (0.54, 0.08, 0.98, 0.685)),
    'cetvel-03': (14, (0.53, 0.685, 0.98, 0.96)),
    10: (17, (0.025, 0.405, 0.47, 0.77)),
    'denklem-39': (17, (0.51, 0.36, 0.99, 0.91)),
    11: (18, (0.025, 0.29, 0.48, 0.66)),
    12: (18, (0.54, 0.46, 0.98, 0.95)),
    13: (19, (0.035, 0.055, 0.48, 0.58)),
    14: (19, (0.035, 0.59, 0.48, 0.96)),
    15: (19, (0.54, 0.095, 0.98, 0.49)),
    16: (20, (0.02, 0.46, 0.48, 0.96)),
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
        page.get_pixmap(matrix=fitz.Matrix(4,4),clip=clip,alpha=False).save(str(target))
        print(f"Yerel görsel: {target}")
print("Raporu açmadan önce görsellerin tüm grafik eksenlerini ve açıklamalarını içerdiğini kontrol et.")
