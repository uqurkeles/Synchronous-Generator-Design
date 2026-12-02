"""Coupled E-J electrothermal fixed point for the established geometry.
Legacy design_model.thermal is unchanged. No FEM/CFD or thermal qualification.
"""
import argparse
import json
import math
from pathlib import Path
from design_model import BASE, ROOT, geometry, pair, rotor_h
from loss_model import losses

ALPHA=1/255

def heat_solution(cfg, g, budget, speed, model, include_metal_air):
    t=cfg["thermal"]
    lam=t["copper_axial_W_mK"]; c_air=t["air_capacity_J_m3K"]; Tin=t["air_in_C"]
    qk=g["A_channel_m2"]*speed; qb=g["A_end_m2"]*speed
    h1=t["rotor_end_h"]; h2=rotor_h(qk/g["A_rotor_air_m2"])
    # J: equivalent sections and cooling paths for baseline geometry.
    ar=.00442; ur=.13; Lr1=.20213055; Lr2=.41063055
    op=budget["operating_point"]
    p20=budget["rotor_copper_W"]*255/(235+op["rotor_C"])
    w=p20/(48*ar*(Lr1+Lr2))
    kr1,kr2=ur*h1/ar,ur*h2/ar
    t1=t2=Tin
    for _ in range(100):
        rot=pair(Lr1,Lr2,kr1,kr2,w,w,w+kr1*(t1-20),w+kr2*(t2-20),lam,ALPHA)
        qr1=48*Lr1*ur*h1*(rot["theta1_mean"]-(t1-20))
        qr2=48*Lr2*ur*h2*(rot["theta2_mean"]-(t2-20))
        n1,n2=Tin+qr1/(2*c_air*qb),Tin+qr2/(2*c_air*qk)
        if max(abs(n1-t1),abs(n2-t2))<1e-10:
            break
        t1,t2=n1,n2
    else:
        raise ArithmeticError("Rotor air iteration not converged")
    # Sensitivity only: place surface/metal heat in air after rotor, not in rotor copper.
    extra_b=budget["front_metal_W"] if include_metal_air else 0.
    extra_k=budget["iron"]["surface_W"] if include_metal_air else 0.
    inb,ink=Tin+(qr1+extra_b)/(c_air*qb),Tin+(qr2+extra_k)/(c_air*qk)
    tb,tk=inb,ink
    a=.00064512; u=.1792; N=180; L1=.6312; L2=.39
    dc20=budget["stator"]["dc_W"]*255/(235+op["stator_C"])
    extra20=(budget["stator"]["circulating_W"]+budget["stator"]["skin_W"])*255/(235+op["stator_ac_C"])
    w1=dc20/(N*a*(L1+L2))
    w2=w1+extra20/(N*a*L2)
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
    f=g["L_iron_mm"]/g["L_total_mm"]
    pfe=budget["iron"]["total_W"]/g["packet_count"]
    hs2=(1-f)*hr2+f*c*hfe
    ks1,ks2=u*hr1/a,u*hs2/a
    src=u/a*f*hfe*pfe*ia
    for _ in range(100):
        st=pair(L1,L2,ks1,ks2,w1,w2,w1+ks1*(tb-20),w2+ks2*(tk-20)+src,lam,ALPHA)
        qs1=N*u*L1*hr1*(st["theta1_mean"]-(tb-20))
        qs2=N*u*.06*hr2*(st["theta2_mean"]-(tk-20))
        qfe=g["packet_count"]*F*(c*(st["theta2_mean"]-(tk-20))-pfe*ia)
        nb,nk=inb+qs1/(2*c_air*qb),ink+(qs2+qfe+budget["iron"]["total_W"])/(2*c_air*qk)
        if max(abs(nb-tb),abs(nk-tk))<1e-10:
            break
        tb,tk=nb,nk
    else:
        raise ArithmeticError("Stator air iteration not converged")
    prot=p20*(1+ALPHA*(rot["mean_C"]-20))
    pst=N*a*(L1*w1*(1+ALPHA*st["theta1_mean"])+L2*w2*(1+ALPHA*st["theta2_mean"]))
    fe=20+pfe*ia+(1-c)*(st["max_C"]-20)+c*(tk-20)
    ty=tk+(fe-tk)/d
    air_b,air_k=2*tb-inb,2*tk-ink
    assigned=prot+pst+budget["iron"]["total_W"]+extra_b+extra_k
    air_heat=c_air*(qb*(air_b-Tin)+qk*(air_k-Tin))
    return {"rotor":rot,"stator":st,"iron_max_C":1.5*fe-.5*ty,
            "stator_active_mean_C":20+st["theta2_mean"],
            "stator_end_mean_C":20+st["theta1_mean"],
            "rotor_copper_W":prot,"stator_copper_W":pst,
            "flow_m3_s":qb+qk,"flow_end_m3_s":qb,"flow_channel_m3_s":qk,
            "air_out_end_C":air_b,"air_out_channel_C":air_k,
            "rotor_side_h_W_m2K":h2,"heat_assigned_to_air_W":assigned,
            "air_heat_W":air_heat,
            "residual_W":{"rotor":prot-qr1-qr2,"stator":pst-qs1-qs2-qfe,"air":assigned-air_heat}}

