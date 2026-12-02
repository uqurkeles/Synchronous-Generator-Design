// Regenerate committed DXF, FEMM Lua, SVG and geometry checks from repository inputs.
const fs=require("fs"),path=require("path");
const root=path.resolve(__dirname,"..");
const cfg=JSON.parse(fs.readFileSync(path.join(root,"Analytical_Design/parameters.json"),"utf8"));
const bh=JSON.parse(fs.readFileSync(path.join(root,"Analytical_Design/bh_approximate.json"),"utf8"));
function generate(cfg,bh){
 const g=cfg.geometry,r=cfg.rated,p=60*r.f_Hz/r.n_rpm,P=2*p,N=g.slots,R=Math.round(P*g.pole_pitch_mm/Math.PI)/2,Ro=R+g.slot_depth_mm+g.stator_yoke_mm,rt=R-g.air_gap_mm,ry=rt-g.pole_height_mm,ri=ry-g.rotor_yoke_mm,ys=rt-g.pole_shoe_height_mm,w=g.slot_width_mm/2,bc=g.pole_core_width_mm/2,u=g.pole_cover*g.pole_pitch_mm/2,step=2*Math.PI/P,st=2*Math.PI/N,ma=Math.asin(w/R),fa=Math.asin(bc/ry),pitch=g.pole_pitch_mm,coilw=g.rotor_strip_width_mm,ins=g.rotor_core_insulation_mm,h=g.rotor_coil_height_mm,y0=ry+9.5,y1=y0+h;
 const f=n=>Number(n.toFixed(8)),pt=(x,y,a=0)=>[f(y*Math.cos(a)-x*Math.sin(a)),f(y*Math.sin(a)+x*Math.cos(a))],rad=(R,a)=>pt(0,R,a),deg=a=>a*180/Math.PI,norm=a=>(a%360+360)%360;
 const L=(a,b,layer)=>({t:"line",a,b,layer}),A=(radius,a,b,layer)=>({t:"arc",radius,a,b,layer}),label=(x,y,s,h=5,layer="TEXT")=>({t:"text",a:[x,y],s,h,layer});
 const poly=(points,layer)=>points.map((a,i)=>L(a,points[(i+1)%points.length],layer));
 const rect=(x1,y1,x2,y2,layer)=>poly([[x1,y1],[x2,y1],[x2,y2],[x1,y2]],layer);
 const stat=[],rot=[],coil=[],stCu=[],blocks=[],shaft=[],outside=[];
 for(let i=0;i<N;i++){
  let a=i*st,slot=[pt(-w,Math.sqrt(R*R-w*w),a),pt(-w,R+g.slot_depth_mm,a),pt(w,R+g.slot_depth_mm,a),pt(w,Math.sqrt(R*R-w*w),a)];
  for(let j=0;j<3;j++)stat.push(L(slot[j],slot[j+1],"STATOR"));
  stat.push(A(R,a+ma,a+st-ma,"STATOR"));
  for(let k=0;k<2;k++){
   let yy=R+g.slot_depth_mm-2.9-30.24-k*(30.24+8.8);
   let pts=[pt(-5.88,yy,a),pt(5.88,yy,a),pt(5.88,yy+30.24,a),pt(-5.88,yy+30.24,a)];
   stCu.push(...poly(pts,"STATOR_COIL"));
  }
 }
 for(let i=0;i<4;i++){stat.push(A(Ro,i*Math.PI/2,(i+1)*Math.PI/2,"STATOR"));shaft.push(A(ri,i*Math.PI/2,(i+1)*Math.PI/2,"YOKE"));outside.push(A(Ro+200,i*Math.PI/2,(i+1)*Math.PI/2,"BOUNDARY"))}
 blocks.push({p:rad(Ro-50,0),m:"StatorSteel",mesh:18},{p:[0,0],m:"Air",mesh:65},{p:rad(ry-50,0),m:"RotorSteel",mesh:20},{p:rad(R-2,0),m:"Air",mesh:3},{p:rad(Ro+100,0),m:"Air",mesh:45});
 const poleProfile=Array.from({length:33},(_,i)=>{let x=-u+2*u*i/32,rr=R-g.air_gap_mm/Math.cos(Math.PI*x/pitch),a=x/R;return [rr*Math.sin(a),rr*Math.cos(a)]});
 for(let i=0;i<P;i++){
  let a=i*step,foot=Math.sqrt(ry*ry-bc*bc),xl=poleProfile[0][0],xr=poleProfile.at(-1)[0],points=[[-bc,foot],[-bc,ys],[xl,ys],...poleProfile,[xr,ys],[bc,ys],[bc,foot]].map(([x,y])=>pt(x,y,a));
  for(let k=0;k<points.length-1;k++)rot.push(L(points[k],points[k+1],"POLE"));
  rot.push(A(ry,a-fa,a+fa,"POLE_ROOT"),A(ry,a+fa,a+step-fa,"YOKE"));
  blocks.push({p:pt(0,(ry+ys)/2,a),m:"PoleSteel",mesh:12});
  for(let s of [-1,1]){
   let x1=s*(bc+ins),x2=s*(bc+ins+coilw),rr=[[x1,y0],[x2,y0],[x2,y1],[x1,y1]].map(([x,y])=>pt(x,y,a));
   coil.push(...poly(rr,"ROTOR_COIL"));blocks.push({p:pt((x1+x2)/2,(y0+y1)/2,a),m:"FieldCopper",mesh:7,turns:s*(i%2===0?1:-1)*g.rotor_turns});
  }
 }
 const rotor=[...shaft,...rot,...coil],assembly=[...stat,...rotor,...stCu];
 // CAD detail: local coordinates, radial depth measured from mouth toward slot bottom.
 const slotDetail=[...rect(-9,0,9,105,"STATOR"),...rect(-9,0,9,5,"WEDGE")];
 for(let k=0;k<2;k++){
  let bot=105-2.9-30.24-k*(30.24+8.8);
  slotDetail.push(...rect(-8.28,bot-2.4,8.28,bot+30.24+2.4,"INSULATION"));
  for(let j=0;j<8;j++)for(let i=0;i<2;i++){
   let x=-5.88+i*5.88+.44,y=bot+j*3.78+.39;
   slotDetail.push(...rect(x,y,x+5,y+3,"COPPER"));
  }
 }
 slotDetail.push(label(14,101,"18 x 105 mm slot",3),label(14,90,"2 x 8 strands / layer",3),label(14,79,"5 x 3 mm copper",3),label(14,68,"Main insulation 2.4 mm",3),label(14,57,"Interlayer 8.8 mm",3),label(14,46,"Top filler location provisional",3));
 const rotorDetail=[...rect(-bc,0,bc,157.6,"POLE")];
 for(let s of [-1,1]){
  let x1=s*(bc+ins),x2=s*(bc+ins+coilw);rotorDetail.push(...rect(s*bc,9.5,x1,139.5,"INSULATION"));
  for(let i=0;i<104;i++){let y=9.5+i*1.25;rotorDetail.push(...rect(x1,y,x2,y+1,i===103?"DEAD_TURN":"COPPER"))}
  rotorDetail.push(...rect(x1,0,x2,9.5,"SUPPORT"),...rect(x1,139.5,x2,149,"SUPPORT"));
 }
 rotorDetail.push(label(-120,-15,"103 active + 1 dead turn, 34 x 1 mm",5),label(-120,-25,"130 mm winding, 149 mm with support",5));
 const axial=[],Ltotal=g.stator_length_mm,pk=(Ltotal-g.channels*g.channel_width_mm)/(g.channels+1);
 for(let i=0;i<=g.channels;i++){let x=-Ltotal/2+i*(pk+g.channel_width_mm);for(let s of [-1,1])axial.push(...rect(x,s*R,x+pk,s*Ro,"STATOR"))}
 for(let s of [-1,1]){axial.push(...rect(-190,s*ry,190,s*rt,"POLE"),...rect(-190,s*ri,190,s*ry,"YOKE"));axial.push(...rect(-190-ins-coilw,s*(ry+9.5),-190-ins,s*(ry+139.5),"ROTOR_COIL"),...rect(190+ins,s*(ry+9.5),190+ins+coilw,s*(ry+139.5),"ROTOR_COIL"))}
 axial.push(label(-195,Ro+35,"390 mm stator / 7 x 47.143 mm / 6 x 10 mm ducts",10),label(-195,-Ro-35,"380 mm pole; rotor coil ends; stator end overhang open",10));
 const colors={STATOR:7,POLE:4,POLE_ROOT:4,YOKE:8,ROTOR_COIL:30,STATOR_COIL:30,COPPER:30,INSULATION:2,WEDGE:3,SUPPORT:8,DEAD_TURN:1,TEXT:7,BOUNDARY:9};
 function dxf(ents){
  let a=["0","SECTION","2","HEADER","9","$ACADVER","1","AC1009","9","$LUNITS","70","2","9","$LUPREC","70","3","0","ENDSEC","0","SECTION","2","TABLES","0","TABLE","2","LAYER","70",String(Object.keys(colors).length+1),"0","LAYER","2","0","70","0","62","7","6","CONTINUOUS"];
  for(const [n,c] of Object.entries(colors))a.push("0","LAYER","2",n,"70","0","62",String(c),"6","CONTINUOUS");
  a.push("0","ENDTAB","0","ENDSEC","0","SECTION","2","ENTITIES");
  const add=(...v)=>a.push(...v.map(String));for(let e of ents){
   if(e.t==="line")add(0,"LINE",8,e.layer,10,e.a[0],20,e.a[1],30,0,11,e.b[0],21,e.b[1],31,0);
   if(e.t==="arc")add(0,"ARC",8,e.layer,10,0,20,0,30,0,40,e.radius,50,f(norm(deg(e.a))),51,f(norm(deg(e.b))));
   if(e.t==="text")add(0,"TEXT",8,e.layer,10,e.a[0],20,e.a[1],30,0,40,e.h,1,e.s);
  }a.push("0","ENDSEC","0","EOF");return a.join("\n")+"\n";
 }
 // SVG preview uses the exact same entity coordinates.
 function svg(ents,extent,title){
  let out=`<svg xmlns="http://www.w3.org/2000/svg" width="800" height="820" viewBox="0 0 800 820"><rect width="800" height="820" fill="white"/><text x="400" y="26" text-anchor="middle" font-family="Arial" font-size="17" fill="#263849">${title}</text><g transform="translate(400 410) scale(${370/extent} ${-370/extent})" fill="none" stroke-width="${extent/430}">`;
  const col={STATOR:"#435c72",POLE:"#397ca9",POLE_ROOT:"#397ca9",YOKE:"#657587",ROTOR_COIL:"#b97638",STATOR_COIL:"#b97638"};
  for(let e of ents){let c=col[e.layer]||"#667788";if(e.t==="line")out+=`<path d="M${e.a.join(" ")} L${e.b.join(" ")}" stroke="${c}"/>`;else if(e.t==="arc"){let a=rad(e.radius,e.a),b=rad(e.radius,e.b);out+=`<path d="M${a.join(" ")} A${e.radius} ${e.radius} 0 ${e.b-e.a>Math.PI?1:0} 1 ${b.join(" ")}" stroke="${c}"/>`}}
  return out+`</g><text x="400" y="810" text-anchor="middle" font-family="Arial" font-size="13" fill="#263849">mm | 180 slots / 24 poles | analytical geometry, not a production drawing</text></svg>`;
 }
 // Full model, no periodic winding assumption. Each disconnected iron/copper region labelled.
 // No stator current in first no-load solution. Slots are air, connected to gap.
 const fem=[...stat,...rotor,...outside];
 let lua=`-- ELK516 full cross section, no-load magnetostatic model. FEMM 4.2+\n-- Generated geometry. Approximate B-H, no validated damper or shaft.\nnewdocument(0)\nmi_probdef(0,"millimeters","planar",1e-8,372.857142857,30,0)\nmi_addmaterial("Air",1,1,0,0,0,0,0,1,0,0,0,0,0)\nmi_addmaterial("FieldCopper",1,1,0,0,58,0,0,1,0,0,0,0,0)\nmi_addmaterial("StatorSteel",1000,1000,0,0,0,0.5,0,0.91,0,0,0,0,0)\nmi_addmaterial("PoleSteel",1000,1000,0,0,0,1,0,0.96,0,0,0,0,0)\nmi_addmaterial("RotorSteel",1000,1000,0,0,0,0,0,1,0,0,0,0,0)\nmi_addcircprop("Field",56.78146,1)\nmi_addboundprop("OuterA0",0,0,0,0,0,0,0,0,0,0,0)\n`;
 for(let [m,curve] of [["StatorSteel",bh.lamination],["PoleSteel",bh.lamination],["RotorSteel",bh.cast_steel]])for(let [b,h] of curve)lua+=`mi_addbhpoint("${m}",${b},${h*100})\n`;
 lua+=`function seg(x,y,xx,yy)\n mi_addnode(x,y)\n mi_addnode(xx,yy)\n mi_addsegment(x,y,xx,yy)\nend\nfunction arc(x,y,xx,yy,angle,maxdeg,mx,my,outer)\n mi_addnode(x,y)\n mi_addnode(xx,yy)\n mi_addarc(x,y,xx,yy,angle,maxdeg)\n if outer==1 then\n  mi_selectarcsegment(mx,my)\n  mi_setarcsegmentprop(maxdeg,"OuterA0",0,0)\n  mi_clearselected()\n end\nend\nfunction blk(x,y,mat,mesh,turns)\n mi_addblocklabel(x,y)\n mi_selectlabel(x,y)\n if turns==0 then mi_setblockprop(mat,0,mesh,"<None>",0,0,0) else mi_setblockprop(mat,0,mesh,"Field",0,0,turns) end\n mi_clearselected()\nend\n`;
 for(let e of fem){if(e.t==="line")lua+=`seg(${e.a.join(",")},${e.b.join(",")})\n`;else {let a=rad(e.radius,e.a),b=rad(e.radius,e.b),m=rad(e.radius,(e.a+e.b)/2);lua+=`arc(${a.join(",")},${b.join(",")},${f(deg(e.b-e.a))},${e.radius===R?.35:1},${m.join(",")},${e.layer==="BOUNDARY"?1:0})\n`}}
 for(let b of blocks)lua+=`blk(${b.p.join(",")},"${b.m}",${b.mesh},${b.turns||0})\n`;
 lua+=`mi_zoomnatural()\nout=prompt("Existing output folder (use forward slashes, e.g. C:/ELK516/FEMM)")\nmi_saveas(out.."/No_Load.fem")\nmi_analyze(0)\nmi_loadsolution()\nmo_showdensityplot(1,0,2,0,"bmag")\nmo_showcontourplot(20,-0.05,0.05,"real")\nmo_zoomnatural()\n-- Mid-gap radial B samples over one electrical period, 30 mechanical degrees.\nfile=openfile(out.."/airgap_B.csv","w")\nwrite(file,"angle_mech_deg,Br_T,Bt_T\\n")\nfunction sample(a,x,y,ux,uy)\n local A,Bx,By=mo_getpointvalues(x,y)\n write(file,a,",",Bx*ux+By*uy,",",-Bx*uy+By*ux,"\\n")\nend\n`;
 for(let i=0;i<361;i++){let a=i*step/180,xy=rad(R-g.air_gap_mm/2,a);lua+=`sample(${f(deg(a))},${xy.join(",")},${f(Math.cos(a))},${f(Math.sin(a))})\n`}
 lua+=`closefile(file)\nmo_savebitmap(out.."/No_Load_B.bmp")\nprint("Finished: No_Load.fem, No_Load.ans, airgap_B.csv, No_Load_B.bmp")\n`;
 // Numerical geometry checks on input and generated profiles.
 const check={slots:N,poles:P,stator_OD_mm:2*Ro,stator_ID_mm:2*R,rotor_tip_OD_mm:2*rt,yoke_OD_mm:2*ry,yoke_ID_mm:2*ri,center_gap_mm:g.air_gap_mm,edge_gap_mm:g.air_gap_mm/Math.cos(Math.PI*u/pitch),slot_width_mm:2*w,slot_depth_mm:g.slot_depth_mm,packets:g.channels+1,packet_mm:pk,channels:g.channels,coil_clearance_to_shoe_mm:ys-y1,coil_clearance_to_yoke_mm:y0-ry,stator_coil_layers:stCu.length/4,rotor_coil_regions:coil.length/4,field_turn_balance:blocks.reduce((a,b)=>a+(b.turns||0),0),fem_blocks:blocks.length,profile_points_per_pole:poleProfile.length};
 if(N!==180||P!==24||check.coil_clearance_to_shoe_mm<=0||check.field_turn_balance!==0||check.stator_coil_layers!==360||check.rotor_coil_regions!==48)throw Error("geometry invariant");
 return {"AutoCAD/Stator_Section.dxf":dxf(stat),"AutoCAD/Rotor_Section.dxf":dxf(rotor),"AutoCAD/Generator_Assembly.dxf":dxf(assembly),"AutoCAD/Stator_Slot_Detail.dxf":dxf(slotDetail),"AutoCAD/Rotor_Coil_Detail.dxf":dxf(rotorDetail),"AutoCAD/Axial_Section.dxf":dxf(axial),"FEMM/No_Load.lua":lua,"Documentation/Figures/cad-generatör-kesiti.svg":svg(assembly,Ro+20,"ELK516 | Generatör enine kesiti"),"Validation/cad_geometry_checks.json":JSON.stringify(check,null,2)+"\n"};
}
for(const [name,data] of Object.entries(generate(cfg,bh))) fs.writeFileSync(path.join(root,name),data,"utf8");
