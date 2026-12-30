from pathlib import Path
import ezdxf
root=Path(__file__).resolve().parents[1]
a=ezdxf.readfile(root/"AutoCAD/Geometry/Generator_Assembly.dxf")
b=ezdxf.readfile(root/"AutoCAD/Technical_Drawings/Generator_Technical_Drawing.dxf")
assert not b.audit().errors
x=list(a.modelspace());y=[e for e in b.modelspace() if e.dxf.layer in {"STATOR","YOKE","POLE","POLE_ROOT","ROTOR_COIL","STATOR_COIL"}]
assert len(x)==len(y)==3320
for e,f in zip(x,y):
    assert e.dxftype()==f.dxftype() and e.dxf.layer==f.dxf.layer
    for k in (("start","end") if e.dxftype()=="LINE" else ("center","radius","start_angle","end_angle")):
        assert e.dxf.get(k)==f.dxf.get(k)
labels={e.dxf.text for e in b.modelspace().query("TEXT")}
assert {"%%c2951","2521 / 2511","5 / 13.066","24 POLES","180 SLOTS","6 x 10"}<=labels
assert len(b.modelspace().query('CIRCLE[layer=="CALLOUT"]'))==10
print("CAD-006 source geometry preserved and presentation DXF audit OK")
