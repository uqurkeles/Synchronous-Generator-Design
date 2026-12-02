"""ELK 516: executable geometry + conditional thermal iteration, SI internally.
No third-party dependencies. EM/loss inputs remain frozen report references.
"""
import argparse
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BASE = json.loads((ROOT / "baseline_v047.json").read_text(encoding="utf-8"))

def geometry(cfg):
    r, g = cfg["rated"], cfg["geometry"]
    p = 60*r["f_Hz"]/r["n_rpm"]
    if not p.is_integer() or p < 1:
        raise ValueError("Integer positive pole-pair count required")
    p = int(p)
    if min(g["air_gap_mm"], g["stator_length_mm"], g["slot_width_mm"], g["slot_depth_mm"]) <= 0:
        raise ValueError("Positive geometry required")
    D = round(2*p*g["pole_pitch_mm"]/math.pi)
    delta, L, z, bk = (g[k] for k in ("air_gap_mm","stator_length_mm","channels","channel_width_mm"))
    N, bo, ho = (g[k] for k in ("slots","slot_width_mm","slot_depth_mm"))
    Lfe = L-z*bk
    if Lfe <= 0 or z < 0 or bk <= 0 or N <= 0:
        raise ValueError("Invalid channel or slot geometry")
    Li = L-z*(bk-5*bk/(5+bk/delta))
    Dr = D-2*delta
    Da = D+2*(ho+g["stator_yoke_mm"])
    tauo = math.pi*D/N
    if tauo <= bo or Dr <= 0:
        raise ValueError("Invalid tooth or air-gap geometry")
    pole_arc = g["pole_cover"]*g["pole_pitch_mm"]
    if not 0 < g["pole_cover"] < 1:
        raise ValueError("Pole cover must lie between zero and one")
    edge_gap = delta/math.cos(math.pi*g["pole_cover"]/2)
    angle = math.pi*g["pole_cover"]/(2*p)
    root = Dr/2-g["pole_height_mm"]
    inner = root-g["rotor_yoke_mm"]
    Lp = L-g["pole_axial_shortening_mm"]
    hp = g["pole_height_mm"]-g["pole_shoe_height_mm"]
    if min(root,inner,Lp,hp) <= 0:
        raise ValueError("Invalid rotor dimensions")
    a, m, turns = g["parallel_paths"], r["phases"], g["turns_per_coil"]
    if a <= 0 or m != 3 or N%(a*m):
        raise ValueError("Invalid coil/branch count; 3 phases required")
    wa = N//(a*m)*turns
    za = 2*a*m*wa
    I = r["S_kVA"]*1000/(math.sqrt(3)*r["U_LL_V"])
    if not 0 < r["cos_phi"] <= 1:
        raise ValueError("Invalid power factor")
    cu = g["strand_width_mm"]*g["strand_height_mm"]*g["strands_per_conductor"]
    # Report HESAP-019 uses slot pitch rounded to 0.1 mm.
    y = g["coil_pitch_slots"]*round(tauo,1)
    lturn = 2*(L+1.4*y+2.5*g["end_exit_mm"]+20*g["end_spacing_mm"])
    offset = g["rotor_core_insulation_mm"]+g["rotor_strip_width_mm"]/2
    rotor_turn = 2*(g["pole_core_width_mm"]+Lp)+2*math.pi*offset
    envelope = g["pole_core_width_mm"]+2*(g["rotor_core_insulation_mm"]+g["rotor_strip_width_mm"])
    air_width = 2*(root+hp/2)*math.tan(math.pi/(2*p))-envelope
    if air_width <= 0:
        raise ValueError("Non-positive approximate rotor air opening")
    tooth = tauo-bo
    return {
        "p":p,"poles":2*p,"I_line_A":I,"U_phase_V":r["U_LL_V"]/math.sqrt(3),
        "P_kW":r["S_kVA"]*r["cos_phi"],"Q_abs_kVAr":r["S_kVA"]*math.sqrt(1-r["cos_phi"]**2),
        "Z_base_ohm":r["U_LL_V"]**2/(1000*r["S_kVA"]),
        "D_mm":D,"D_rotor_tip_mm":Dr,"D_outer_mm":Da,"gap_center_mm":delta,"gap_edge_mm":edge_gap,
        "L_total_mm":L,"L_iron_mm":Lfe,"L_effective_mm":Li,"packet_count":z+1,"packet_mm":Lfe/(z+1),
        "C_realized":r["S_kVA"]/((D/1000)**2*(Li/1000)*r["n_rpm"]),
        "slot_pitch_mm":tauo,"tooth_width_mm":tooth,"q":N/(2*p*m),"turns_branch":wa,
        "active_conductors":za,"active_per_slot":za/N,"copper_per_conductor_mm2":cu,
        "branch_current_A":I/a,"current_density_A_mm2":I/a/cu,"linear_loading_A_cm":za*I/a/(math.pi*D/10),
        "coil_pitch_mm":y,"stator_turn_mm":lturn,"end_turn_mm":lturn/2-L,
        "pole_arc_mm":pole_arc,"pole_chord_reference_mm":pole_arc*math.sin(angle)/angle,
        "pole_tip_chord_mm":2*(D/2-edge_gap)*math.sin(angle),
        "pole_axial_mm":Lp,"pole_core_height_mm":hp,"rotor_yoke_OD_mm":2*root,"rotor_yoke_ID_mm":2*inner,
        "rotor_turn_mm":rotor_turn,"rotor_coil_envelope_mm":envelope,
        "A_channel_m2":(math.pi*D-N*bo)*bk*z/1e6,
        "A_end_m2":2*N*tooth*g["end_exit_mm"]/1e6,
        "A_rotor_air_m2":2*p*hp*air_width/1e6,
    }