def coupled(cfg,speed=15,load=1,pf=None,leading=False,voltage=None,margin=0.,
            model=1,fan_pressure=500,include_metal_air=False):
    if any(cfg[k]!=BASE[k] for k in ("rated","geometry")):
        raise ValueError("Coupled model restricted to original geometry and rating")
    t=cfg["thermal"]; g=geometry(cfg)
    if not 5<=speed<=25 or model not in (1,2) or not math.isfinite(fan_pressure) or fan_pressure<0:
        raise ValueError("Use 5–25 m/s, model 1/2 and nonnegative finite fan pressure")
    if not 20<=t["air_in_C"]<=60 or not 0<t["fan_efficiency"]<=1:
        raise ValueError("Inlet 20–60 C and positive fan efficiency <=1 required")
    if any(not math.isfinite(t[k]) or t[k]<=0 for k in ("copper_axial_W_mK","air_capacity_J_m3K",
           "insulation_W_mK","contact_air_W_mK","lamination_axial_W_mK","rotor_end_h")) or t["contact_air_mm"]<0:
        raise ValueError("Invalid thermal parameters")
    if t["exciter_loss_factor"]!=1.05:
        raise ValueError("Coupled I model uses the established 1.05 excitation loss factor")
    fan=(g["A_channel_m2"]+g["A_end_m2"])*speed*fan_pressure/t["fan_efficiency"]
    temps=[75.,75.,75.]  # stator average, active region average, rotor average
    trace=[]
    for iteration in range(1,101):
        budget=losses(cfg,load,pf,leading,voltage,temps[0],temps[2],
                      "surface",fan,t["exciter_efficiency"],margin,stator_ac_C=temps[1])
        sol=heat_solution(cfg,g,budget,speed,model,include_metal_air)
        targets=[sol["stator"]["mean_C"],sol["stator_active_mean_C"],sol["rotor"]["mean_C"]]
        residual=max(abs(a-b) for a,b in zip(temps,targets))
        trace.append({"iteration":iteration,"stator_mean_C":targets[0],
                      "stator_active_mean_C":targets[1],"rotor_mean_C":targets[2],
                      "field_A":budget["operating_point"]["field_A"],"temperature_residual_K":residual})
        if not all(math.isfinite(x) and 20<=x<=180 for x in targets):
            raise ValueError("Mean temperatures outside I model domain 20–180 C; not a valid solution")
        if residual<1e-8:
            break
        temps=[(a+b)/2 for a,b in zip(temps,targets)]
    else:
        raise ArithmeticError("Electrothermal iteration did not converge")
    sol["residual_W"]["I_J_stator"]=sol["stator_copper_W"]-budget["stator"]["total_W"]
    sol["residual_W"]["I_J_rotor"]=sol["rotor_copper_W"]-budget["rotor_copper_W"]
    if max(abs(v) for v in sol["residual_W"].values())>1e-3:
        raise ArithmeticError("I-J or local air energy balance did not converge")
    limit=t["temperature_limit_C"]
    # Same H resistance reference, derive it from current and computed loss instead of frozen value.
    field=budget["operating_point"]["field_A"]
    supply=budget["rotor_copper_W"]/field/.95 if field else 0.
    return {"status":"conditional_coupled_model_not_validated",
        "speed_m_s":speed,"model":model,"include_metal_air":include_metal_air,
        "alpha_per_K":ALPHA,"temperature_residual_K":residual,"iterations":iteration,
        "iteration_trace":trace,"thermal":sol,"loss":budget,
        "rotor_criterion_met":sol["rotor"]["max_C"]<=limit,
        "stator_longitudinal_criterion_met":sol["stator"]["max_C"]<=limit,
        "temperature_limit_C":limit,"field_supply_V":supply,"supply_400V_met":supply<=400,
        "known_loss_not_assigned_to_local_air_W":budget["known_loss_W"]-sol["heat_assigned_to_air_W"],
        "limitations":["stator transverse hot spot not solved","rotor iron temperature not solved",
           "fan pressure prescribed, no pressure-flow network","unassigned losses not zero",
           "material, field factors and convection approximate","no transient or mechanical validation"]}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--parameters",type=Path,default=ROOT/"parameters.json")
    p.add_argument("--speed",type=float,default=15)
    p.add_argument("--load",type=float,default=1)
    p.add_argument("--pf",type=float,default=.8)
    p.add_argument("--leading",action="store_true")
    p.add_argument("--voltage",type=float,default=6300)
    p.add_argument("--margin",type=float,default=0)
    p.add_argument("--model",type=int,choices=(1,2),default=1)
    p.add_argument("--fan-pressure",type=float,default=500)
    p.add_argument("--include-metal-air",action="store_true")
    p.add_argument("--sweep",action="store_true")
    p.add_argument("--output",type=Path)
    args=p.parse_args()
    cfg=json.loads(args.parameters.read_text(encoding="utf-8"))
    def point(speed):
        return coupled(cfg,speed,args.load,args.pf,args.leading,args.voltage,args.margin,
                       args.model,args.fan_pressure,args.include_metal_air)
    if args.sweep:
        out=[]
        for speed in range(5,26):
            try:
                out.append(point(speed))
            except (ValueError,ArithmeticError) as exc:
                out.append({"speed_m_s":speed,"status":"outside_model_or_not_converged","reason":str(exc)})
    else:
        out=point(args.speed)
    data=json.dumps(out,ensure_ascii=False,indent=2,allow_nan=False)
    if args.output:
        args.output.write_text(data+"\n",encoding="utf-8")
    else:
        print(data)
if __name__=="__main__":
    main()
