from pathlib import Path
import ezdxf
root=Path(__file__).resolve().parents[1]
a=ezdxf.readfile(root/"AutoCAD/Geometry/Rotor_Section.dxf")
b=ezdxf.readfile(root/"AutoCAD/Technical_Drawings/Rotor_Technical_Drawing.dxf")
assert not b.audit().errors
x=list(a.modelspace());y=[e for e in b.modelspace() if e.dxf.layer in {"YOKE","POLE","POLE_ROOT","ROTOR_COIL"}]
assert len(x)==len(y)==1156
for e,f in zip(x,y):
    assert e.dxftype()==f.dxftype() and e.dxf.layer==f.dxf.layer
    for k in (("start","end") if e.dxftype()=="LINE" else ("center","radius","start_angle","end_angle")): assert e.dxf.get(k)==f.dxf.get(k)
labels={e.dxf.text for e in b.modelspace().query("TEXT")}
assert {"%%c2511","%%c1907","171.5","157.6","39.4","197","105","Centre gap 5 mm","Tip gap 13.066"}<=labels
print("CAD-002 source geometry preserved and presentation DXF audit OK")