def pair(L1,L2,k1,k2,w1,w2,s1,s2,lam,alpha):
    """(334)-(367), two coupled symmetric regions; source s in W/m3."""
    d1,d2=k1-alpha*w1,k2-alpha*w2
    if min(d1,d2)<=0:
        raise ValueError("Outside positive-a^2 thermal model domain")
    a1,a2=math.sqrt(d1/lam),math.sqrt(d2/lam)
    E1,E2=s1/d1,s2/d2
    x1,x2=a1*L1/2,a2*L2/2
    e=a1*math.sinh(x1)*math.cosh(x2)+a2*math.sinh(x2)*math.cosh(x1)
    C1=(E2-E1)*a2*math.sinh(x2)/e
    C2=(E1-E2)*a1*math.sinh(x1)/e
    m1=E1+C1*math.sinh(x1)/x1
    m2=E2+C2*math.sinh(x2)/x2
    return {"theta1_mean":m1,"theta2_mean":m2,
            "mean_C":20+(L1*m1+L2*m2)/(L1+L2),
            "max_C":20+max(E1+C1,E2+C2),
            "junction_C":20+E1+C1*math.cosh(x1),
            "junction_residual_K":E1+C1*math.cosh(x1)-E2-C2*math.cosh(x2),
            "gradient_residual_K_m":C1*a1*math.sinh(x1)+C2*a2*math.sinh(x2)}

def rotor_h(v):
    # Historical chart readings used in v0.47, not a CFD correlation.
    points=[(6.75421,55),(10,73),(20,115),(30,148),(40,175),(50,200)]
    if not 6.75 <= v <= 50:
        raise ValueError("Outside historical rotor interpolation domain")
    for (x,y),(xx,yy) in zip(points,points[1:]):
        if v<=xx:
            return y+(v-x)*(yy-y)/(xx-x)
    return points[-1][1]

