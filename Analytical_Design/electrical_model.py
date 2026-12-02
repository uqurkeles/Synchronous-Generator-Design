"""F: resistance, leakage, steady and conditional transient reactances.
Uses the report's winding arrangement and historical field factors.
"""
import argparse
import copy
import json
import math
from pathlib import Path
from design_model import BASE, ROOT, geometry
from magnetic_model import magnetic

def electrical(cfg, temperature=75., slot_model="equivalent", kd=.84, kq=.39,
               transient=True, damper_resistance_d=None, damper_resistance_q=None):
    if temperature<=-235 or not 0<kq<=kd<=1:
        raise ValueError("Invalid temperature or axis factors")
    if slot_model not in ("equivalent","layers"):
        raise ValueError("Unknown slot model")
    g=geometry(cfg); d=cfg["geometry"]; r=cfg["rated"]
    if any(d[k]!=BASE["geometry"][k] for k in ("slots","coil_pitch_slots","pole_cover","strands_per_conductor")) or g["p"]!=12:
        raise ValueError("Winding and field factors need re-evaluation")
    # HESAP-075–077, F.a. Resistance of equal parallel paths.
    w=g["turns_branch"]; p=g["p"]; f=r["f_Hz"]; I=g["I_line_A"]
    zbase=g["Z_base_ohm"]; omega=2*math.pi*f
    a=d["parallel_paths"]; length=w*g["stator_turn_mm"]/1000
    R20=.0175*length/(a*g["copper_per_conductor_mm2"])
    R=R20*(235+temperature)/255
    # HESAP-078–084. Original two-column rectangular conductor layout.
    h=d["turns_per_coil"]*1.05*(d["strand_height_mm"]+.6)
    s=2*d["main_insulation_mm"]+4
    bottom=d["main_insulation_mm"]+.5
    t=d["slot_depth_mm"]-2*h-s-bottom
    bo=d["slot_width_mm"]
    if t<=0 or 2*1.05*(d["strand_width_mm"]+.6)+2*d["main_insulation_mm"]>bo:
        raise ValueError("Rectangular winding package does not fit slot")
    gcos=.9; kcu=(5+3*gcos)/8; ko=(1+gcos)/2
    lam_eq=kcu*(2*h+s)/(3*bo)+ko*t/bo
    l11=(h/3+s+h+t)/bo; l22=(h/3+t)/bo; l12=(h/2+t)/bo
    lam_layers=(l11+l22+2*gcos*l12)/4
    li=g["L_effective_mm"]/10; q=g["q"]
    K=1.6*math.pi**2*f*w*w/p*1e-8
    Xoe=K*li/q*lam_eq; Xol=K*li/q*lam_layers
    ratio=d["air_gap_mm"]/bo
    lam_db=5*ratio/(5+4*ratio)*d["pole_cover"]
    Xdb=K*li/q*lam_db
    pitch_factor=math.sin(math.pi/2*d["coil_pitch_slots"]/(d["slots"]/g["poles"]))
    Xbb=K*.43*g["end_turn_mm"]/10*pitch_factor**2
    Xo=Xoe if slot_model=="equivalent" else Xol
    Xs=Xo+Xdb+Xbb
    # HESAP-085–089, E model at rated no load. Unsaturated air-gap line.
    mag=magnetic(cfg); kw=.951436445
    gap_cm=mag["gap_effective_mm"]/10
    Xah=16*r["phases"]*(d["pole_pitch_mm"]/10)*li/(p*gap_cm)*f*(w*kw)**2*1e-9
    theta_per_A=r["phases"]*2*math.sqrt(2)/math.pi*w*kw/p
    slope=mag["U_LL_V"]/math.sqrt(3)/mag["mmf_At"]["air_gap_pair"]
    Xad=slope*theta_per_A*kd; Xaq=slope*theta_per_A*kq
    Xd=Xad+Xs; Xq=Xaq+Xs
    out={"status":"conditional_unsaturated_model","temperature_C":temperature,"slot_model":slot_model,
         "R20_ohm":R20,"Rdc_ohm":R,"stator_dc_loss_W":3*I*I*R,
         "ac_resistance_not_recomputed":True,
         "slot_geometry_mm":{"layer":h,"interlayer":s,"upper":t,"bottom":bottom},
         "slot_lambda_equivalent":lam_eq,"slot_lambda_layers":lam_layers,
         "X_slot_equivalent_ohm":Xoe,"X_slot_layers_ohm":Xol,
         "X_tooth_tip_ohm":Xdb,"X_end_ohm":Xbb,"X_leakage_ohm":Xs,
         "X_leakage_alternate_ohm":(Xol if slot_model=="equivalent" else Xoe)+Xdb+Xbb,
         "L_leakage_H":Xs/omega,"leakage_voltage_V":I*Xs,
         "Xah_ohm":Xah,"Xad_ohm":Xad,"Xaq_ohm":Xaq,"Xd_ohm":Xd,"Xq_ohm":Xq,
         "xd_pu":Xd/zbase,"xq_pu":Xq/zbase,"Z_base_ohm":zbase,
         "air_gap_slope_V_At":slope,"armature_mmf_At":theta_per_A*I,
         "axis_factors":{"kd":kd,"kq":kq,"status":"assumed_from_book_example"},
         "X0_ohm":.8*Xs}
    if not transient:
        return out
    # HESAP-122–124: final H candidate, retain 0.88 T normalization as in report.
    # Geometry-dependent transient coefficients not validated for a changed machine.
    if any(cfg[k]!=BASE[k] for k in ("rated","geometry")):
        raise ValueError("Transient model restricted to baseline geometry/rating; use --steady-only")
    geo=mag["leakage_geometry_cm"]; ap=geo["ap"]; aco=geo["aco"]; bp=geo["bp"]
    hs=d["pole_shoe_height_mm"]/10
    b=3*geo["hp0"]-2*hs
    hp0=(hs+b)/2
    hc=g["pole_core_height_mm"]/10; bc=d["pole_core_width_mm"]/10
    lp=g["pole_axial_mm"]/10
    lp1=lp+d["rotor_strip_width_mm"]/10
    lc1=.96*lp
    lam_p=4*hp0*math.log10(1+math.pi/2*bp/ap)+2.5*(b+g["gap_edge_mm"]/20)/ap*lp1
    lam_c=4/3*hc*math.log10(1+math.pi/2*bc/aco)+2.5/3*hc*lc1/aco
    lam_m=(lam_p+lam_c)*1e-8
    gamma=.7275; B1=.88/.97; A=g["linear_loading_A_cm"]*100
    l=g["L_iron_mm"]/1000
    Xm=1.65*kw*gamma*lam_m/l*A/B1*zbase
    Xdp=Xs+Xad*Xm/(Xad+Xm)
    # (184) empirical, not a damper geometry solution.
    Xdpp=(Xdp-.02*zbase)/1.4
    if Xdpp<=Xs or Xdpp>=Xdp:
        raise ValueError("Empirical subtransient relation outside physical range")
    Xdam=1/(1/(Xdpp-Xs)-1/Xad-1/Xm)
    Xqpp=Xs+1/(1/Xaq+1/Xdam)
    X2=(Xdpp+Xqpp)/2
    # (216), rotor copper reference differs from stator.
    wm=d["rotor_turns"]*g["poles"]
    Rm75=.0216*wm*g["rotor_turn_mm"]/1000/(d["rotor_strip_width_mm"]*d["rotor_strip_thickness_mm"])
    Rm=Rm75*(235+temperature)/310
    Rmref=math.pi/12*p/(f*wm**2)*kw*gamma*A/(l*B1)*Rm*zbase
    Tdp0=(Xad+Xm)/(omega*Rmref)
    Tdp=Tdp0*Xdp/Xd
    tdd0=(Xdam+1/(1/Xad+1/Xm))/omega
    tdd=(Xdam+1/(1/Xad+1/Xs+1/Xm))/omega
    tqd0=(Xaq+Xdam)/omega
    tqd=(Xdam+1/(1/Xaq+1/Xs))/omega
    for val in (damper_resistance_d,damper_resistance_q):
        if val is not None and val<=0:
            raise ValueError("Damper resistance must be positive")
    out["transient"]={"status":"empirical_damper_not_designed","X_field_leakage_ohm":Xm,
        "field_leakage_Vs_A":lam_m,"Xd_prime_ohm":Xdp,"Xq_prime_ohm":Xq,
        "Xd_double_prime_ohm":Xdpp,"Xq_double_prime_ohm":Xqpp,"X2_ohm":X2,
        "X_damper_inferred_ohm":Xdam,"R_field_75_ohm":Rm75,"R_field_referred_ohm":Rmref,
        "Td0_prime_s":Tdp0,"Td_prime_s":Tdp,"Ta_s":X2/(omega*R),
        "damper_time_coefficients_ohm_s":{"d0":tdd0,"d":tdd,"q0":tqd0,"q":tqd},
        "Td0_double_prime_s":None if damper_resistance_d is None else tdd0/damper_resistance_d,
        "Td_double_prime_s":None if damper_resistance_d is None else tdd/damper_resistance_d,
        "Tq0_double_prime_s":None if damper_resistance_q is None else tqd0/damper_resistance_q,
        "Tq_double_prime_s":None if damper_resistance_q is None else tqd/damper_resistance_q,
        "symmetrical_short_circuit_rms_A":{"steady":g["U_phase_V"]/Xd,"transient":g["U_phase_V"]/Xdp,"subtransient":g["U_phase_V"]/Xdpp},
        "fault_time_ratios":{"d_prime_LL":(Xdp+X2)/(Xd+X2)*Xd/Xdp,
           "d_prime_LN":(Xdp+X2+.8*Xs)/(Xd+X2+.8*Xs)*Xd/Xdp,
           "d_double_LL":(Xdpp+X2)/(Xdp+X2)*Xdp/Xdpp,
           "q_double_LL":(Xqpp+X2)/(Xq+X2)*Xq/Xqpp,
           "d_double_LN":(Xdpp+X2+.8*Xs)/(Xdp+X2+.8*Xs)*Xdp/Xdpp,
           "q_double_LN":(Xqpp+X2+.8*Xs)/(Xq+X2+.8*Xs)*Xq/Xqpp}}
    return out

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--parameters",type=Path,default=ROOT/"parameters.json")
    parser.add_argument("--temperature",type=float,default=75)
    parser.add_argument("--slot-model",choices=("equivalent","layers"),default="equivalent")
    parser.add_argument("--gap-mm",type=float)
    parser.add_argument("--steady-only",action="store_true")
    parser.add_argument("--output",type=Path)
    args=parser.parse_args()
    cfg=json.loads(args.parameters.read_text(encoding="utf-8"))
    if args.gap_mm is not None:
        cfg["geometry"]["air_gap_mm"]=args.gap_mm
    out=electrical(cfg,args.temperature,args.slot_model,transient=not args.steady_only)
    data=json.dumps(out,indent=2,ensure_ascii=False,allow_nan=False)
    if args.output:
        args.output.write_text(data+"\n",encoding="utf-8")
    else:
        print(data)
if __name__=="__main__":
    main()
