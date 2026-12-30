from pathlib import Path
import ezdxf
root=Path(__file__).resolve().parents[1]
a=ezdxf.readfile(root/"AutoCAD/Geometry/Axial_Section.dxf")
b=ezdxf.readfile(root/"AutoCAD/Technical_Drawings/Axial_Technical_Drawing.dxf")
assert not b.audit().errors
x=[e for e in a.modelspace() if e.dxftype()=="LINE"]
y=[e for e in b.modelspace() if e.dxf.layer in {"STATOR","POLE","YOKE","ROTOR_COIL"}]
assert len(x)==len(y)==88
for e,f in zip(x,y):
    assert e.dxf.layer==f.dxf.layer
    assert (e.dxf.start-f.dxf.start).magnitude<1e-6
    assert (e.dxf.end-f.dxf.end).magnitude<1e-6
for layer,n in {"STATOR":56,"POLE":8,"YOKE":8,"ROTOR_COIL":16}.items():
    assert sum(e.dxf.layer==layer for e in y)==n
labels={e.dxf.text for e in b.modelspace().query("TEXT")}
assert {"390","380","47.143","10 mm duct","5 mm gap"}<=labels
print("CAD-005 source geometry preserved and presentation DXF audit OK")