def thermal(cfg, speed=15, case="nominal", model=1, fan_pressure=500):
    # Until E-I are executable, block geometry/rating changes, not just warn.
    for key in ("rated","geometry","reference"):
        if cfg[key] != BASE[key]:
            raise ValueError("Thermal inputs frozen to v0.47 geometry/rating/reference; use --geometry-only")
    if not 5 <= speed <= 25 or fan_pressure < 0 or model not in (1,2):
        raise ValueError("Use 5-25 m/s, model 1 or 2, nonnegative pressure")
    g=geometry(cfg); ref=cfg["reference"]; t=cfg["thermal"]
    lam=t["copper_axial_W_mK"]; alpha=t["alpha_per_K"]; c_air=t["air_capacity_J_m3K"]; Tin=t["air_in_C"]
    qk=g["A_channel_m2"]*speed; qb=g["A_end_m2"]*speed
    h1=t["rotor_end_h"]; h2=rotor_h(qk/g["A_rotor_air_m2"])
    ar=.00442; ur=.13; Lr1=.20213055; Lr2=.41063055
    p20=ref["rotor_p75_W"][case]*255/310
    w=p20/(48*ar*(Lr1+Lr2))
    kr1,kr2=ur*h1/ar,ur*h2/ar
    t1=t2=Tin
    for _ in range(50):
        rot=pair(Lr1,Lr2,kr1,kr2,w,w,w+kr1*(t1-20),w+kr2*(t2-20),lam,alpha)
        qr1=48*Lr1*ur*h1*(rot["theta1_mean"]-(t1-20))
        qr2=48*Lr2*ur*h2*(rot["theta2_mean"]-(t2-20))
        t1,t2=Tin+qr1/(2*c_air*qb),Tin+qr2/(2*c_air*qk)
    inb,ink=Tin+qr1/(c_air*qb),Tin+qr2/(c_air*qk)
    tb,tk=inb,ink
    a=.00064512; u=.1792; N=180; L1=.6312; L2=.39
    w1=ref["stator_dc_75_W"]*255/310/(N*a*(L1+L2))
    w2=w1+ref["stator_extra_ac_W"]/(N*a*L2)
    hbb=(38.1988 if model==1 else 63.3323)*(speed/5)**.61
    hkb=(49.338 if model==1 else 81.8)*(speed/5)**.61
    hfe=1/(.0024/t["insulation_W_mK"]+t["contact_air_mm"]/1000/t["contact_air_W_mK"])
    hr1=1/(1/hbb+.0024/t["insulation_W_mK"])
    hr2=1/(1/hkb+1/hfe)
    hy=39.4055*(speed/5)**.75
    Ay=2*(math.pi/4*((g["D_outer_mm"]/1000)**2-(g["D_mm"]/1000)**2)-N*.018*.105)
    Ac=(math.pi*g["D_mm"]/1000-N*.018)*g["packet_mm"]/1000
    AT=6*Ay*t["lamination_axial_W_mK"]/(g["packet_mm"]/1000)
    F=hfe*u*g["packet_mm"]/1000*N
    Hy,Hc=hy*Ay,hy*Ac
    d=1+Hy/AT; K=d*Hc+Hy; c=K/(K+d*F); ia=d/(K+d*F)
    f=g["L_iron_mm"]/g["L_total_mm"]; pfe=ref["stator_iron_W"]/g["packet_count"]
    hs2=(1-f)*hr2+f*c*hfe
    ks1,ks2=u*hr1/a,u*hs2/a
    src=u/a*f*hfe*pfe*ia
    for _ in range(50):
        st=pair(L1,L2,ks1,ks2,w1,w2,w1+ks1*(tb-20),w2+ks2*(tk-20)+src,lam,alpha)
        qs1=N*u*L1*hr1*(st["theta1_mean"]-(tb-20))
        qs2=N*u*.06*hr2*(st["theta2_mean"]-(tk-20))
        qfe=g["packet_count"]*F*(c*(st["theta2_mean"]-(tk-20))-pfe*ia)
        pst=N*a*(L1*w1*(1+alpha*st["theta1_mean"])+L2*w2*(1+alpha*st["theta2_mean"]))
        tb,tk=inb+qs1/(2*c_air*qb),ink+(qs2+qfe+ref["stator_iron_W"])/(2*c_air*qk)
    prot=p20*(1+alpha*(rot["mean_C"]-20))
    if max(abs(prot-qr1-qr2),abs(pst-qs1-qs2-qfe))>1e-5:
        raise ArithmeticError("Thermal iteration energy balance did not converge")
    fe=20+pfe*ia+(1-c)*(st["max_C"]-20)+c*(tk-20)
    ty=tk+(fe-tk)/d
    known=(ref["stator_iron_W"]+ref["pole_surface_W"]+ref["friction_W"]+ref["front_metal_W"]+pst+prot*t["exciter_loss_factor"]/t["exciter_efficiency"])/1000
    fan=(qk+qb)*fan_pressure/t["fan_efficiency"]/1000
    return {"status":"conditional_model_not_validated","case":case,"model":model,"speed_m_s":speed,
            "flow_m3_s":qk+qb,"rotor_side_h_W_m2K":h2,"rotor":rot,"stator":st,
            "iron_max_C":1.5*fe-.5*ty,"rotor_copper_kW":prot/1000,"stator_copper_kW":pst/1000,
            "rotor_energy_residual_W":prot-qr1-qr2,"stator_energy_residual_W":pst-qs1-qs2-qfe,
            "known_loss_no_fan_kW":known,"fan_kW":fan,"efficiency_no_fan_pct":100*g["P_kW"]/(g["P_kW"]+known),
            "efficiency_with_fan_pct":100*g["P_kW"]/(g["P_kW"]+known+fan),
            "rotor_criterion_met":rot["max_C"]<=t["temperature_limit_C"],
            "air_out_end_C":2*tb-inb,"air_out_channel_C":2*tk-ink}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--parameters",type=Path,default=ROOT/"parameters.json")
    parser.add_argument("--geometry-only",action="store_true")
    parser.add_argument("--channel-speed",type=float,default=15)
    parser.add_argument("--case",choices=("nominal","margin","maximum"),default="nominal")
    parser.add_argument("--model",type=int,choices=(1,2),default=1)
    parser.add_argument("--fan-pressure",type=float,default=500)
    parser.add_argument("--output",type=Path)
    args=parser.parse_args()
    cfg=json.loads(args.parameters.read_text(encoding="utf-8"))
    out={"geometry":geometry(cfg),"em_reference_not_recomputed":cfg["reference"]}
    if not args.geometry_only:
        out["thermal"]=thermal(cfg,args.channel_speed,args.case,args.model,args.fan_pressure)
    data=json.dumps(out,indent=2,ensure_ascii=False)
    if args.output:
        args.output.write_text(data+"\n",encoding="utf-8")
    else:
        print(data)
if __name__=="__main__":
    main()
