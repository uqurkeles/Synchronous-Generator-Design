"""I: conditional loss budget, HESAP-125–147. Original machine only."""
import argparse
import json
import math
from pathlib import Path
from design_model import BASE, ROOT, geometry
from electrical_model import electrical
from magnetic_model import magnetic
from excitation_model import loaded

ASSUMPTIONS=json.loads((ROOT/"loss_assumptions.json").read_text(encoding="utf-8"))

def specific_iron(B,f,thickness,sigma_H,sigma_W,eddy_factor=1):
    if min(B,f,thickness,sigma_H,sigma_W,eddy_factor)<0:
        raise ValueError("Nonnegative iron-loss inputs required")
    return sigma_H*f/100*B**2,eddy_factor*sigma_W*thickness**2*(f/100)**2*B**2

def losses(cfg,load=1.,pf=None,leading=False,voltage=None,stator_C=75.,rotor_C=75.,
           iron_method="surface",fan_W=0.,exciter_efficiency=.95,margin=0.,stator_ac_C=None):
    if any(cfg[k]!=BASE[k] for k in ("rated","geometry")):
        raise ValueError("I model restricted to baseline geometry and rating")
    if iron_method not in ("surface","combined"):
        raise ValueError("Select surface or combined method, never both")
    if not all(math.isfinite(x) for x in (fan_W,exciter_efficiency,margin)) or fan_W<0 or not 0<exciter_efficiency<=1 or margin<0:
        raise ValueError("Invalid system inputs")
    stator_ac_C=stator_C if stator_ac_C is None else stator_ac_C
    if not all(20<=v<=180 for v in (stator_C,rotor_C,stator_ac_C)):
        raise ValueError("Temperature scenario restricted to 20–180 C, not safe operating limits")
    g=geometry(cfg); d=cfg["geometry"]; r=cfg["rated"]; a=ASSUMPTIONS
    s=a["steel"]; ps=a["pole_surface"]; ac=a["ac_copper"]
    U=r["U_LL_V"] if voltage is None else voltage
    x=loaded(cfg,load,pf,leading,U,stator_C,rotor_C,margin)
    e=electrical(cfg,temperature=stator_C,transient=False)
    I=x["I_line_A"]; f=r["f_Hz"]
    # HESAP-127–130. No-load characteristic at terminal voltage,
    # not the loaded ED flux; only a proxy if terminal voltage changes.
    mag=magnetic(cfg,voltage=U,extended=True)
    D=g["D_mm"]/1000; Da=g["D_outer_mm"]/1000
    h=d["slot_depth_mm"]/1000; L=g["L_iron_mm"]/1000
    N=d["slots"]; bo=d["slot_width_mm"]/1000
    bd=math.pi*(D+h)/N-bo
    Gd=s["density_kg_m3"]*s["stack_factor"]*L*N*bd*h
    Gb=s["density_kg_m3"]*s["stack_factor"]*L*math.pi/4*(Da**2-(D+2*h)**2)
    def fe_parts(B,mass,factor,eddy_factor=1):
        ph,pw=specific_iron(B,f,s["thickness_mm"],s["sigma_H"],s["sigma_W"],eddy_factor)
        return {"hysteresis_W":ph*mass*factor,"eddy_W":pw*mass*factor,
                "total_W":(ph+pw)*mass*factor}
    tooth=fe_parts(mag["B_tooth_apparent_T"],Gd,s["tooth_workmanship"],s["tooth_eddy_factor"])
    tooth_actual=fe_parts(mag["B_tooth_T"],Gd,s["tooth_workmanship"],s["tooth_eddy_factor"])
    yoke=fe_parts(mag["B_stator_yoke_T"],Gb,s["yoke_factor"])
    iron=tooth["total_W"]+yoke["total_W"]
    # HESAP-131–137, approximate chart factors held fixed at baseline geometry.
    Bc=ps["beta"]*mag["carter"]*mag["B_gap_T"]
    tau_cm=g["slot_pitch_mm"]/10
    py=ps["k0"]*(N*r["n_rpm"]/10000)**1.5*(Bc*tau_cm/.10)**2
    area=g["poles"]*g["pole_arc_mm"]/1000*g["pole_axial_mm"]/1000
    surface=py*ps["mean_ratio"]*area
    cprime=(ps["combined_c"]+d["pole_cover"])/2
    combined=(ps["combined_kv"]-1)/cprime*iron
    extra_iron=surface if iron_method=="surface" else combined
    # HESAP-138–141. Fixed speed, graph reference for original geometry.
    front=a["front_metal"]["W_per_cm"]*math.pi*D*100*(I/g["I_line_A"])**2
    friction=a["friction"]["fraction_kVA"]*r["S_kVA"]*1000
    # HESAP-142–144. Physical insulated strand height, no assembly allowance.
    hc=d["strand_height_mm"]/10
    h_ins=(d["strand_height_mm"]+ac["insulation_height_mm"])/10
    r_slot=(d["strands_per_conductor"]*d["strand_width_mm"]/d["slot_width_mm"])*(h_ins/hc)
    m=d["turns_per_coil"]; n=2*m
    lam=L/(g["stator_turn_mm"]/2000)
    k=.00467*(f/50)**2*(r_slot*lam*n**2*hc**2/m)**2
    ks=.1*lam*ac["phase_factor"]*(f/50)**2*(r_slot*n*hc**2)**2
    KR=1+k+ks
    dc=3*I**2*e["Rdc_ohm"]
    # Extra AC heat is generated in active region. Preserve the historical
    # coefficient at equal temperature, but scale its resistive part locally.
    ac_ratio=(235+stator_ac_C)/(235+stator_C)
    circulating=dc*k*ac_ratio; skin=dc*ks*ac_ratio
    stator=dc+circulating+skin
    # Keep the historical AC factors constant apart from local resistive scaling.
    # G phasor still uses DC resistance, in line with HESAP-107.
    rotor=x["field_winding"]["copper_loss_margin_W"]
    excitation=1.05*rotor/exciter_efficiency
    no_load=iron+extra_iron+friction
    load_loss=stator+front
    total=no_load+load_loss+excitation+fan_W
    output=load*r["S_kVA"]*1000*x["pf"]
    return {"status":"conditional_known_loss_budget_not_validated","iron_method":iron_method,
        "operating_point":{"load_pu":load,"pf":x["pf"],"leading":leading,"U_LL_V":U,"I_A":I,
            "stator_C":stator_C,"stator_ac_C":stator_ac_C,"rotor_C":rotor_C,"field_A":x["field_margin_A"],"field_margin":margin},
        "iron":{"tooth_mass_kg":Gd,"yoke_mass_kg":Gb,"tooth_B_apparent_T":mag["B_tooth_apparent_T"],
            "yoke_B_T":mag["B_stator_yoke_T"],"tooth":tooth,"tooth_actual_B_alternative_W":tooth_actual["total_W"],
            "yoke":yoke,"total_W":iron,"pole_pulsation_T":Bc,"slot_passing_Hz":N*r["n_rpm"]/60,
            "pole_surface_area_m2":area,"peak_surface_W_m2":py,"surface_W":surface,
            "combined_W":combined,"selected_extra_W":extra_iron},
        "stator":{"r_slot":r_slot,"active_length_ratio":lam,"circulating_factor":k,"skin_factor":ks,
            "KR":KR,"KR_effective":1+(k+ks)*ac_ratio,"Rdc_ohm":e["Rdc_ohm"],"Rac_ohm":(1+(k+ks)*ac_ratio)*e["Rdc_ohm"],
            "dc_W":dc,"circulating_W":circulating,"skin_W":skin,"total_W":stator},
        "rotor_copper_W":rotor,"excitation_overhead_W":excitation-rotor,
        "front_metal_W":front,"friction_W":friction,"fan_W":fan_W,
        "no_load_group_W":no_load,"load_group_W":load_loss,"excitation_group_W":excitation,
        "known_loss_W":total,"output_W":output,"system_input_W":output+total,
        "system_efficiency_pct":100*output/(output+total),
        "unresolved_losses":a["unresolved"]}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--parameters",type=Path,default=ROOT/"parameters.json")
    p.add_argument("--load",type=float,default=1)
    p.add_argument("--pf",type=float,default=.8)
    p.add_argument("--leading",action="store_true")
    p.add_argument("--voltage",type=float,default=6300)
    p.add_argument("--stator-temperature",type=float,default=75)
    p.add_argument("--rotor-temperature",type=float,default=75)
    p.add_argument("--iron-method",choices=("surface","combined"),default="surface")
    p.add_argument("--fan-W",type=float,default=0)
    p.add_argument("--exciter-efficiency",type=float,default=.95)
    p.add_argument("--sweep",action="store_true")
    p.add_argument("--output",type=Path)
    args=p.parse_args()
    cfg=json.loads(args.parameters.read_text(encoding="utf-8"))
    def point(load):
        return losses(cfg,load,args.pf,args.leading,args.voltage,args.stator_temperature,
                      args.rotor_temperature,args.iron_method,args.fan_W,args.exciter_efficiency)
    out=[point(i/20) for i in range(21)] if args.sweep else point(args.load)
    data=json.dumps(out,indent=2,ensure_ascii=False,allow_nan=False)
    if args.output:
        args.output.write_text(data+"\n",encoding="utf-8")
    else:
        print(data)
if __name__=="__main__":
    main()
