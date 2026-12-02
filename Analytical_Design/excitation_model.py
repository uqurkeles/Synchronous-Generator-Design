"""G–H, loaded excitation and field winding. Approximate B-H and fixed dq factors."""
import argparse
import cmath
import json
import math
from pathlib import Path
from design_model import BASE, ROOT, geometry
from magnetic_model import magnetic, field_strength, BH
from electrical_model import electrical

def loaded(cfg, load=1., pf=None, leading=False, voltage=None, stator_C=75.,
           rotor_C=75., margin=.05):
    # Only original rated geometry and its field factors are supported.
    if any(cfg[k]!=BASE[k] for k in ("rated","geometry")):
        raise ValueError("G-H model restricted to baseline rating and geometry")
    g=geometry(cfg); d=cfg["geometry"]; r=cfg["rated"]
    U=r["U_LL_V"] if voltage is None else voltage
    pf=r["cos_phi"] if pf is None else pf
    if not .95*r["U_LL_V"]<=U<=1.05*r["U_LL_V"] or not 0<=load<=1 or not .8<=pf<=1:
        raise ValueError("Scope: 0–1 pu load, 0.8–1 power factor, rated voltage ±5%")
    if not all(math.isfinite(x) for x in (stator_C,rotor_C,margin)) or rotor_C<=-235 or margin<0:
        raise ValueError("Invalid temperature or current margin")
    e=electrical(cfg,temperature=stator_C,transient=False)
    I=r["S_kVA"]*1000*load/(math.sqrt(3)*U)
    phi=math.acos(pf)*(-1 if leading else 1)
    ip=cmath.rect(I,-phi)
    E=U/math.sqrt(3)+(e["Rdc_ohm"]+1j*e["X_leakage_ohm"])*ip
    OD=E+1j*e["Xaq_ohm"]*ip
    angle=cmath.phase(OD); psi=angle+phi
    ED=(E*cmath.exp(-1j*angle)).real
    if ED<=0:
        raise ValueError("Nonpositive ED outside field model")
    theta=e["armature_mmf_At"]*I/g["I_line_A"]
    ad=e["axis_factors"]["kd"]*theta*math.sin(psi)
    aq=e["axis_factors"]["kq"]*theta*math.cos(psi)
    occ=magnetic(cfg,voltage=ED*math.sqrt(3),extended=True)
    Vs=occ["mmf_At"]["stator_total"]
    Vp=Vs+ad
    if Vp<0:
        raise ValueError("Reversed pole leakage outside model")
    leakage=2*Vp*occ["leakage_permeance_Vs_A"]
    total_flux=occ["flux_Wb"]+leakage
    Bp=total_flux/(.96*d["pole_core_width_mm"]*g["pole_axial_mm"]/1e6)
    Br=total_flux/(2*g["pole_axial_mm"]*d["rotor_yoke_mm"]/1e6)
    pole_mmf=2*d["pole_height_mm"]/10*field_strength(BH["lamination"],Bp)
    rotor_mmf=math.pi*g["rotor_yoke_OD_mm"]/10/g["poles"]*field_strength(BH["cast_steel"],Br)
    mmf=Vp+pole_mmf+rotor_mmf
    # HESAP-117–121. One dead mechanical turn, not electrically active.
    h_target=(17*d["pole_pitch_mm"]/10+225)/60*10
    step=d["rotor_strip_thickness_mm"]+.2+.05
    turns=math.floor(h_target/step)-1
    if turns!=d["rotor_turns"]:
        raise ValueError("Selected turn count inconsistent with H winding rule")
    turns_total=turns*g["poles"]
    area=d["rotor_strip_width_mm"]*d["rotor_strip_thickness_mm"]
    length=turns_total*g["rotor_turn_mm"]/1000
    R75=.0216*length/area
    R=R75*(235+rotor_C)/310
    field=mmf/(2*turns); field_margin=field*(1+margin)
    return {"status":"conditional_loaded_model_not_validated",
        "load_pu":load,"pf":pf,"leading":leading,"U_LL_V":U,"I_line_A":I,
        "stator_temperature_C":stator_C,"rotor_temperature_C":rotor_C,
        "phi_deg":math.degrees(phi),"rotor_emf_angle_deg":math.degrees(angle),
        "psi_deg":math.degrees(psi),"E_phase_V":[E.real,E.imag],"OD_phase_V":[OD.real,OD.imag],
        "ED_phase_V":ED,"Eaq_phase_V":e["Xaq_ohm"]*I*math.cos(psi),
        "armature_mmf_At":theta,"armature_d_At":ad,"armature_q_At":aq,
        "ED_occ":occ,"mmf_without_load_leakage_At":occ["mmf_At"]["total_pair"]+ad,
        "loaded_leakage_Wb":leakage,"loaded_pole_flux_Wb":total_flux,
        "B_pole_T":Bp,"B_rotor_yoke_T":Br,"pole_pair_mmf_At":pole_mmf,"rotor_yoke_mmf_At":rotor_mmf,
        "field_mmf_At":mmf,"field_current_A":field,"field_margin_A":field_margin,
        "field_winding":{"turns_per_pole":turns,"turns_total":turns_total,"copper_area_mm2":area,
            "placement_mm":(turns+1)*step,"height_target_mm":h_target,
            "stack_with_end_supports_mm":(turns+1)*step+19,
            "core_height_remaining_mm":g["pole_core_height_mm"]-(turns+1)*step-19,
            "copper_length_m":length,"copper_mass_kg":8900*area*1e-6*length,
            "R75_ohm":R75,"R_ohm":R,
            "J_A_mm2":field/area,"J_margin_A_mm2":field_margin/area,
            "coil_voltage_V":field*R,"supply_voltage_V":field*R/.95,
            "supply_margin_V":field_margin*R/.95,
            "copper_loss_W":field**2*R,"copper_loss_margin_W":field_margin**2*R,
            "area_required_400V_mm2":.0216*(235+rotor_C)/310*length*field_margin/(.95*400),
            "current_density_margin_met":field_margin/area<=4.5,
            "supply_margin_met":field_margin*R/.95<=400}}

