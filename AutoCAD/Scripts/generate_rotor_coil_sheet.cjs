const fs=require("fs"),path=require("path");const root=path.resolve(__dirname,"../..");fs.mkdirSync(path.join(root,"AutoCAD/Generated_Previews"),{recursive:true});
function build(raw){
 const s=raw.trimEnd().split("\n"),i=s.indexOf("ENTITIES")+1,j=s.indexOf("ENDSEC",i)-1,es=[];let e;
 for(let k=i;k<j;k+=2){if(s[k]==="0"){if(e)es.push(e);e={type:s[k+1]}}else e[s[k]]=s[k+1]}if(e)es.push(e);
 const orig=es.filter(e=>e.type==="LINE");if(orig.length!==860)throw Error("source lines "+orig.length);
 const out=[],f=x=>+x.toFixed(7),L=(x,y,X,Y,layer="DIM")=>out.push({type:"LINE",layer,x:f(x),y:f(y),X:f(X),Y:f(Y)}),T=(x,y,s,h=4,layer="ANNOTATION")=>out.push({type:"TEXT",layer,x,y,s,h}),B=(x,y,X,Y,l="FRAME")=>{L(x,y,X,y,l);L(X,y,X,Y,l);L(X,Y,x,Y,l);L(x,Y,x,y,l)};
 const ar=(x,y,u,v,n=3)=>{L(x,y,x+u*n-v*n*.3,y+v*n+u*n*.3);L(x,y,x+u*n+v*n*.3,y+v*n-u*n*.3)};
 const hd=(x,X,y,y1,y2,t)=>{L(x,y1,x,y+2);L(X,y2,X,y+2);L(x,y,X,y);ar(x,y,1,0,Math.min(3,(X-x)/3));ar(X,y,-1,0,Math.min(3,(X-x)/3));T((x+X)/2-t.length*1.05,y+3,t,4)};
 const vd=(x,y,Y,x1,x2,t)=>{L(x1,y,x+2,y);L(x2,Y,x+2,Y);L(x,y,x,Y);ar(x,y,0,1,Math.min(3,(Y-y)/3));ar(x,Y,0,-1,Math.min(3,(Y-y)/3));T(x+3,(y+Y)/2-2,t,4)};
 for(let e of orig)L(+e[10],+e[20],+e[11],+e[21],e[8]);
 // Presentation-only split of combined end-support region.
 for(let sign of [-1,1])for(let y of [5,144])L(sign*88.25,y,sign*122.25,y,"SUPPORT_SPLIT");
 B(-190,-66,365,314);L(-190,-34,365,-34,"FRAME");L(153,-66,153,-34,"FRAME");
 T(-180,299,"ELK 516 | ROTOR FIELD WINDING",8);T(-180,286,"2.65 MVA / 6.3 kV / 50 Hz / 250 rpm",5);
 T(-180,261,"DETAIL E | ONE POLE COIL",6);T(-180,251,"1:1 source geometry (mm)",4.5);
 hd(-122.25,122.25,202,149,149,"244.5");
 hd(-85.75,85.75,179,157.6,157.6,"171.5");
 hd(88.25,122.25,166,149,149,"34");
 vd(-170,0,157.6,-85.75,-85.75,"157.6");vd(-145,0,149,-122.25,-122.25,"149");
 vd(138,9.5,139.5,122.25,122.25,"130");
 // Short dimension handled with text and leader, avoids unreadable 2.5 mm arrow.
 L(87,75,62,62,"LEADER");L(62,62,20,62,"LEADER");T(-67,64,"Core insulation 2.5",4);
 T(-52,94,"POLE CORE",5);T(-54,82,"171.5 x 380 axial",4);
 L(105,138.75,73,127,"LEADER");T(-67,122,"Dead turn (inactive)",4);
 L(105,144,70,151,"LEADER");T(-67,151,"End support stack",4);
 T(-180,-13,"103 active + 1 dead turn | 104 pitches x 1.25 = 130 mm",4.3);
 T(-180,-24,"End stack each side: 5 steel + 4.5 insulation = 9.5 mm",4.2);
 // Zoomed edge of three turns. The width shown is cropped, not full strip.
 T(177,261,"DETAIL F | TURN PITCH",6);T(177,251,"16x radial detail, cropped strip width",4.2);
 const x=195,y=158,w=80,k=16;
 for(let n=0;n<3;n++){let b=y+n*1.25*k;B(x,b,x+w,b+k,"DETAIL_COPPER");B(x,b+k,x+w,b+1.2*k,"DETAIL_INS");B(x,b+1.2*k,x+w,b+1.25*k,"ALLOWANCE")}
 vd(286,y,y+16,x+w,x+w,"1");
 vd(311,y,y+20,x+w,x+w,"1.25");
 T(177,145,"Copper thickness: 1.00 mm",4.5);
 T(177,135,"Interturn insulation: 0.20 mm",4.5);
 T(177,125,"Assembly allowance: 0.05 mm",4.5);
 T(177,115,"Copper width: 34 mm (not to crop)",4.3);
 T(177,94,"GEOMETRIC AND ELECTRICAL CHECK",5);
 T(177,82,"103 active turns / pole",4.5);T(177,72,"24 coils in series: 2472 active turns",4.3);
 T(177,62,"Copper area: 34 mm2",4.5);T(177,52,"Nominal field current: 127.013 A",4.3);
 T(177,42,"Mean turn length: 1225.522 mm",4.3);T(177,32,"Core radial allowance: 8.6 mm",4.3);
 T(177,17,"Pole shoe / support fit NOT verified.",4.4);
 T(177,7,"Shoe chord vs coil width: 0.041 mm",4.1);
 T(177,-3,"Nominal comparison, not clearance.",4.1);
 T(177,-16,"Material / tolerances / joints: open.",4.2);
 T(-180,-44,"CAD-004 | SINGLE-LAYER FIELD COIL | PRELIMINARY",5.5);T(-180,-54,"UNITS: mm | MAIN: 1:1 | DETAIL F: 16x | PLOT: FIT",4.4);T(-180,-62,"HESAP-116 to 119 / Eq. (219) | NOT FOR PRODUCTION",3.7);
 T(161,-44,"DRAWING: SG-CAD-004",5);T(161,-54,"REV A | 2026-12-02",4.4);T(161,-62,"SHEET 1 / 1",3.8);
 const layers={DIM:7,ANNOTATION:7,FRAME:7,LEADER:7,DETAIL_COPPER:30,DETAIL_INS:2,ALLOWANCE:8,SUPPORT_SPLIT:2};
 let head=s.slice(0,i),end=head.lastIndexOf("ENDTAB")-1,tab=head.findIndex((v,i)=>v==="LAYER"&&head[i-1]==="2"&&head[i+1]==="70");head[tab+2]=String(+head[tab+2]+Object.keys(layers).length);let rows=[];for(let [l,c] of Object.entries(layers))rows.push("0","LAYER","2",l,"70","0","62",String(c),"6","CONTINUOUS");head.splice(end,0,...rows);
 let add=[];for(let e of out){if(e.type==="LINE")add.push(0,"LINE",8,e.layer,10,e.x,20,e.y,30,0,11,e.X,21,e.Y,31,0);else add.push(0,"TEXT",8,e.layer,10,e.x,20,e.y,30,0,40,e.h,1,e.s)}
 const dxf=[...head,...add,...s.slice(j)].join("\n")+"\n";
 const X=x=>(x+190)/555*1200,Y=y=>(314-y)/555*1200,esc=s=>s.replace(/&/g,"&amp;").replace(/</g,"&lt;");
 const col={COPPER:"#a96836",DETAIL_COPPER:"#a96836",INSULATION:"#a58a38",DETAIL_INS:"#a58a38",SUPPORT:"#64788a",SUPPORT_SPLIT:"#a58a38",DEAD_TURN:"#a74438",ALLOWANCE:"#8695a0",POLE:"#397ca9"};
 let svg=`<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="822" viewBox="0 0 1200 822"><rect width="1200" height="822" fill="white"/><g fill="none" stroke="#253847" stroke-width=".75">`;
 for(let e of out){let c=col[e.layer]||"#253847";if(e.type==="LINE")svg+=`<path d="M${X(e.x)} ${Y(e.y)} L${X(e.X)} ${Y(e.Y)}" stroke="${c}"/>`;else svg+=`<text x="${X(e.x)}" y="${Y(e.y)}" font-family="Arial,sans-serif" font-size="${e.h/555*1200}" fill="${c}" stroke="none">${esc(e.s)}</text>`}
 return {dxf,svg:svg+"</g></svg>\n",n:out.length}
}
const b=build(fs.readFileSync(path.join(root,"AutoCAD/Geometry/Rotor_Coil_Detail.dxf"),"utf8"));fs.writeFileSync(path.join(root,"AutoCAD/Technical_Drawings/Rotor_Coil_Technical_Drawing.dxf"),b.dxf);fs.writeFileSync(path.join(root,"AutoCAD/Generated_Previews/cad004-rotor-coil.svg"),b.svg);
