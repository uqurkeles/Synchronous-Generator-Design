const fs=require("fs"),path=require("path");const root=path.resolve(__dirname,"../..");fs.mkdirSync(path.join(root,"AutoCAD/Generated_Previews"),{recursive:true});
function build(raw){
 const s=raw.trimEnd().split("\n"),i=s.indexOf("ENTITIES")+1,j=s.indexOf("ENDSEC",i)-1,es=[];let e;
 for(let k=i;k<j;k+=2){if(s[k]==="0"){if(e)es.push(e);e={type:s[k+1]}}else e[s[k]]=s[k+1]}if(e)es.push(e);
 const orig=es.filter(e=>e.type==="LINE");if(orig.length!==144)throw Error("source lines "+orig.length);
 const out=[],f=x=>+x.toFixed(7),L=(x,y,X,Y,layer="DIM")=>out.push({type:"LINE",layer,x:f(x),y:f(y),X:f(X),Y:f(Y)}),T=(x,y,s,h=2.4,layer="ANNOTATION")=>out.push({type:"TEXT",layer,x,y,s,h}),B=(x,y,X,Y,l="FRAME")=>{L(x,y,X,y,l);L(X,y,X,Y,l);L(X,Y,x,Y,l);L(x,Y,x,y,l)};
 const ar=(x,y,u,v,n=1.7)=>{L(x,y,x+u*n-v*n*.3,y+v*n+u*n*.3);L(x,y,x+u*n+v*n*.3,y+v*n-u*n*.3)};
 const hd=(x,X,y,y1,y2,t)=>{L(x,y1,x,y+1);L(X,y2,X,y+1);L(x,y,X,y);ar(x,y,1,0,Math.min(1.7,(X-x)/3));ar(X,y,-1,0,Math.min(1.7,(X-x)/3));T((x+X)/2-t.length*.64,y+1.3,t,2.4)};
 const vd=(x,y,Y,x1,x2,t)=>{L(x1,y,x+1,y);L(x2,Y,x+1,Y);L(x,y,x,Y);ar(x,y,0,1,Math.min(1.7,(Y-y)/3));ar(x,Y,0,-1,Math.min(1.7,(Y-y)/3));T(x+1.8,(y+Y)/2-1,t,2.4)};
 const leader=(x,y,X,Y,tx,ty,t)=>{L(x,y,X,Y,"LEADER");L(X,Y,tx-1,Y,"LEADER");T(tx,ty,t,2.4)};
 for(const e of orig)L(+e[10],+e[20],+e[11],+e[21],e[8]);
 B(-45,-29,224,151);L(-45,-9,224,-9,"FRAME");L(123,-29,123,-9,"FRAME");
 T(-39,142,"ELK 516 | STATOR SLOT AND WINDING",4.4);T(-39,135,"2.65 MVA / 6.3 kV / 50 Hz / 250 rpm",2.9);
 T(-37,122,"DETAIL C | ONE SLOT",3.4);T(-37,116,"1:1 source geometry (mm)",2.5);
 hd(-9,9,109,105,105,"18");
 vd(-23,0,105,-9,-9,"105");
 vd(15,71.86,102.10,5.88,5.88,"30.24");
 vd(15,32.82,63.06,5.88,5.88,"30.24");
 leader(8.28,88,31,94,35,95,"Lower coil side (deep)");
 leader(5.44,83,31,83,35,84,"16 copper strands");
 leader(8.28,50,31,58,35,59,"Upper coil side (bore)");
 leader(5.44,45,31,45,35,46,"16 copper strands");
 leader(8.28,67.46,31,70,35,71,"Interlayer strip 4 mm");
 leader(9,3,31,8,35,9,"Wedge 5 mm (assumed)");
 leader(0,18,31,22,35,23,"Provisional support / filler");
 T(35,17,"Material and location open",2.2);
 T(-8,-5,"AIR GAP SIDE",2.4);
 // Physical conductor + insulation and sizing allowance. Scale 8x compared with main.
 T(107,122,"DETAIL D | ONE STRAND",3.4);T(107,116,"8x from main view",2.5);
 const k=8,cx=151,cy=88;
 B(cx-5*k/2,cy-3*k/2,cx+5*k/2,cy+3*k/2,"DETAIL_COPPER");
 B(cx-5.6*k/2,cy-3.6*k/2,cx+5.6*k/2,cy+3.6*k/2,"DETAIL_INS");
 B(cx-5.88*k/2,cy-3.78*k/2,cx+5.88*k/2,cy+3.78*k/2,"ALLOWANCE");
 hd(cx-20,cx+20,cy-23,cy-12,cy-12,"5");
 vd(cx+32,cy-12,cy+12,cx+20,cx+20,"3");
 T(108,55,"Bare copper: 5 x 3 mm",2.5);T(108,49,"Insulated: 5.6 x 3.6 mm",2.5);T(108,43,"Design envelope: 5.88 x 3.78 mm",2.5);
 T(108,37,"2 columns x 8 rows per coil side",2.5);
 T(108,28,"MAIN INSULATION AND SLOT BUDGET",3.0);
 T(108,21,"Main jacket: 2.4 mm each face",2.5);T(108,15,"Width: 17.76 required / 18 selected",2.5);T(108,9,"Depth: 80.58 required / 105 selected",2.5);T(108,3,"Extra depth: 24.42 mm (not insulation)",2.5);
 T(-39,-15,"CAD-003 | DOUBLE-LAYER STATOR WINDING | PRELIMINARY",3.1);T(-39,-21,"UNITS: mm | MAIN: 1:1 | DETAIL D: 8x | PLOT: FIT",2.5);T(-39,-26,"HESAP-035 to 040 / Eq. (65), (66) | NOT FOR PRODUCTION",2.2);
 T(128,-15,"DRAWING: SG-CAD-003",3);T(128,-21,"REV A | 2026-12-02",2.5);T(128,-26,"SHEET 1 / 1",2.2);
 const layers={DIM:7,ANNOTATION:7,FRAME:7,LEADER:7,DETAIL_COPPER:30,DETAIL_INS:2,ALLOWANCE:8};let head=s.slice(0,i),end=head.lastIndexOf("ENDTAB")-1,tab=head.findIndex((v,i)=>v==="LAYER"&&head[i-1]==="2"&&head[i+1]==="70");head[tab+2]=String(+head[tab+2]+Object.keys(layers).length);let rows=[];for(let [l,c] of Object.entries(layers))rows.push("0","LAYER","2",l,"70","0","62",String(c),"6","CONTINUOUS");head.splice(end,0,...rows);
 let add=[];for(let e of out){if(e.type==="LINE")add.push(0,"LINE",8,e.layer,10,e.x,20,e.y,30,0,11,e.X,21,e.Y,31,0);else add.push(0,"TEXT",8,e.layer,10,e.x,20,e.y,30,0,40,e.h,1,e.s)}
 const dxf=[...head,...add,...s.slice(j)].join("\n")+"\n";
 const X=x=>(x+45)/269*1200,Y=y=>(151-y)/269*1200,esc=s=>s.replace(/&/g,"&amp;").replace(/</g,"&lt;");
 const col={COPPER:"#a96836",DETAIL_COPPER:"#a96836",INSULATION:"#a58a38",DETAIL_INS:"#a58a38",WEDGE:"#627b64",ALLOWANCE:"#8695a0"};
 let svg=`<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="804" viewBox="0 0 1200 804"><rect width="1200" height="804" fill="white"/><g fill="none" stroke="#253847" stroke-width="1.1">`;
 for(let e of out){let c=col[e.layer]||"#253847";if(e.type==="LINE")svg+=`<path d="M${X(e.x)} ${Y(e.y)} L${X(e.X)} ${Y(e.Y)}" stroke="${c}"/>`;else svg+=`<text x="${X(e.x)}" y="${Y(e.y)}" font-family="Arial,sans-serif" font-size="${e.h/269*1200}" fill="${c}" stroke="none">${esc(e.s)}</text>`}
 return {dxf,svg:svg+"</g></svg>\n",n:out.length}
}
const b=build(fs.readFileSync(path.join(root,"AutoCAD/Geometry/Stator_Slot_Detail.dxf"),"utf8"));fs.writeFileSync(path.join(root,"AutoCAD/Technical_Drawings/Stator_Slot_Technical_Drawing.dxf"),b.dxf);fs.writeFileSync(path.join(root,"AutoCAD/Generated_Previews/cad003-slot.svg"),b.svg);