def no_load_voltage_for_mmf(cfg,target):
    """HESAP-115. Find bracket inside B-H range, no extrapolation."""
    if target<0:
        raise ValueError("Negative field MMK outside OCC")
    lo=0.
    if target==0:
        return 0.
    for hi in range(50,8001,50):
        try:
            a=magnetic(cfg,voltage=hi,extended=True)
        except ValueError:
            raise ValueError("Target not bracketed inside extended B-H data")
        if a["mmf_At"]["total_pair"]>=target:
            break
        lo=hi
    else:
        raise ValueError("Target exceeds extended OCC")
    for _ in range(50):
        m=(lo+hi)/2
        if magnetic(cfg,voltage=m,extended=True)["mmf_At"]["total_pair"]<target:
            lo=m
        else:
            hi=m
    return (lo+hi)/2

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--parameters",type=Path,default=ROOT/"parameters.json")
    parser.add_argument("--load",type=float,default=1.)
    parser.add_argument("--pf",type=float,default=.8)
    parser.add_argument("--leading",action="store_true")
    parser.add_argument("--voltage",type=float,default=6300)
    parser.add_argument("--stator-temperature",type=float,default=75)
    parser.add_argument("--rotor-temperature",type=float,default=75)
    parser.add_argument("--sweep",nargs="?",const="voltage",choices=("voltage","load"))
    parser.add_argument("--output",type=Path)
    args=parser.parse_args()
    cfg=json.loads(args.parameters.read_text(encoding="utf-8"))
    def point(load,voltage):
        return loaded(cfg,load,args.pf,args.leading,voltage,args.stator_temperature,args.rotor_temperature)
    if args.sweep:
        out=[point(args.load,cfg["rated"]["U_LL_V"]*f) for f in (.95,1,1.05)] if args.sweep=="voltage" else [point(i/20,args.voltage) for i in range(21)]
    else:
        out=point(args.load,args.voltage)
        try:
            E0=no_load_voltage_for_mmf(cfg,out["field_mmf_At"])
            out["fixed_field_no_load_voltage_V"]=E0
            out["voltage_regulation_pct"]=100*(E0-args.voltage)/args.voltage
        except ValueError:
            out["fixed_field_no_load_voltage_V"]=None
            out["voltage_regulation_pct"]=None
    data=json.dumps(out,ensure_ascii=False,indent=2,allow_nan=False)
    if args.output:
        args.output.write_text(data+"\n",encoding="utf-8")
    else:
        print(data)
if __name__=="__main__":
    main()
