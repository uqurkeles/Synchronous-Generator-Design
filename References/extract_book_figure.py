"""Kişisel kitap kopyasından Şekil 1'i yerel rapora ekler."""
from pathlib import Path
import argparse
import fitz

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("pdf", type=Path, help="Kullanıcının kendi Boduroğlu PDF dosyası")
args = parser.parse_args()
root = Path(__file__).resolve().parents[1]
out = root / "Documentation" / "Figures" / "Private" / "boduroglu-sekil-01.png"
out.parent.mkdir(parents=True, exist_ok=True)
with fitz.open(args.pdf) as doc:
    if len(doc) != 129:
        raise SystemExit("Bu kesim 129 sayfalık, iki basılı sayfa bir PDF sayfasında olan sürüm içindir.")
    page = doc[7]  # PDF s. 8; sol basılı sayfa 4
    b = page.rect
    clip = fitz.Rect(b.x0+0.025*b.width,b.y0+0.50*b.height,b.x0+0.465*b.width,b.y0+0.76*b.height)
    page.get_pixmap(matrix=fitz.Matrix(3,3),clip=clip,alpha=False).save(str(out))
print(f"Yerel görsel: {out}")
print("Raporu açmadan önce kesimin Şekil 1 ve eksenlerini içerdiğini gözle kontrol et.")
