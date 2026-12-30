// CAD-001 presentation drawing. Source DXF remains unchanged.
const fs=require("fs"),path=require("path");const root=path.resolve(__dirname,"../..");fs.mkdirSync(path.join(root,"AutoCAD/Generated_Previews"),{recursive:true});
function build(raw){
 const split=raw.trimEnd().split("\n"),idx=split.findIndex((s,i)=>s==="ENTITIES"&&split[i-1]==="2")+1,stop=split.findIndex((s,i)=>i>idx&&s==="ENDSEC")-1;
 const geo=split.slice(idx,stop),es=[];let e;for(let i=0;i<geo.length;i+=2){if(geo[i]==="0"){if(e)es.push(e);e={type:geo[i+1]}}else e[geo[i]]=geo[i+1]}if(e)es.push(e);
 if(es.length!==724)throw Error("unexpected stator source");
 const R=1260.5,O=1475.5,B=1365.5,half=9,scale=6,dx=2480,dy=-480;
 const entities=[],line=(x,y,X,Y,layer="DIM")=>entities.push({type:"LINE",layer,x,y,X,Y}),txt=(x,y,s,h=40,layer="ANNOTATION")=>entities.push({type:"TEXT",layer,x,y,s,h}),box=(x,y,X,Y,l="FRAME")=>{line(x,y,X,y,l);line(X,y,X,Y,l);line(X,Y,x,Y,l);line(x,Y,x,y,l)};
 const circle=(x,y,rad,layer)=>entities.push({type:"CIRCLE",layer,x,y,rad});
 const arrow=(x,y,ux,uy,l=23)=>{line(x,y,x+ux*l-uy*l*.27,y+uy*l+ux*l*.27);line(x,y,x+ux*l+uy*l*.27,y+uy*l-ux*l*.27)};
 const horizontal=(x,X,y,ref1,ref2,s,h=38)=>{line(x,ref1,x,y+22);line(X,ref2,X,y+22);line(x,y,X,y);arrow(x,y,1,0,Math.min(24,(X-x)/5));arrow(X,y,-1,0,Math.min(24,(X-x)/5));txt((x+X)/2-s.length*h*.25,y+20,s,h)};
 const vertical=(x,y,Y,ref,s,h=36)=>{line(ref,y,x+18,y);line(ref,Y,x+18,Y);line(x,y,x,Y);arrow(x,y,0,1);arrow(x,Y,0,-1);txt(x+24,(y+Y)/2-h/2,s,h)};
 // Border in model-space millimetres; plotting via fit-to-paper, not fixed print scale.
 box(-1770,-1940,3510,1820);line(-1770,-1580,3510,-1580,"FRAME");
 txt(-1660,1700,"ELK 516 | STATOR TRANSVERSE SECTION",67);txt(-1660,1605,"2.65 MVA / 6.3 kV / 50 Hz / 250 rpm",43);
 // Main view: outside diameter below top title, inside diameter along tooth-centre line.
 horizontal(-O,O,1510,0,0,"%%c2951",46);
 let ang=Math.PI/4,u=Math.cos(ang),v=Math.sin(ang);line(-R*u,-R*v,R*u,R*v);arrow(-R*u,-R*v,u,v,36);arrow(R*u,R*v,-u,-v,36);txt(-430,110,"%%c2521",50);
 // Centreline drawn dashed explicitly for R12 portability.
 for(let k=-1500;k<1500;k+=130){line(k,0,Math.min(k+82,1500),0,"CENTER");line(0,k,0,Math.min(k+82,1500),"CENTER")}
 txt(-1420,-1535,"MAIN VIEW | 180 SLOTS / 2 DEG PITCH",42);
 // Circle/leader locates detail on rightmost slot.
 circle(R+70,0,145,"DETAIL_REF");line(R+215,0,1710,0,"DETAIL_REF");line(1710,0,1840,125,"DETAIL_REF");txt(1730,155,"A",48,"DETAIL_REF");
 // Detail A, single slot, physical dimensions converted to display 6:1 relative to main geometry.
 const loc=(t,z)=>[dx+scale*t,dy+scale*(z-R)],dl=(t,z,T,Z,l="DETAIL")=>line(...loc(t,z),...loc(T,Z),l);
 const theta=Math.PI/180,ma=Math.asin(half/R);
 const arc=(rad,from,to)=>{for(let i=0;i<20;i++){let a=from+(to-from)*i/20,b=from+(to-from)*(i+1)/20;dl(rad*Math.sin(a),rad*Math.cos(a),rad*Math.sin(b),rad*Math.cos(b))}};
 arc(R,-theta,-ma);arc(R,ma,theta);arc(O,-theta,theta);
 dl(-half,Math.sqrt(R*R-half*half),-half,B);dl(-half,B,half,B);dl(half,B,half,Math.sqrt(R*R-half*half));
 for(let s of [-1,1])dl(s*R*Math.sin(theta),R*Math.cos(theta),s*O*Math.sin(theta),O*Math.cos(theta),"CUT_EDGE");
 let [xl,yb]=loc(-half,B),[xr]=loc(half,B),ym=dy,yt=dy+215*scale;
 horizontal(xl,xr,yb+115,yb,yb,"18",32);
 vertical(2810,ym,yb,dx+half*scale,"105",38);
 vertical(2810,yb,yt,dx+O*Math.sin(theta)*scale,"110",38);
 txt(2020,1390,"DETAIL A | SLOT AND YOKE",52);txt(2020,1300,"6x enlarged from main view",34);
 txt(2020,-665,"Slot width: 18 mm",40);txt(2020,-735,"Slot depth: 105 mm (centreline)",36);txt(2020,-805,"Yoke: 110 mm (centreline)",36);
 txt(2020,-905,"Slot bottom: flat approximation",35);txt(2020,-975,"Wedge and filler: CAD-003",35);
 txt(-1660,-1680,"CAD-001 | STATOR LAMINATION | PRELIMINARY DESIGN",53);
 txt(-1660,-1770,"UNITS: mm   MAIN: 1:1 MODEL GEOMETRY   DETAIL: 6x   PLOT: FIT",40);
 txt(-1660,-1850,"Geometry: A-D / HESAP-038, 039 | No manufacturing tolerances assigned.",36);
 line(1830,-1940,1830,-1580,"FRAME");txt(1900,-1680,"DRAWING: SG-CAD-001",44);txt(1900,-1770,"REV A | 2026-12-02",38);txt(1900,-1850,"SHEET 1 / 1 | NOT FOR PRODUCTION",36);
 const extraLayers={DIM:7,CENTER:8,ANNOTATION:7,FRAME:7,DETAIL:7,CUT_EDGE:8,DETAIL_REF:4};
 let head=split.slice(0,idx);let endtab=head.lastIndexOf("ENDTAB")-1;const count=head.findIndex((v,i)=>v==="LAYER"&&head[i-1]==="2"&&head[i-2]==="TABLE"); // table count directly after first TABLE name
 const layerTable=head.findIndex((v,i)=>v==="LAYER"&&head[i-1]==="2"&&head[i+1]==="70");head[layerTable+2]=String(+head[layerTable+2]+Object.keys(extraLayers).length);
 const layerRows=[];for(let [l,c] of Object.entries(extraLayers))layerRows.push("0","LAYER","2",l,"70","0","62",String(c),"6","CONTINUOUS");head.splice(endtab,0,...layerRows);
 let add=[];for(let e of entities){if(e.type==="LINE")add.push(0,"LINE",8,e.layer,10,e.x,20,e.y,30,0,11,e.X,21,e.Y,31,0);else if(e.type==="TEXT")add.push(0,"TEXT",8,e.layer,10,e.x,20,e.y,30,0,40,e.h,1,e.s);else add.push(0,"CIRCLE",8,e.layer,10,e.x,20,e.y,30,0,40,e.rad)}
 const dxf=[...head,...geo,...add,...split.slice(stop)].join("\n")+"\n";
 const X=x=>(x+1770)/5280*1200,Y=y=>(1820-y)/5280*1200,esc=s=>s.replace(/%%c/g,"Ø").replace(/&/g,"&amp;").replace(/</g,"&lt;");
 let svg=`<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="855" viewBox="0 0 1200 855"><rect width="1200" height="855" fill="white"/><g fill="none" stroke="#253847" stroke-width="0.85">`;
 for(let e of es){if(e.type==="LINE")svg+=`<path d="M${X(+e[10])} ${Y(+e[20])} L${X(+e[11])} ${Y(+e[21])}"/>`;else{let a=+e[50]*Math.PI/180,b=+e[51]*Math.PI/180,r=+e[40];svg+=`<path d="M${X(r*Math.cos(a))} ${Y(r*Math.sin(a))} A${r/5280*1200} ${r/5280*1200} 0 0 0 ${X(r*Math.cos(b))} ${Y(r*Math.sin(b))}"/>`}}
 for(let e of entities){let c=e.layer==="DETAIL_REF"?"#397ca9":e.layer==="CENTER"||e.layer==="CUT_EDGE"?"#8295a5":"#253847";if(e.type==="LINE")svg+=`<path d="M${X(e.x)} ${Y(e.y)} L${X(e.X)} ${Y(e.Y)}" stroke="${c}"/>`;else if(e.type==="CIRCLE")svg+=`<circle cx="${X(e.x)}" cy="${Y(e.y)}" r="${e.rad/5280*1200}" stroke="${c}"/>`;else svg+=`<text x="${X(e.x)}" y="${Y(e.y)}" font-family="Arial,sans-serif" font-size="${e.h/5280*1200}" fill="${c}" stroke="none">${esc(e.s)}</text>`}
 return {dxf,svg:svg+"</g></svg>\n",annotations:entities.length};
}
const result=build(fs.readFileSync(path.join(root,"AutoCAD/Geometry/Stator_Section.dxf"),"utf8"));fs.writeFileSync(path.join(root,"AutoCAD/Technical_Drawings/Stator_Technical_Drawing.dxf"),result.dxf);fs.writeFileSync(path.join(root,"AutoCAD/Generated_Previews/cad001-stator.svg"),result.svg);
