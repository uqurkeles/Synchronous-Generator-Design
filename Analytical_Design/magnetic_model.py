"""E: no-load magnetic circuit, HESAP-060–074. Approximate B-H data."""
import argparse
import json
import math
from pathlib import Path
from design_model import BASE, geometry, ROOT

BH = json.loads((ROOT / "bh_approximate.json").read_text(encoding="utf-8"))

def field_strength(points, B):
    if not math.isfinite(B) or not points[0][0] <= B <= points[-1][0]:
        raise ValueError(f"B={B} T outside approximate B-H data")
    for (b,h),(bb,hh) in zip(points,points[1:]):
        if B <= bb:
            return h+(hh-h)*(B-b)/(bb-b)
    return points[-1][1]

def tooth_solution(B_apparent, kd, points):
    # (75), H in A/cm.
    c=.4*math.pi*kd*1e-4
    lo,hi=0.,points[-1][0]
    if B_apparent<0 or B_apparent>hi+c*points[-1][1]:
        raise ValueError("Tooth saturation beyond B-H data")
    for _ in range(64):
        mid=(lo+hi)/2
        if mid+c*field_strength(points,mid)<B_apparent:
            lo=mid
        else:
            hi=mid
    B=(lo+hi)/2
    H=field_strength(points,B)
    return B,H,B+c*H-B_apparent

