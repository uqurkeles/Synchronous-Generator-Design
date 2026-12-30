from pathlib import Path
import ezdxf
root=Path(__file__).resolve().parents[1]
a=ezdxf.readfile(root/"AutoCAD/Geometry/Rotor_Coil_Detail.dxf")
b=ezdxf.readfile(root/"AutoCAD/Technical_Drawings/Rotor_Coil_Technical_Drawing.dxf")
assert not b.audit().errors
x=[e for e in a.modelspace() if e.dxftype()=="LINE"]
y=[e for e in b.modelspace() if e.dxf.layer in {"POLE","SUPPORT","INSULATION","COPPER","DEAD_TURN"}]
assert len(x)==len(y)==860
for e,f in zip(x,y):
    assert e.dxf.layer==f.dxf.layer
    assert (e.dxf.start-f.dxf.start).magnitude<1e-6
    assert (e.dxf.end-f.dxf.end).magnitude<1e-6
assert sum(e.dxf.layer=="COPPER" for e in y)==824
assert sum(e.dxf.layer=="DEAD_TURN" for e in y)==8
labels={e.dxf.text for e in b.modelspace().query("TEXT")}
assert {"244.5","171.5","34","157.6","149","130","1","1.25"}<=labels
print("CAD-004 source geometry preserved and presentation DXF audit OK")
