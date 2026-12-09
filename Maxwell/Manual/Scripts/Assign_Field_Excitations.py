# AEDT IronPython script: complete the remaining 46 field current sources.
# Run only after manually assigning the two original coil sides.
import ScriptEnv
ScriptEnv.Initialize("Ansoft.ElectronicsDesktop")
oProject = oDesktop.GetActiveProject()
if oProject.GetName() != "SG_Maxwell_Manual":
    raise RuntimeError("Wrong active project. Open SG_Maxwell_Manual.")
oDesign = oProject.GetActiveDesign()
if oDesign.GetName().split(";")[-1] != "SG_Magnetostatic":
    raise RuntimeError("Wrong active design. Select SG_Magnetostatic.")
oEditor = oDesign.SetActiveEditor("3D Modeler")
oModule = oDesign.GetModule("BoundarySetup")
original = set(["Field_L_00_Pos", "Field_R_00_Neg"])
existing = set(oModule.GetExcitationsOfType("Current"))
if existing != original or oModule.GetNumExcitations() != 2:
    raise RuntimeError("Expected exactly two original sources. No changes made.")
sheets = set(oEditor.GetObjectsInGroup("Sheets"))
copper = set(oEditor.GetObjectsInGroup("copper"))
expected = set("Field_Coil_" + side + ("_" + str(k) if k else "") for k in range(24) for side in ("L","R"))
actual = set(n for n in sheets if n.startswith("Field_Coil_"))
if actual != expected or not expected.issubset(copper) or len(sheets) != 434:
    raise RuntimeError("Unexpected field coil names, material or sheet count. No changes made.")
rows = []
for k in range(1,24):
    for side in ("L","R"):
        positive = (k % 2 == 0) == (side == "L")
        obj = "Field_Coil_%s_%d" % (side,k)
        name = "Field_%s_%02d_%s" % (side,k,"Pos" if positive else "Neg")
        rows.append((name,obj,positive))
assert len(rows) == 46 and sum(1 for r in rows if r[2]) == 23
for name,obj,positive in rows:
    oModule.AssignCurrent(["NAME:"+name,"Objects:=",[obj],"Current:=","field_AT","IsPositive:=",positive])
final = set(oModule.GetExcitationsOfType("Current"))
if final != original.union(set(r[0] for r in rows)) or oModule.GetNumExcitations() != 48:
    raise RuntimeError("Unexpected final excitation inventory. Inspect before saving; do not rerun.")
oDesktop.AddMessage(oProject.GetName(),oDesign.GetName(),0,"Manual field excitation: 48 sources present (24 positive, 24 negative planned). Inspect directions before saving.")
# Deliberately no project save or solve. Inspect the new assignments in the UI.
