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
# Ham PDF ile kontrol edilmiş kesimler; PNG'leri gözle kontrol edin.
figures = {
    1: (8, (0.018, 0.50, 0.47, 0.83)),
    3: (9, (0.07, 0.52, 0.42, 0.96)),
    4: (9, (0.52, 0.27, 0.98, 0.65)),
    5: (10, (0.0, 0.065, 0.49, 0.55)),
    6: (10, (0.55, 0.58, 0.97, 0.91)),
    7: (12, (0.025, 0.445, 0.48, 0.67)),
    8: (13, (0.035, 0.025, 0.46, 0.275)),
    'cetvel-02': (13, (0.015, 0.545, 0.48, 0.97)),
    9: (14, (0.54, 0.08, 0.98, 0.685)),
    'cetvel-03': (14, (0.53, 0.685, 0.98, 0.96)),
    10: (17, (0.025, 0.405, 0.47, 0.77)),
    'denklem-39': (17, (0.51, 0.36, 0.99, 0.91)),
    11: (18, (0.025, 0.32, 0.48, 0.66)),
    12: (18, (0.54, 0.46, 0.98, 0.95)),
    13: (19, (0.035, 0.055, 0.48, 0.58)),
    14: (19, (0.0, 0.59, 0.49, 0.995)),
    15: (19, (0.50, 0.095, 0.99, 0.49)),
    16: (20, (0.0, 0.46, 0.49, 0.97)),
    21: (26, (0.09, 0.59, 0.47, 0.98)),
    22: (26, (0.515, 0.60, 0.985, 0.975)),
    23: (27, (0.038, 0.145, 0.48, 0.49)),
    'cetvel-11': (27, (0.005, 0.515, 0.487, 0.927)),
    24: (27, (0.51, 0.23, 0.99, 0.79)),
    25: (28, (0.075, 0.235, 0.435, 0.585)),
    26: (29, (0.05, 0.392, 0.49, 0.895)),
    27: (31, (0.05, 0.65, 0.505, 0.97)),
    28: (31, (0.54, 0.345, 0.995, 0.765)),
    29: (32, (0.055, 0.045, 0.50, 0.355)),
    'cetvel-12': (32, (0.035, 0.825, 0.49, 0.94)),
    30: (33, (0.02, 0.025, 0.49, 0.56)),
    'cetvel-13': (33, (0.51, 0.09, 0.97, 0.33)),
    'cetvel-14': (33, (0.505, 0.36, 0.995, 0.64)),
    31: (35, (0.04, 0.065, 0.47, 0.56)),
    98: (98, (0.51, 0.06, 0.985, 0.81)),
    'ornek-carter-188': (99, (0.01, 0.012, 0.48, 0.36)),
    96: (95, (0.53, 0.455, 0.99, 0.995)),
    'ornek-180-iletken': (95, (0.025, 0.43, 0.485, 0.64)),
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
