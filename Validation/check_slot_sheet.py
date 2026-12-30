from pathlib import Path
import ezdxf
root=Path(__file__).resolve().parents[1]
a=ezdxf.readfile(root/"AutoCAD/Geometry/Stator_Slot_Detail.dxf")
b=ezdxf.readfile(root/"AutoCAD/Technical_Drawings/Stator_Slot_Technical_Drawing.dxf")
assert not b.audit().errors
x=[e for e in a.modelspace() if e.dxftype()=="LINE"]
y=[e for e in b.modelspace() if e.dxf.layer in {"STATOR","WEDGE","INSULATION","COPPER"}]
assert len(x)==len(y)==144
for e,f in zip(x,y):
    assert e.dxf.layer==f.dxf.layer
    assert (e.dxf.start-f.dxf.start).magnitude<1e-6
    assert (e.dxf.end-f.dxf.end).magnitude<1e-6
assert sum(e.dxf.layer=="COPPER" for e in y)==128
labels={e.dxf.text for e in b.modelspace().query("TEXT")}
assert {"18","105","30.24","5","3","Interlayer strip 4 mm"}<=labels
print("CAD-003 source geometry preserved and presentation DXF audit OK")
