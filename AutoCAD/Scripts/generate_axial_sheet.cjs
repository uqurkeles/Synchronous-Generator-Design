const fs=require("fs"),path=require("path");const root=path.resolve(__dirname,"../..");fs.mkdirSync(path.join(root,"AutoCAD/Generated_Previews"),{recursive:true});
function build(raw){
 const s=raw.trimEnd().split("\n"),i=s.indexOf("ENTITIES")+1,j=s.indexOf("ENDSEC",i)-1,es=[];let e;
 for(let k=i;k<j;k+=2){if(s[k]==="0"){if(e)es.push(e);e={type:s[k+1]}}else e[s[k]]=s[k+1]}if(e)es.push(e);
 const orig=es.filter(e=>e.type==="LINE");if(orig.length!==88)throw Error("source lines "+orig.length);
 const out=[],f=x=>+x.toFixed(8),L=(x,y,X,Y,layer="DIM")=>out.push({type:"LINE",layer,x:f(x),y:f(y),X:f(X),Y:f(Y)}),T=(x,y,s,h=36,layer="ANNOTATION")=>out.push({type:"TEXT",layer,x,y,s,h}),B=(x,y,X,Y,l="FRAME")=>{L(x,y,X,y,l);L(X,y,X,Y,l);L(X,Y,x,Y,l);L(x,Y,x,y,l)};
 const ar=(x,y,u,v,n=24)=>{L(x,y,x+u*n-v*n*.28,y+v*n+u*n*.28);L(x,y,x+u*n+v*n*.28,y+v*n-u*n*.28)};
 const hd=(x,X,y,y1,y2,t,ht=36)=>{L(x,y1,x,y+18);L(X,y2,X,y+18);L(x,y,X,y);ar(x,y,1,0,Math.min(24,(X-x)/3));ar(X,y,-1,0,Math.min(24,(X-x)/3));T((x+X)/2-t.length*ht*.25,y+20,t,ht)};
 const vd=(x,y,Y,x1,x2,t,ht=36)=>{L(x1,y,x+18,y);L(x2,Y,x+18,Y);L(x,y,x,Y);ar(x,y,0,1,Math.min(24,(Y-y)/3));ar(x,Y,0,-1,Math.min(24,(Y-y)/3));T(x+24,(y+Y)/2-ht/2,t,ht)};
 for(let e of orig)L(+e[10],+e[20],+e[11],+e[21],e[8]);
 B(-1050,-1940,4050,1830);L(-1050,-1580,4050,-1580,"FRAME");L(1800,-1940,1800,-1580,"FRAME");
 T(-950,1720,"ELK 516 | GENERATOR AXIAL SECTION",65);T(-950,1635,"2.65 MVA / 6.3 kV / 50 Hz / 250 rpm",43);
 T(-940,1550,"MAIN VIEW | POLE CENTRE PLANE",40);
 for(let x=-800;x<800;x+=120)L(x,0,x+70,0,"CENTER");
 for(let y=-1510;y<1510;y+=120)L(0,y,0,y+70,"CENTER");
 vd(-750,-1475.5,1475.5,-195,-195,"%%c2951",40);
 T(-670,-110,"Machine axis",40);L(-450,-30,-300,0,"LEADER");
 T(-940,-1530,"1:1 model geometry | shaft not defined",35);
 // Enlarged positive-radius portion from exactly the same source geometry.
 const k=4,cx=2030,cy=-1050,P=(x,y)=>[cx+k*x,cy+k*(y-950)],det=(x,y,X,Y,l)=>L(...P(x,y),...P(X,Y),l);
 for(let e of orig)if(+e[20]>0&&+e[21]>0)det(+e[10],+e[20],+e[11],+e[21],"DETAIL_"+e[8]);
 const Y=y=>P(0,y)[1],X=x=>P(x,950)[0];
 T(1130,1540,"DETAIL G | UPPER RADIAL HALF",52);T(1130,1460,"4x enlarged | gross axial envelopes",36);
 hd(X(-195),X(195),Y(1475.5)+200,Y(1475.5),Y(1475.5),"390",44);
 // Packet and duct dimensions at upper contour.
 hd(X(-195),X(-195+330/7),Y(1475.5)+75,Y(1475.5),Y(1475.5),"47.143",35);
 let duct=-195+330/7;let [gx,gy]=P(duct+5,1430);
 L(gx,gy,1080,1250,"LEADER");L(1080,1250,880,1250,"LEADER");T(800,1280,"10 mm duct",36);
 // Axial length dimensions under the rotor, centreline gap leader.
 hd(X(-190),X(190),Y(953.5)-135,Y(953.5),Y(953.5),"380",44);
 let [mx,my]=P(0,1258);L(mx,my,3070,my,"LEADER");L(3070,my,3170,my+95,"LEADER");T(3190,my+105,"5 mm gap",38);
 T(3190,my+53,"at pole centre",32);
 // Rotor end winding and material callouts without defining unsupported overhang.
 let [ex,ey]=P(209.5,1133);L(ex,ey,3050,ey,"LEADER");L(3050,ey,3140,ey+65,"LEADER");T(3150,ey+75,"Rotor coil end",36);
 T(3150,ey+24,"34 mm strip",32);
 let [sx,sy]=P(125,1390);L(sx,sy,3100,sy,"LEADER");T(3130,sy+10,"Stator pack",38);
 T(3130,sy-45,"Gross envelope",32);
 let [px,py]=P(90,1210);L(px,py,3050,py,"LEADER");T(3080,py+12,"Rotor pole",36);
 let [yx,yy]=P(75,1000);L(yx,yy,3050,yy,"LEADER");T(3080,yy+12,"Rotor yoke",36);
 T(1090,-1305,"7 x 47.143 mm packs + 6 x 10 mm ducts = 390 mm",38);
 T(1090,-1370,"Net stack length: 330 mm | effective magnetic length: 372.857 mm",33);
 T(1090,-1435,"Effective length is not a physical CAD dimension.",33);
 T(1090,-1500,"Stator end windings, shaft and supports: not defined.",33);
 T(-950,-1680,"CAD-005 | AXIAL SECTION | PRELIMINARY DESIGN",52);
 T(-950,-1770,"UNITS: mm | MAIN: 1:1 | DETAIL G: 4x | PLOT: FIT",38);
 T(-950,-1855,"HESAP-016 / D.d / J | NOT FOR PRODUCTION",36);
 T(1880,-1680,"DRAWING: SG-CAD-005",44);T(1880,-1770,"REV A | 2026-12-02",38);T(1880,-1855,"SHEET 1 / 1",36);
 const layers={DIM:7,ANNOTATION:7,FRAME:7,LEADER:7,CENTER:8,DETAIL_STATOR:7,DETAIL_POLE:4,DETAIL_YOKE:8,DETAIL_ROTOR_COIL:30};
 let head=s.slice(0,i),end=head.lastIndexOf("ENDTAB")-1,tab=head.findIndex((v,i)=>v==="LAYER"&&head[i-1]==="2"&&head[i+1]==="70");head[tab+2]=String(+head[tab+2]+Object.keys(layers).length);let rows=[];for(let [l,c] of Object.entries(layers))rows.push("0","LAYER","2",l,"70","0","62",String(c),"6","CONTINUOUS");head.splice(end,0,...rows);
 let add=[];for(let e of out){if(e.type==="LINE")add.push(0,"LINE",8,e.layer,10,e.x,20,e.y,30,0,11,e.X,21,e.Y,31,0);else add.push(0,"TEXT",8,e.layer,10,e.x,20,e.y,30,0,40,e.h,1,e.s)}
 const dxf=[...head,...add,...s.slice(j)].join("\n")+"\n";
 const xs=x=>(x+1050)/5100*1200,ys=y=>(1830-y)/5100*1200,esc=s=>s.replace(/%%c/g,"Ø").replace(/&/g,"&amp;").replace(/</g,"&lt;");
 const col={STATOR:"#253847",POLE:"#397ca9",YOKE:"#657587",ROTOR_COIL:"#a96836",DETAIL_STATOR:"#253847",DETAIL_POLE:"#397ca9",DETAIL_YOKE:"#657587",DETAIL_ROTOR_COIL:"#a96836",CENTER:"#8295a5"};
 let svg=`<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="888" viewBox="0 0 1200 888"><rect width="1200" height="888" fill="white"/><g fill="none" stroke="#253847" stroke-width=".85">`;
 for(let e of out){let c=col[e.layer]||"#253847";if(e.type==="LINE")svg+=`<path d="M${xs(e.x)} ${ys(e.y)} L${xs(e.X)} ${ys(e.Y)}" stroke="${c}"/>`;else svg+=`<text x="${xs(e.x)}" y="${ys(e.y)}" font-family="Arial,sans-serif" font-size="${e.h/5100*1200}" fill="${c}" stroke="none">${esc(e.s)}</text>`}
 return {dxf,svg:svg+"</g></svg>\n",n:out.length};
}
const b=build(fs.readFileSync(path.join(root,"AutoCAD/Geometry/Axial_Section.dxf"),"utf8"));fs.writeFileSync(path.join(root,"AutoCAD/Technical_Drawings/Axial_Technical_Drawing.dxf"),b.dxf);fs.writeFileSync(path.join(root,"AutoCAD/Generated_Previews/cad005-axial.svg"),b.svg);
