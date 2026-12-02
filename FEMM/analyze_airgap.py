"""Postprocess actual FEMM airgap_B.csv; no synthetic FEM values."""
import argparse,csv,json,math
from pathlib import Path

def calculate(rows):
    if len(rows)<25 or abs(rows[0][0])>1e-6 or abs(rows[-1][0]-30)>1e-5:
        raise ValueError("Expected one 30 degree mechanical period, 0 to 30 inclusive")
    n=len(rows)-1
    for i,(angle,br,bt) in enumerate(rows):
        if not all(math.isfinite(v) for v in (angle,br,bt)) or abs(angle-30*i/n)>1e-5:
            raise ValueError("Nonuniform or invalid sampling")
    # Exclude duplicate end point of periodic interval.
    harmonics={}
    for h in range(1,n//2+1):
        c=2/n*sum(br*math.cos(2*math.pi*h*i/n) for i,(_,br,_) in enumerate(rows[:-1]))
        s=2/n*sum(br*math.sin(2*math.pi*h*i/n) for i,(_,br,_) in enumerate(rows[:-1]))
        harmonics[str(h)]=math.hypot(c,s) * (0.5 if n%2==0 and h==n//2 else 1.0)
    b1=harmonics["1"]
    mean=sum(br for _,br,_ in rows[:-1])/n
    c1=2/n*sum(br*math.cos(2*math.pi*i/n) for i,(_,br,_) in enumerate(rows[:-1]))
    s1=2/n*sum(br*math.sin(2*math.pi*i/n) for i,(_,br,_) in enumerate(rows[:-1]))
    residual_ms=sum((br-mean-c1*math.cos(2*math.pi*i/n)-s1*math.sin(2*math.pi*i/n))**2 for i,(_,br,_) in enumerate(rows[:-1]))/n
    spatial_thd=100*math.sqrt(2*residual_ms)/b1 if b1 else None
    # Same effective depth and pole pitch as analytical calculation.
    flux1=2*.330*(.372857142857)*b1/math.pi
    voltage=math.sqrt(3)*4.44*50*240*.951436445*flux1
    return {"status":"derived_from_supplied_FEMM_CSV","samples":n,
            "B1_peak_T":b1,"B1_analytical_T":.9160083,
            "fundamental_flux_Wb":flux1,"estimated_open_circuit_line_V":voltage,
            "analytical_line_V":6300,"voltage_error_pct":100*(voltage-6300)/6300,
            "max_abs_Br_T":max(abs(br) for _,br,_ in rows),
            "Br_at_0deg_T":rows[0][1],
            "Br_at_15deg_T":rows[n//2][1] if n%2==0 else None,
            "Br_at_30deg_T":rows[-1][1],
            "spatial_THD_pct":spatial_thd,
            "harmonics_peak_T":harmonics,
            "note":"Fundamental voltage estimate, not winding flux-linkage or mesh-converged result. Spatial THD is not voltage THD."}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv",type=Path)
    p.add_argument("--output",type=Path,default=Path("airgap_analysis.json"))
    a=p.parse_args()
    with a.csv.open(newline="",encoding="utf-8-sig") as f:
        rows=[(float(r["angle_mech_deg"]),float(r["Br_T"]),float(r["Bt_T"])) for r in csv.DictReader(f)]
    out=calculate(rows)
    a.output.write_text(json.dumps(out,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(out,indent=2))
if __name__=="__main__":
    main()