def magnetic(cfg,B_gap=None,voltage=None,*,extended=False):
    g=geometry(cfg); d=cfg["geometry"]; r=cfg["rated"]
    for key in ("slots","coil_pitch_slots","pole_cover"):
        if d[key]!=BASE["geometry"][key]:
            raise ValueError("Field/winding factors require re-evaluation")
    if g["p"]!=12:
        raise ValueError("Only established 24-pole winding supported")
    alpha_i,beta,kw,ke,kp=.65,.97,.951436445,.91,.96
    kf=2/(math.pi*alpha_i*beta)
    D,Da,Dr=g["D_mm"],g["D_outer_mm"],g["D_rotor_tip_mm"]
    gap,bo,ho=d["air_gap_mm"],d["slot_width_mm"],d["slot_depth_mm"]
    tau=round(g["slot_pitch_mm"],1)
    L,Li=g["L_iron_mm"],g["L_effective_mm"]
    flux_per_T=alpha_i*d["pole_pitch_mm"]*Li/1e6
    U_per_T=math.sqrt(3)*4.44*kf*kw*r["f_Hz"]*g["turns_branch"]*flux_per_T
    if B_gap is not None and voltage is not None:
        raise ValueError("Specify voltage or B_gap, not both")
    if B_gap is None:
        voltage=r["U_LL_V"] if voltage is None else voltage
        B_gap=voltage/U_per_T
    U=B_gap*U_per_T
    upper=8000 if extended else min(r["U_LL_V"],6300)
    if not 0<=U<=upper+1e-6:
        raise ValueError("No extrapolation beyond rated or original 6300 V OCC")
    if d["rotor_turns"]<=0:
        raise ValueError("Positive field turns required")
    phi=B_gap*flux_per_T
    # HESAP-061–065, rounded slot pitch as in report.
    kc=tau/(tau-(bo/gap)**2/(5+bo/gap)*gap)
    Vd=1.6*kc*gap/10*B_gap*1e4
    bd=tau*(1+ho/D)-bo
    if bd<=0:
        raise ValueError("Nonpositive tooth width")
    kd=(bd+bo-ke*bd)/(ke*bd)
    Bapp=Li/(ke*L)*tau/bd*B_gap
    Bd,Hd,res=tooth_solution(Bapp,kd,BH["lamination"])
    Vt=2*ho/10*Hd
    Bba=phi/(2*ke*(L/1000)*(d["stator_yoke_mm"]/1000))
    Vba=math.pi*Da/10/g["poles"]*field_strength(BH["lamination"],Bba)
    Vs=Vd+Vt+Vba
    # HESAP-066, flat shoe bottom and radial gap profile.
    ang=g["pole_arc_mm"]/D
    ru=D/2-g["gap_edge_mm"]
    xu,yu=ru*math.sin(ang),ru*math.cos(ang)
    hs=d["pole_shoe_height_mm"]; hp=g["pole_core_height_mm"]
    yb=Dr/2-hs; b=yu-yb
    gamma=math.pi/g["poles"]; root=g["rotor_yoke_OD_mm"]/2
    bc=d["pole_core_width_mm"]
    hp0=(2*hs+b)/3/10
    ap=2*((yu+yb)/2*math.sin(gamma)-xu*math.cos(gamma))/10
    aco=2*((root+hp/2)*math.sin(gamma)-bc/2*math.cos(gamma))/10
    if min(b,ap,aco,hp0)<=0:
        raise ValueError("Invalid pole leakage geometry")
    bp=g["pole_arc_mm"]*math.sin(ang)/ang/10
    lp=g["pole_axial_mm"]/10; hc=hp/10; bc_cm=bc/10
    # (104b)–(111), cm/Maxwell convention.
    paths=[lp*hp0/(.8*ap),2*hp0*math.log10(1+math.pi/2*bp/ap),
           .5*lp*hc/(.8*aco),hc*math.log10(1+math.pi/2*bc_cm/aco)]
    leaks=[2*Vs*x*1e-8 for x in paths]
    leak=sum(leaks)
    altp=1.25*(hp0+2/3*g["gap_edge_mm"]/10)*(.77+(lp+.23*bp)/ap)
    altc=1.25*hc/2*(.77+(lp+.23*bc_cm)/aco)
    pole_flux=phi+leak
    # (112)–(126), solid rotor yoke.
    Bp=pole_flux/(kp*bc*g["pole_axial_mm"]/1e6)
    Br=pole_flux/(2*g["pole_axial_mm"]*d["rotor_yoke_mm"]/1e6)
    Vp=2*d["pole_height_mm"]/10*field_strength(BH["lamination"],Bp)
    Vr=math.pi*g["rotor_yoke_OD_mm"]/10/g["poles"]*field_strength(BH["cast_steel"],Br)
    mmf=Vs+Vp+Vr
    return {"status":"approximate_extended_OCC" if extended else "approximate_BH_no_load_only","B_gap_T":B_gap,"U_LL_V":U,
            "carter":kc,"gap_effective_mm":kc*gap,"flux_Wb":phi,"fundamental_flux_Wb":kf*phi,
            "B_tooth_apparent_T":Bapp,"B_tooth_T":Bd,"H_tooth_A_cm":Hd,"tooth_residual_T":res,
            "B_stator_yoke_T":Bba,"B_pole_T":Bp,"B_rotor_yoke_T":Br,
            "leakage_geometry_cm":{"ap":ap,"aco":aco,"hp0":hp0,"bp":bp},
            "leakage_permeance_Vs_A":sum(paths)*1e-8,"leakage_paths_Wb":leaks,"leakage_Wb":leak,"leakage_alt_Wb":2*Vs*(altp+altc)*1e-8,
            "leakage_pct":100*leak/phi if phi else 0.,
            "mmf_At":{"air_gap_pair":Vd,"teeth_pair":Vt,"stator_yoke":Vba,
                      "pole_pair":Vp,"rotor_yoke":Vr,"stator_total":Vs,"total_pair":mmf},
            "field_current_no_load_A":mmf/(2*d["rotor_turns"])}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--parameters",type=Path,default=ROOT/"parameters.json")
    parser.add_argument("--gap-mm",type=float)
    group=parser.add_mutually_exclusive_group()
    group.add_argument("--B-gap",type=float)
    group.add_argument("--voltage",type=float)
    group.add_argument("--occ",action="store_true")
    parser.add_argument("--output",type=Path)
    args=parser.parse_args()
    cfg=json.loads(args.parameters.read_text(encoding="utf-8"))
    if args.gap_mm is not None:
        cfg["geometry"]["air_gap_mm"]=args.gap_mm
    if args.occ:
        top=min(cfg["rated"]["U_LL_V"],6300)
        result=[magnetic(cfg,voltage=top*i/20) for i in range(21)]
    else:
        result=magnetic(cfg,args.B_gap,args.voltage)
    data=json.dumps(result,indent=2,ensure_ascii=False,allow_nan=False)
    if args.output:
        args.output.write_text(data+"\n",encoding="utf-8")
    else:
        print(data)
if __name__=="__main__":
    main()
