const fs=require("fs"),path=require("path");const root=path.resolve(__dirname,"../..");fs.mkdirSync(path.join(root,"AutoCAD/Generated_Previews"),{recursive:true});
function build(raw){
 const s=raw.trimEnd().split("\n"),i=s.indexOf("ENTITIES")+1,j=s.indexOf("ENDSEC",i)-1,geo=s.slice(i,j),es=[];let e;
 for(let k=0;k<geo.length;k+=2){if(geo[k]==="0"){if(e)es.push(e);e={type:geo[k+1]}}else e[geo[k]]=geo[k+1]}if(e)es.push(e);
 if(es.length!==3320)throw Error("unexpected assembly entities: "+es.length);
 const out=[],f=x=>+x.toFixed(8),L=(x,y,X,Y,layer="DIM")=>out.push({type:"LINE",layer,x:f(x),y:f(y),X:f(X),Y:f(Y)}),T=(x,y,s,h=40,layer="ANNOTATION")=>out.push({type:"TEXT",layer,x,y,s,h}),C=(x,y,rad,layer="CALLOUT")=>out.push({type:"CIRCLE",layer,x:f(x),y:f(y),rad}),B=(x,y,X,Y,l="FRAME")=>{L(x,y,X,y,l);L(X,y,X,Y,l);L(X,Y,x,Y,l);L(x,Y,x,y,l)};
 const ar=(x,y,u,v,n=26)=>{L(x,y,x+u*n-v*n*.28,y+v*n+u*n*.28);L(x,y,x+u*n+v*n*.28,y+v*n-u*n*.28)};
 const hd=(x,X,y,y1,y2,t,ht=42)=>{L(x,y1,x,y+20);L(X,y2,X,y+20);L(x,y,X,y);ar(x,y,1,0);ar(X,y,-1,0);T((x+X)/2-t.length*ht*.22,y+24,t,ht)};
 B(-1760,-1940,3690,1850);L(-1760,-1580,3690,-1580,"FRAME");L(1850,-1940,1850,-1580,"FRAME");
 T(-1660,1740,"ELK 516 | SYNCHRONOUS GENERATOR ASSEMBLY",65);T(-1660,1650,"2.65 MVA / 6.3 kV / 50 Hz / 250 rpm / 0.8 PF lagging",43);
 hd(-1475.5,1475.5,1535,0,0,"%%c2951",46);
 for(let k=-1500;k<1500;k+=145){L(k,0,Math.min(k+85,1500),0,"CENTER");L(0,k,0,Math.min(k+85,1500),"CENTER")}
 // Target actual component points: stator yoke, upper stator coil,
 // pole core, rotor coil, rotor yoke. Radial leaders terminate inside each region.
 const polar=(r,deg)=>[r*Math.cos(deg*Math.PI/180),r*Math.sin(deg*Math.PI/180)];
 function call(n,x,y,X,Y){let d=Math.hypot(X-x,Y-y),u=(X-x)/d,v=(Y-y)/d;C(x,y,51);T(x-15,y-20,String(n),49,"CALLOUT");L(x+51*u,y+51*v,X,Y,"CALLOUT");L(X,Y,X-u*29-v*9,Y-v*29+u*9,"CALLOUT");L(X,Y,X-u*29+v*9,Y-v*29-u*9,"CALLOUT")}
 call(1,...polar(790,140),...polar(1425,140));
 call(2,...polar(790,70),...polar(1345,70));
 call(3,...polar(790,30),...polar(1130,30));
 // First pole positive tangential coil side, rotated by -45 degrees.
 const a=-Math.PI/4,rr=1130,tt=105.25;call(4,...polar(790,-39),rr*Math.cos(a)-tt*Math.sin(a),rr*Math.sin(a)+tt*Math.cos(a));
 call(5,...polar(790,-110),...polar(1006,-110));
 T(-480,100,"24 POLES",61);T(-480,0,"180 SLOTS",61);T(-480,-100,"Shaft not defined",42);
 T(-1420,-1530,"MAIN VIEW | TRANSVERSE SECTION | 1:1 GEOMETRY",39);
 // Right-hand schedule: separate component list, dimensions and drawing references.
 T(1730,1455,"COMPONENT REFERENCES",54);
 const refs=[["1","Stator iron / yoke","CAD-001 | OD 2951 / ID 2521"],["2","Stator coil sides","CAD-003 | slot 18 x 105"],["3","Rotor pole and shoe","CAD-002 | tip OD 2511"],["4","Field winding","CAD-004 | 103 active turns / pole"],["5","Rotor yoke","CAD-002 | OD 2117 / ID 1907"]];
 for(let q=0;q<refs.length;q++){let [n,name,ref]=refs[q],y=1320-q*170;C(1790,y+15,43,"CALLOUT");T(1777,y-2,n,38,"CALLOUT");T(1860,y+12,name,44);T(1860,y-58,ref,34)}
 L(1710,400,3560,400,"FRAME");
 T(1730,320,"PRINCIPAL DESIGN DIMENSIONS",48);
 const rows=[["Stator bore / rotor tip","2521 / 2511"],["Pole centre / nominal tip gap","5 / 13.066"],["Slot / pole angular pitch","2 / 15 deg"],["Stator gross / net stack","390 / 330"],["Rotor pole axial length","380"],["Ventilation ducts","6 x 10"]];
 for(let q=0;q<rows.length;q++){let y=205-q*115;T(1730,y,rows[q][0],35);T(3040,y,rows[q][1],35);L(1730,y-38,3560,y-38,"TABLE")}
 T(1730,-580,"Axial arrangement: CAD-005",40);
 T(1730,-700,"Nominal bore gap, not slot-bottom gap.",35);
 T(1730,-795,"Coil regions show winding envelopes.",35);
 T(1730,-890,"No shaft, bearings or damper geometry.",35);
 T(1730,-985,"Supports / end winding details remain open.",35);
 T(1730,-1110,"Refer to CAD-001 through CAD-005",40);
 T(1730,-1180,"for individual dimensions and assumptions.",35);
 T(1730,-1380,"PRELIMINARY | NOT FOR PRODUCTION",40);
 T(-1660,-1680,"CAD-006 | GENERATOR ASSEMBLY | PRELIMINARY DESIGN",53);
 T(-1660,-1770,"UNITS: mm | MAIN: 1:1 MODEL GEOMETRY | PLOT: FIT",38);
 T(-1660,-1850,"A-J analytical baseline | See CAD-001 to CAD-005 for details.",35);
 T(1930,-1680,"DRAWING: SG-CAD-006",44);T(1930,-1770,"REV A | 2026-12-02",38);T(1930,-1850,"SHEET 1 / 1 | NOT FOR PRODUCTION",36);
 const layers={DIM:7,CENTER:8,ANNOTATION:7,FRAME:7,CALLOUT:4,TABLE:8};
 let head=s.slice(0,i),end=head.lastIndexOf("ENDTAB")-1,tab=head.findIndex((v,i)=>v==="LAYER"&&head[i-1]==="2"&&head[i+1]==="70");head[tab+2]=String(+head[tab+2]+Object.keys(layers).length);let rowsLayer=[];for(let [l,c] of Object.entries(layers))rowsLayer.push("0","LAYER","2",l,"70","0","62",String(c),"6","CONTINUOUS");head.splice(end,0,...rowsLayer);
 let add=[];for(let e of out){if(e.type==="LINE")add.push(0,"LINE",8,e.layer,10,e.x,20,e.y,30,0,11,e.X,21,e.Y,31,0);else if(e.type==="TEXT")add.push(0,"TEXT",8,e.layer,10,e.x,20,e.y,30,0,40,e.h,1,e.s);else add.push(0,"CIRCLE",8,e.layer,10,e.x,20,e.y,30,0,40,e.rad)}
 const dxf=[...head,...geo,...add,...s.slice(j)].join("\n")+"\n";
 const X=x=>(x+1760)/5450*1200,Y=y=>(1850-y)/5450*1200,esc=s=>s.replace(/%%c/g,"Ø").replace(/&/g,"&amp;").replace(/</g,"&lt;");
 const col={STATOR:"#253847",POLE:"#397ca9",POLE_ROOT:"#397ca9",YOKE:"#657587",ROTOR_COIL:"#a96836",STATOR_COIL:"#a96836",CENTER:"#8295a5",CALLOUT:"#397ca9",TABLE:"#a5afb8"};
 let svg=`<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="835" viewBox="0 0 1200 835"><rect width="1200" height="835" fill="white"/><g fill="none" stroke="#253847" stroke-width=".75">`;
 const path=(x,y,xx,yy,c)=>`<path d="M${X(x)} ${Y(y)} L${X(xx)} ${Y(yy)}" stroke="${c}"/>`;
 for(let e of es){let c=col[e[8]]||"#253847";if(e.type==="LINE")svg+=path(+e[10],+e[20],+e[11],+e[21],c);else{let a=+e[50]*Math.PI/180,b=+e[51]*Math.PI/180,r=+e[40];svg+=`<path d="M${X(r*Math.cos(a))} ${Y(r*Math.sin(a))} A${r/5450*1200} ${r/5450*1200} 0 0 0 ${X(r*Math.cos(b))} ${Y(r*Math.sin(b))}" stroke="${c}"/>`}}
 for(let e of out){let c=col[e.layer]||"#253847";if(e.type==="LINE")svg+=path(e.x,e.y,e.X,e.Y,c);else if(e.type==="CIRCLE")svg+=`<circle cx="${X(e.x)}" cy="${Y(e.y)}" r="${e.rad/5450*1200}" stroke="${c}"/>`;else svg+=`<text x="${X(e.x)}" y="${Y(e.y)}" font-family="Arial,sans-serif" font-size="${e.h/5450*1200}" fill="${c}" stroke="none">${esc(e.s)}</text>`}
 return {dxf,svg:svg+"</g></svg>\n",n:out.length,source:es.length};
}
const b=build(fs.readFileSync(path.join(root,"AutoCAD/Geometry/Generator_Assembly.dxf"),"utf8"));fs.writeFileSync(path.join(root,"AutoCAD/Technical_Drawings/Generator_Technical_Drawing.dxf"),b.dxf);fs.writeFileSync(path.join(root,"AutoCAD/Generated_Previews/cad006-assembly.svg"),b.svg);
