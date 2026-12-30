"""Generate the PDF from the Quarto source using Pandoc + the native Typst engine.
Quarto CLI with newer Pandoc can instead render the same QMD (see README).
All compatibility edits are applied to a temporary copy only."""
from pathlib import Path
import re,subprocess,typst,fitz
ROOT=Path(__file__).resolve().parent
NAME='Design_Report'
source=ROOT/(NAME+'.qmd')
body=source.read_text()
body=body.replace('{{< pagebreak >}}','```{=typst}\n#pagebreak()\n```')
# Preserve mathematical list separators in Pandoc 3.1’s Typst writer.
# Decimal values in the QMD already use a point.
def decimal(m):
    value=m.group(0)
    return re.sub(r'\{,\}|(?<!\\),', lambda _:r'\text{,}',value)
body=re.sub(r'\$\$[\s\S]*?\$\$|(?<!\$)\$(?!\$)[^\n$]+\$',decimal,body)
temp=ROOT/'.prepare.md'
temp.write_text(body)
subprocess.run(['pandoc',str(temp),'-f','markdown','-t','typst','-s','--toc','--toc-depth=3','--number-sections','-V','papersize=a4','-V','section-numbering=1.1.1','-V','fontsize=11pt','-V','mainfont=Libertinus Serif','-o',str(ROOT/'.prepare.typ')],check=True)
s=(ROOT/'.prepare.typ').read_text()
i=s.index('#let conf('); j=s.index('#pagebreak()',i)
pre=r'''
#let diff = math.upright("d")
#set document(title: "2.65 MVA Çıkık Kutuplu Senkron Generatör Tasarımı", author: "Uğur Keleş")
#set page(paper: "a4", margin: (x: 2.4cm, y: 2.5cm), numbering: "1")
#set text(font: "Libertinus Serif", size: 11pt, lang: "tr")
#set par(justify: true, leading: 0.52em, spacing: 0.62em)
#set heading(numbering: "1.1.1")
#show heading.where(level: 1): set text(size: 13pt, weight: "bold")
#show heading.where(level: 2): set text(size: 12pt, weight: "bold")
#show heading.where(level: 3): set text(size: 11.5pt, weight: "bold")
#show heading.where(level: 4): set text(size: 11pt, weight: "bold")
#set figure(gap: 0.55em)
#show figure.caption: set text(size: 10pt)
#align(center)[
  #v(0.4cm)
  #text(size: 15pt, weight: "bold")[2.65 MVA Çıkık Kutuplu Senkron Generatör Tasarımı]
  #v(0.35em)
  #text(size: 12pt, weight: "bold")[İstanbul Teknik Üniversitesi | ELK 516 | Nihai Tasarım Raporu | v0.83]
  #v(1.1em)
  Uğur Keleş
]
#v(0.5em)
#outline(title: [İçindekiler], depth: 3, indent: auto)
'''
s=s[:i]+pre+'\n'+s[j:]
# Quarto heading attributes are normalized for the standalone Pandoc/Typst build.
s=re.sub(r'(?m)^= (Özet|Semboller ve kısaltmalar|Ek [A-E]\. .+)$',lambda m:'#heading(level: 1, numbering: none)['+m.group(1)+']',s)
s=s.replace('#heading(outlined: false)', '#heading(level: 4, numbering: none, outlined: false)')
s=re.sub(r'(?m)^==== (.+)$',lambda m:'#heading(level: 4, numbering: none, outlined: false)['+m.group(1)+']',s)
# A single original paired heat-flow equation is slightly wider than the A4 body.
# Resize only its rendered display; the QMD and numerical contents are unchanged.
s=re.sub(r'(?m)^\$ Q_y = 118 .*3750 .*Q_.*359 .*\$$',lambda m: '#text(size: 9pt)['+m.group(0)+']',s)
p=ROOT/(NAME+'.typ')
p.write_text(s)
try:
    typst.compile(str(p),output=str(ROOT/'body.pdf'),root=str(ROOT.parent))
except typst.TypstError as e:
    print(e.diagnostic)
    raise
# Full A3 plates are already integrated natively in Appendix A.
d=fitz.open(ROOT/'body.pdf')
assert sum(p.rect.width>1000 and p.rect.width>p.rect.height for p in d)==6
d.save(ROOT/(NAME+'.pdf'),deflate=True,garbage=4,use_objstms=1)
print('PDF pages:',len(d))
