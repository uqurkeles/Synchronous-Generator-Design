"""CAD-000: independently measure baseline DXF geometry; no FEM/production approval."""
from pathlib import Path
from collections import Counter, defaultdict
import math
import json
import ezdxf

ROOT=Path(__file__).resolve().parents[1]
def read(name):
    return list(ezdxf.readfile(ROOT/"AutoCAD"/"Geometry"/(name+".dxf")).modelspace())
def vertices(e):
    if e.dxftype()=="LINE":
        return [(e.dxf.start.x,e.dxf.start.y),(e.dxf.end.x,e.dxf.end.y)]
    return [(e.dxf.radius*math.cos(math.radians(t)),e.dxf.radius*math.sin(math.radians(t)))
            for t in (e.dxf.start_angle,e.dxf.end_angle)]
def components(entities):
    edges=defaultdict(list)
    for e in entities:
        a,b=[tuple(round(v*10000) for v in pt) for pt in vertices(e)]
        edges[a].append(b);edges[b].append(a)
    seen=set();result=[]
    for p in edges:
        if p in seen:continue
        stack=[p];seen.add(p);degree=Counter()
        while stack:
            q=stack.pop();degree[len(edges[q])]+=1
            for t in edges[q]:
                if t not in seen:seen.add(t);stack.append(t)
        result.append(dict(degree))
    return result
def near(a,b,tol=1e-5):
    assert abs(a-b)<=tol,(a,b)
def rects(entities,layer):
    lines=[e for e in entities if e.dxf.layer==layer]
    assert len(lines)%4==0
    out=[]
    for i in range(0,len(lines),4):
        es=lines[i:i+4];v=[vertices(e) for e in es]
        for k in range(4):
            near(math.dist(v[k][1],v[(k+1)%4][0]),0)
        p=[x[0] for x in v]
        side=[math.dist(p[k],p[(k+1)%4]) for k in range(4)]
        near(side[0],side[2]);near(side[1],side[3])
        near(sum((p[1][k]-p[0][k])*(p[2][k]-p[1][k]) for k in (0,1)),0,.001)
        out.append(p)
    return out
def distance(p,a,b):
    u=[b[i]-a[i] for i in (0,1)]
    t=max(0,min(1,sum((p[i]-a[i])*u[i] for i in (0,1))/sum(x*x for x in u)))
    return math.dist(p,[a[i]+t*u[i] for i in (0,1)])
def apart(p,q):
    # Separating axis test on two convex rectangles, including touching.
    for s in (p,q):
        for k in range(4):
            a,b=s[k],s[(k+1)%4];n=(b[1]-a[1],a[0]-b[0])
            u=[x*n[0]+y*n[1] for x,y in p];v=[x*n[0]+y*n[1] for x,y in q]
            if max(u)<min(v) or max(v)<min(u):return True
    return False
def run():
    stat=read("Stator_Section");rot=read("Rotor_Section");slot=read("Stator_Slot_Detail")
    detail=read("Rotor_Coil_Detail");assembly=read("Generator_Assembly");axial=read("Axial_Section")
    assert sorted(components(stat),key=lambda d:sum(d.values()))==[{2:4},{2:720}]
    assert sorted(components([e for e in rot if e.dxf.layer!="ROTOR_COIL"]),key=lambda d:sum(d.values()))==[{2:4},{2:888,3:48}]
    arcs=[e for e in stat if e.dxftype()=="ARC"]
    radii=Counter(round(e.dxf.radius,6) for e in arcs)
    assert radii=={1260.5:180,1475.5:4}
    lines=[e for e in stat if e.dxftype()=="LINE"]
    for i in range(180):
        v=[vertices(e) for e in lines[3*i:3*i+3]]
        near(math.dist(*v[1]),18)
        a=2*math.pi*i/180
        for p in v[1]:
            near(p[0]*math.cos(a)+p[1]*math.sin(a),1365.5)
    cu=rects(assembly,"STATOR_COIL")
    assert len(cu)==360
    for i,p in enumerate(cu):
        ang=2*math.pi*(i//2)/180
        for x,y in p:
            z=x*math.cos(ang)+y*math.sin(ang)
            tang=-x*math.sin(ang)+y*math.cos(ang)
            assert abs(tang)<=9 and 1260.5<z<1365.5
    wind=rects(rot,"ROTOR_COIL")
    assert len(wind)==48
    gap=float("inf")
    for i,p in enumerate(wind):
        near(math.dist(p[0],p[1]),34)
        near(math.dist(p[1],p[2]),130)
        for q in wind[i+1:]:
            assert apart(p,q),"Rotor copper regions overlap"
            gap=min(gap,*[distance(x,y[k],y[(k+1)%4]) for xlist,y in ((p,q),(q,p)) for x in xlist for k in range(4)])
    near(gap,36.395678,1e-5)
    for i,p in enumerate(wind):
        ang=2*math.pi*(i//2)/24
        for x,y in p:
            z=x*math.cos(ang)+y*math.sin(ang)
            tang=-x*math.sin(ang)+y*math.cos(ang)
            assert 88.25-1e-6<=abs(tang)<=122.25+1e-6
            assert 1068-1e-6<=z<=1198+1e-6
    poles=[e for e in rot if e.dxf.layer=="POLE"]
    assert len(poles)==24*38
    for i in range(24):
        v=[vertices(e)[0] for e in poles[38*i:38*(i+1)]]
        for j,pt in enumerate(v[3:36]):
            x=-123.75+j*247.5/32
            near(1260.5-math.hypot(*pt),5/math.cos(math.pi*x/330))
    ins=rects(slot,"INSULATION");copper=rects(slot,"COPPER")
    assert len(ins)==2 and len(copper)==32
    for p in copper:
        near(math.dist(p[0],p[1]),5);near(math.dist(p[1],p[2]),3)
        assert any(all(min(x[0] for x in q)<v[0]<max(x[0] for x in q) and min(x[1] for x in q)<v[1]<max(x[1] for x in q) for v in p) for q in ins)
    assert len(rects(detail,"COPPER"))==206
    assert len(rects(detail,"DEAD_TURN"))==2
    packets=rects(axial,"STATOR")
    assert len(packets)==14
    for p in packets:near(math.dist(p[0],p[1]),330/7)
    for sign in (-1,1):
        spans=sorted((min(v[0] for v in p),max(v[0] for v in p)) for p in packets if sign*p[0][1]>0)
        near(spans[0][0],-195);near(spans[-1][1],195)
        for x,y in zip(spans,spans[1:]):near(y[0]-x[1],10)
    return {"status":"baseline_geometry_checks_passed_not_production_approved",
            "stator_contours":2,"stator_slots":180,"stator_coil_regions":len(cu),
            "rotor_poles":24,"rotor_coil_regions":len(wind),"min_rotor_copper_separation_mm":gap,
            "center_gap_mm":5,"edge_gap_mm":5/math.cos(math.pi*.375),
            "minimum_slot_corner_yoke_mm":1475.5-math.hypot(1365.5,9),
            "slot_width_remaining_after_allowance_mm":.24,"slot_depth_extra_mm":24.42,
            "rotor_support_axial_model_radial_remaining_mm":8.6,
            "open":["actual AutoCAD visual inspection","stator filler and wedge fixation","rotor support and mechanical tolerances","shaft and damper","stator end winding overhang","complete intersection and manufacturability assessment"]}
if __name__=="__main__":
    print(json.dumps(run(),indent=2))
