"""Read every DXF using ezdxf and check layer/entity counts."""
from pathlib import Path
import json,math,ezdxf
ROOT=Path(__file__).resolve().parents[1]
expected={"Stator_Section.dxf":{"STATOR":724},
          "Rotor_Section.dxf":{"ROTOR_COIL":192,"POLE":936,"POLE_ROOT":24},
          "Generator_Assembly.dxf":{"STATOR":724,"STATOR_COIL":1440,"ROTOR_COIL":192},
          "Stator_Slot_Detail.dxf":{"COPPER":128},
          "Rotor_Coil_Detail.dxf":{"COPPER":824,"DEAD_TURN":8},
          "Axial_Section.dxf":{"STATOR":56,"ROTOR_COIL":16}}
for name,layers in expected.items():
    doc=ezdxf.readfile(ROOT/"AutoCAD"/name)
    auditor=doc.audit()
    if auditor.errors:
        raise AssertionError((name,auditor.errors))
    ents=list(doc.modelspace())
    for layer,n in layers.items():
        actual=sum(e.dxf.layer==layer for e in ents)
        assert actual==n,(name,layer,actual,n)
    for e in ents:
        if e.dxftype()=="LINE":
            assert (e.dxf.end-e.dxf.start).magnitude>1e-7,(name,"zero-length")
        if e.dxftype()=="ARC":
            assert e.dxf.radius>0
    print(name,len(ents),"entities, audit OK")
j=json.loads((ROOT/"Validation/cad_geometry_checks.json").read_text())
assert j["slots"]==180 and j["poles"]==24 and j["field_turn_balance"]==0
assert abs(j["center_gap_mm"]-5)<1e-9
assert abs(j["edge_gap_mm"]-13.06562965)<1e-6
# Verify numerical postprocess against an analytic sine, not FEM data.
import sys
sys.path.insert(0,str(ROOT/"FEMM"))
from analyze_airgap import calculate
a=calculate([(30*i/360,.9160083*math.cos(2*math.pi*i/360),0.) for i in range(361)])
assert abs(a["estimated_open_circuit_line_V"]-6300)<.1
print("Analytic sine postprocess test OK; no FEM solution implied.")
