from pathlib import Path
import ezdxf
root=Path(__file__).resolve().parents[1]
a=ezdxf.readfile(root/"AutoCAD/Geometry/Stator_Section.dxf")
b=ezdxf.readfile(root/"AutoCAD/Technical_Drawings/Stator_Technical_Drawing.dxf")
assert not b.audit().errors
x=list(a.modelspace());y=[e for e in b.modelspace() if e.dxf.layer=="STATOR"]
assert len(x)==len(y)==724
for e,f in zip(x,y):
    assert e.dxftype()==f.dxftype()
    keys=("start","end") if e.dxftype()=="LINE" else ("center","radius","start_angle","end_angle")
    for k in keys: assert e.dxf.get(k)==f.dxf.get(k),(k,e,f)
labels={e.dxf.text for e in b.modelspace().query("TEXT")}
assert {"%%c2951","%%c2521","18","105","110"}<=labels
print("CAD-001 source geometry preserved and presentation DXF audit OK")
