// CAD-002. Presentation-only drawing; original geometry is preserved.
const fs=require("fs"),path=require("path");const root=path.resolve(__dirname,"../..");fs.mkdirSync(path.join(root,"AutoCAD/Generated_Previews"),{recursive:true});
function build(raw){
 const s=raw.trimEnd().split("\n"),i=s.indexOf("ENTITIES")+1,j=s.indexOf("ENDSEC",i)-1,geo=s.slice(i,j),es=[];let e;
 for(let k=0;k<geo.length;k+=2){if(geo[k]==="0"){if(e)es.push(e);e={type:geo[k+1]}}else e[geo[k]]=geo[k+1]}if(e)es.push(e);
 if(es.length!==1156)throw Error("unexpected rotor source");
 const f=x=>+x.toFixed(7),out=[],L=(x,y,X,Y,layer="DIM")=>out.push({type:"LINE",layer,x:f(x),y:f(y),X:f(X),Y:f(Y)}),T=(x,y,s,h=38,layer="ANNOTATION")=>out.push({type:"TEXT",layer,x,y,s,h}),B=(x,y,X,Y)=>{L(x,y,X,y,"FRAME");L(X,y,X,Y,"FRAME");L(X,Y,x,Y,"FRAME");L(x,Y,x,y,"FRAME")},C=(x,y,rad,layer)=>out.push({type:"CIRCLE",layer,x,y,rad});
 const arrow=(x,y,ux,uy,n=23)=>{L(x,y,x+ux*n-uy*n*.28,y+uy*n+ux*n*.28);L(x,y,x+ux*n+uy*n*.28,y+uy*n-ux*n*.28)};
 const hor=(x,X,y,ref1,ref2,t,ht=40)=>{L(x,ref1,x,y+24);L(X,ref2,X,y+24);L(x,y,X,y);arrow(x,y,1,0);arrow(X,y,-1,0);T((x+X)/2-t.length*ht*.25,y+24,t,ht)};
 const ver=(x,y,Y,ref1,ref2,t,ht=38)=>{L(ref1,y,x+20,y);L(ref2,Y,x+20,Y);L(x,y,x,Y);arrow(x,y,0,1,Math.min(23,(Y-y)/4));arrow(x,Y,0,-1,Math.min(23,(Y-y)/4));T(x+27,(y+Y)/2-ht/2,t,ht)};
 B(-1580,-1770,3500,1630);L(-1580,-1410,3500,-1410,"FRAME");
 T(-1480,1515,"ELK 516 | ROTOR TRANSVERSE SECTION",65);T(-1480,1430,"2.65 MVA / 6.3 kV / 50 Hz / 250 rpm",43);
 hor(-1255.5,1255.5,1325,0,0,"%%c2511",46);
 // Diameter of the inside circular yoke; outer yoke reference is shown separately.
 let angle=Math.PI/4,u=Math.cos(angle),v=Math.sin(angle);
 L(-953.5*u,-953.5*v,953.5*u,953.5*v);arrow(-953.5*u,-953.5*v,u,v,32);arrow(953.5*u,953.5*v,-u,-v,32);T(-470,115,"%%c1907",46);
 for(let k=-1275;k<1275;k+=125){L(k,0,Math.min(k+75,1275),0,"CENTER");L(0,k,0,Math.min(k+75,1275),"CENTER")}
 C(1157,0,160,"DETAIL_REF");L(1317,0,1480,0,"DETAIL_REF");L(1480,0,1570,90,"DETAIL_REF");T(1510,120,"B",48,"DETAIL_REF");
 T(-1240,-1340,"MAIN VIEW | 24 POLES / 15 DEG PITCH",40);
 T(1760,1435,"DETAIL B | POLE AND AIR GAP",52);T(1760,1350,"4x enlarged from main view",36);
 // Use exact first pole and coil entities from the source DXF. Rotate by 90 degrees in display.
 const cx=2440,cy=-60,k=4,ry=1058.5,ri=953.5;
 const P=(x,y)=>[cx+k*y,cy+k*(x-ry)];
 const det=(x,y,X,Y,layer="DETAIL")=>L(...P(x,y),...P(X,Y),layer);
 const pole=es.filter(e=>e[8]==="POLE").slice(0,38),coil=es.filter(e=>e[8]==="ROTOR_COIL").slice(0,8);
 for(let e of pole)det(+e[10],+e[20],+e[11],+e[21]);
 for(let e of coil)det(+e[10],+e[20],+e[11],+e[21],"DETAIL_COPPER");
 const arc=(rr,lo,hi,layer)=>{for(let n=0;n<40;n++){let t=lo+(hi-lo)*n/40,tt=lo+(hi-lo)*(n+1)/40;det(rr*Math.cos(t),rr*Math.sin(t),rr*Math.cos(tt),rr*Math.sin(tt),layer)}};
 const span=7.5*Math.PI/180;
 arc(ry,-span,span,"DETAIL");arc(ri,-span,span,"DETAIL");
 for(let a of [-span,span])det(ry*Math.cos(a),ry*Math.sin(a),ri*Math.cos(a),ri*Math.sin(a),"CUT_EDGE");
 // Actual stator bore radius, shown as reference only.
 const amax=123.75/1260.5;
 arc(1260.5,-amax-.012,amax+.012,"GAP_REF");
 // Radial gap segments at centre and both tips, with leaders into a clear area.
 det(1255.5,0,1260.5,0,"GAP_MARK");
 for(let t of [-amax,amax]){let rr=1260.5-5/Math.cos(Math.PI*.375);det(rr*Math.cos(t),rr*Math.sin(t),1260.5*Math.cos(t),1260.5*Math.sin(t),"GAP_MARK")}
 const [mx,my]=P(1258,0);L(mx,my,mx,1090,"DETAIL_REF");L(mx,1090,2020,1090,"DETAIL_REF");T(2020,1120,"Centre gap 5 mm",36);
 let [ex,ey]=P(1254*Math.cos(-amax),1254*Math.sin(-amax));L(ex,ey,1820,930,"DETAIL_REF");T(1650,960,"Tip gap 13.066",36);
 const [cl,root]=P(ry,-85.75),[cr]=P(ry,85.75),shoe=cy+k*(1216.1-ry),tip=cy+197*k;
 // Core width measured inside the pole (not along curved root).
 L(cl,cy+300,cr,cy+300);arrow(cl,cy+300,1,0);arrow(cr,cy+300,-1,0);T(cx-70,cy+328,"171.5",38);
 ver(3080,cy,shoe,cx,cx+122.27064*k,"157.6");ver(3080,shoe,tip,cx+122.27064*k,cx,"39.4");
 ver(3260,cy,tip,3080,3080,"197");
 // Yoke thickness at the centre radial line.
 ver(3080,cy-105*k,cy,cx,cx,"105");
 T(1800,-680,"Yoke OD 2117 / ID 1907 mm",40);
 T(1800,-765,"Pole arc: 247.5 mm (nominal)",38);
 T(1800,-850,"Profile: variable air gap, Eq. (85)",36);
 T(1800,-935,"Coil packs shown. See CAD-004.",36);
 T(1800,-1020,"Stator bore shown for gap reference.",36);
 T(1800,-1105,"Shaft / damper / supports: open.",36);
 T(-1480,-1505,"CAD-002 | ROTOR | PRELIMINARY DESIGN",53);
 T(-1480,-1595,"UNITS: mm   MAIN: 1:1 MODEL GEOMETRY   DETAIL: 4x   PLOT: FIT",38);
 T(-1480,-1680,"Geometry: D / H and Eq. (85) | No manufacturing tolerances assigned.",36);
 L(1770,-1770,1770,-1410,"FRAME");T(1840,-1505,"DRAWING: SG-CAD-002",44);T(1840,-1595,"REV A | 2026-12-02",38);T(1840,-1680,"SHEET 1 / 1 | NOT FOR PRODUCTION",36);
 const layers={DIM:7,CENTER:8,ANNOTATION:7,FRAME:7,DETAIL:7,CUT_EDGE:8,DETAIL_REF:4,DETAIL_COPPER:30,GAP_REF:8,GAP_MARK:1};
 let head=s.slice(0,i),end=head.lastIndexOf("ENDTAB")-1,tab=head.findIndex((v,i)=>v==="LAYER"&&head[i-1]==="2"&&head[i+1]==="70");head[tab+2]=String(+head[tab+2]+Object.keys(layers).length);
 let rows=[];for(let [l,c] of Object.entries(layers))rows.push("0","LAYER","2",l,"70","0","62",String(c),"6","CONTINUOUS");head.splice(end,0,...rows);
 let add=[];for(let e of out){if(e.type==="LINE")add.push(0,"LINE",8,e.layer,10,e.x,20,e.y,30,0,11,e.X,21,e.Y,31,0);else if(e.type==="TEXT")add.push(0,"TEXT",8,e.layer,10,e.x,20,e.y,30,0,40,e.h,1,e.s);else add.push(0,"CIRCLE",8,e.layer,10,e.x,20,e.y,30,0,40,e.rad)}
 let dxf=[...head,...geo,...add,...s.slice(j)].join("\n")+"\n";
 const X=x=>(x+1580)/5080*1200,Y=y=>(1630-y)/5080*1200,esc=s=>s.replace(/%%c/g,"Ø").replace(/&/g,"&amp;").replace(/</g,"&lt;"),h=804;
 let svg=`<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="${h}" viewBox="0 0 1200 ${h}"><rect width="1200" height="${h}" fill="white"/><g fill="none" stroke="#253847" stroke-width="0.85">`;
 const path=(x,y,xx,yy,c)=>`<path d="M${X(x)} ${Y(y)} L${X(xx)} ${Y(yy)}" stroke="${c}"/>`;
 for(let e of es){let c=e[8]==="ROTOR_COIL"?"#a96836":"#253847";if(e.type==="LINE")svg+=path(+e[10],+e[20],+e[11],+e[21],c);else{let a=+e[50]*Math.PI/180,b=+e[51]*Math.PI/180,r=+e[40];svg+=`<path d="M${X(r*Math.cos(a))} ${Y(r*Math.sin(a))} A${r/5080*1200} ${r/5080*1200} 0 0 0 ${X(r*Math.cos(b))} ${Y(r*Math.sin(b))}" stroke="${c}"/>`}}
 for(let e of out){let c=e.layer==="DETAIL_COPPER"?"#a96836":e.layer==="GAP_MARK"||e.layer==="DETAIL_REF"?"#397ca9":["CENTER","CUT_EDGE","GAP_REF"].includes(e.layer)?"#8295a5":"#253847";if(e.type==="LINE")svg+=path(e.x,e.y,e.X,e.Y,c);else if(e.type==="CIRCLE")svg+=`<circle cx="${X(e.x)}" cy="${Y(e.y)}" r="${e.rad/5080*1200}" stroke="${c}"/>`;else svg+=`<text x="${X(e.x)}" y="${Y(e.y)}" font-family="Arial,sans-serif" font-size="${e.h/5080*1200}" fill="${c}" stroke="none">${esc(e.s)}</text>`}
 return {dxf,svg:svg+"</g></svg>\n",annotations:out.length};
}
const result=build(fs.readFileSync(path.join(root,"AutoCAD/Geometry/Rotor_Section.dxf"),"utf8"));fs.writeFileSync(path.join(root,"AutoCAD/Technical_Drawings/Rotor_Technical_Drawing.dxf"),result.dxf);fs.writeFileSync(path.join(root,"AutoCAD/Generated_Previews/cad002-rotor.svg"),result.svg);
