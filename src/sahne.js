// 3D sahneler: kıble ve tesbih. Yalnız bir şey değişince çizer, boşta pil harcamaz.
import * as T from 'three';
import {RoomEnvironment} from 'three/examples/jsm/environments/RoomEnvironment.js';
import {RoundedBoxGeometry} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
let R,cev,aktif=null;const S={};
export function hazirla(){
  if(R)return true;
  try{R=new T.WebGLRenderer({antialias:true,alpha:true,powerPreference:'low-power'})}catch(e){return false}
  R.setPixelRatio(Math.min(devicePixelRatio,2));R.toneMapping=T.ACESFilmicToneMapping;R.toneMappingExposure=.95;R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap;
  const p=new T.PMREMGenerator(R);cev=p.fromScene(new RoomEnvironment(),.03).texture;p.dispose();return true;
}
function temel(){const s=new T.Scene();s.environment=cev;s.environmentIntensity=.62;const g=new T.DirectionalLight(0xffe2b0,2.3);g.position.set(3,7,4);g.castShadow=true;g.shadow.mapSize.set(1024,1024);Object.assign(g.shadow.camera,{left:-4,right:4,top:4,bottom:-4});g.shadow.radius=6;s.add(g);return s}
const pirinc=(c=0xc9973f,r=.26)=>new T.MeshStandardMaterial({color:c,metalness:1,roughness:r});
const tuval=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;return t};
function kadran(){return tuval(1024,1024,(x,w)=>{const o=w/2;const g=x.createRadialGradient(o,o,40,o,o,o);g.addColorStop(0,'#1c4a78');g.addColorStop(.7,'#0d2748');g.addColorStop(1,'#081529');x.fillStyle=g;x.fillRect(0,0,w,w);x.translate(o,o);
  x.strokeStyle='#d9ad5a';for(let i=0;i<360;i+=3){x.save();x.rotate(i*Math.PI/180);x.lineWidth=i%30?2:6;x.beginPath();x.moveTo(0,-480);x.lineTo(0,i%30?-458:-436);x.stroke();x.restore()}
  for(const [r,n,a] of [[300,16,0],[300,16,Math.PI/16]]){x.lineWidth=3;x.globalAlpha=.55;x.beginPath();for(let i=0;i<=n;i++){const q=a+i*7*2*Math.PI/n;x[i?'lineTo':'moveTo'](Math.cos(q)*r,Math.sin(q)*r)}x.stroke()}x.globalAlpha=1;for(const r of [310,425])
  {x.lineWidth=4;x.beginPath();x.arc(0,0,r,0,7);x.stroke()}
  x.font='700 66px system-ui,sans-serif';x.textAlign='center';x.textBaseline='middle';['K','D','G','B'].forEach((h,i)=>{x.save();x.rotate(i*Math.PI/2);x.fillStyle=i?'#f4dca8':'#ff8a70';x.fillText(h,0,-368);x.restore()})})}
function kabe(){const g=new T.Group(),siyah=new T.MeshStandardMaterial({color:0x0c0c0e,roughness:.85,metalness:.05});
  const m=new T.Mesh(new RoundedBoxGeometry(.72,.86,.66,3,.02),siyah);m.position.y=.43;m.castShadow=true;g.add(m);
  const b=new T.Mesh(new T.BoxGeometry(.735,.1,.675),new T.MeshStandardMaterial({map:tuval(1024,96,(x,w,h)=>{x.fillStyle='#b98a32';x.fillRect(0,0,w,h);x.strokeStyle='#5a3d10';x.lineWidth=5;x.strokeRect(-9,8,w+18,h-16);for(let i=0;i<w;i+=32){x.beginPath();x.moveTo(i,h/2);x.lineTo(i+16,18);x.lineTo(i+32,h/2);x.lineTo(i+16,h-18);x.closePath();x.stroke()}}),metalness:.85,roughness:.35}));b.position.y=.64;g.add(b);
  const k=new T.Mesh(new T.BoxGeometry(.17,.36,.02),pirinc(0xd9a94a,.3));k.position.set(.14,.3,.335);g.add(k);
  const t=new T.Mesh(new T.BoxGeometry(.77,.05,.71),new T.MeshStandardMaterial({color:0x8f887a,roughness:.8}));t.position.y=.025;t.receiveShadow=true;g.add(t);return g}
function kibleKur(){const s=temel(),d=new T.Group(),c=new T.PerspectiveCamera(34,1,.1,50);c.position.set(0,6.4,5.4);c.lookAt(0,-.05,.05);
  const taban=new T.Mesh(new T.CylinderGeometry(2.42,2.5,.32,96),pirinc(0x8a6227,.34));taban.position.y=-.2;taban.receiveShadow=true;s.add(taban);
  const y=new T.Mesh(new T.CircleGeometry(2.12,96),new T.MeshStandardMaterial({map:kadran(),roughness:.55,metalness:.1}));y.rotation.x=-Math.PI/2;y.position.y=-.02;y.receiveShadow=true;d.add(y);
  const h=new T.Mesh(new T.TorusGeometry(2.25,.15,24,128),pirinc());h.rotation.x=Math.PI/2;h.castShadow=true;s.add(h);
  const K=new T.Group(),e=kabe();e.scale.setScalar(.95);e.position.z=-1.28;K.add(e);
  const sek=new T.Shape();sek.moveTo(0,.92);sek.lineTo(.17,0);sek.lineTo(0,-.55);sek.lineTo(-.17,0);sek.closePath();
  const ig=new T.Mesh(new T.ExtrudeGeometry(sek,{depth:.05,bevelEnabled:true,bevelSize:.025,bevelThickness:.03,bevelSegments:3}),pirinc(0xf0c462,.18));ig.rotation.x=-Math.PI/2;ig.position.y=.12;ig.castShadow=true;K.add(ig);
  const gob=new T.Mesh(new T.SphereGeometry(.15,32,24),pirinc(0xe2b75e,.15));gob.position.y=.16;gob.castShadow=true;K.add(gob);d.add(K);s.add(d);
  const isa=new T.Mesh(new T.ConeGeometry(.11,.3,4),new T.MeshStandardMaterial({color:0xffd27a,emissive:0x5a3a00,roughness:.3,metalness:.6}));isa.rotation.x=Math.PI/2;isa.position.set(0,.24,-2.25);s.add(isa);
  return{s,c,d,K,h,isa,ac:0,hed:0}}
// Tesbih: gerçek tane ve imame fotoğraflarından dizilir
function tesbihKur(){const q={foto:1,tv:document.createElement('canvas'),n:0,kay:0},G=window.EZAN_GORSEL,yuk=u=>{const i=new Image();i.onload=ciz;i.src=u;return i};q.t=yuk(G.tane);q.i=yuk(G.imame);
  const leke=(r,g,b,a)=>{const c=document.createElement('canvas');c.width=c.height=96;const x=c.getContext('2d'),d=x.createRadialGradient(48,48,8,48,48,48);d.addColorStop(0,`rgba(${r},${g},${b},${a})`);d.addColorStop(.55,`rgba(${r},${g},${b},${a*.55})`);d.addColorStop(1,`rgba(${r},${g},${b},0)`);x.fillStyle=d;x.fillRect(0,0,96,96);return c};q.gol=leke(0,0,0,.85);q.isi=leke(236,128,18,.5);return q}
const BIL=[87,132,80,40];/* imamedeki bileziğin yeri */
// Tesbih ekranı doldurur; imame üstten halkanın içine sarkar
function halka(W,H){const N=600,P=[],cx=W/2,rx=W/2-25,ry=H/2-27,cy=H/2-4,us=2/2.35,f=v=>Math.sign(v)*Math.abs(v)**us;
  for(let i=0;i<=N;i++){const t=i/N*2*Math.PI;P.push([cx+rx*f(Math.sin(t))*(1+.012*Math.sin(3*t)),cy-ry*f(Math.cos(t))])}
  const L=[0];for(let i=1;i<=N;i++)L.push(L[i-1]+Math.hypot(P[i][0]-P[i-1][0],P[i][1]-P[i-1][1]));const T_=L[N],imY=Math.min(ry*1.74,W*1.15);
  return{cx,ust:cy-ry,imY,iw:imY*133/999,top:T_,yer(u){u=Math.max(0,Math.min(T_,u));let a=0,b=N;while(b-a>1){const m=(a+b)>>1;L[m]<=u?a=m:b=m}const t=(u-L[a])/(L[b]-L[a]||1);return[P[a][0]+(P[b][0]-P[a][0])*t,P[a][1]+(P[b][1]-P[a][1])*t,Math.atan2(P[b][1]-P[a][1],P[b][0]-P[a][0])]}}}
function fotoCiz(q){const o=Math.min(devicePixelRatio,3),W=q.W,H=q.H;if(!q.t.complete||!q.i.complete||!q.t.naturalWidth||!q.i.naturalWidth||!W)return;const x=q.tv.getContext('2d');x.setTransform(o,0,0,o,0,0);x.clearRect(0,0,W,H);x.imageSmoothingQuality='high';
  const R=halka(W,H),uc=R.iw*.42,bil=.34/* gümüş bilezik, tane boyuna oranla */,bos=R.top*.055,tL=(R.top-2*uc-bos)/(33+2*bil),tH=tL*.86,n=q.n%33;
  const yol=(a,b)=>{x.beginPath();for(let i=0;i<=240;i++){const p=R.yer((a+(b-a)*i/240)*R.top);x[i?'lineTo':'moveTo'](p[0],p[1])}x.lineWidth=Math.max(2,tH*.1);x.strokeStyle='#2b1c0c';x.stroke();x.lineWidth*=.5;x.strokeStyle='#d3a65e';x.stroke()};
  const ek=i=>(i>10?bil:0)+(i>21?bil:0),kay=i=>i<n?1:i===n?q.kay:0,yer=(i,s)=>R.yer(R.top-(uc+tL*s+bos*(1-kay(i))));
  const T_=q.B=Array.from({length:33},(_,i)=>yer(i,i+.5+ek(i))),D=T_.map((p,i)=>({p,i}));for(const k of [11,22])D.push({p:yer(k-1,k+bil*(k/11-.5)),b:1});
  const goster=(l)=>{for(const d of l){const p=d.p,g=d.b?bil:1;x.save();x.translate(p[0]+tH*.16,p[1]+tH*.3);x.rotate(p[2]);x.drawImage(q.gol,-tL*.78*(d.b?.6:1),-tH*.8,tL*1.56*(d.b?.6:1),tH*1.6);x.restore()}
    x.globalCompositeOperation='lighter';for(const d of l)if(!d.b){const p=d.p;x.save();x.translate(p[0]+tH*.14,p[1]+tH*.44);x.rotate(p[2]);x.drawImage(q.isi,-tL*.45,-tH*.4,tL*.9,tH*.8);x.restore()}x.globalCompositeOperation='source-over';
    for(const d of l){const p=d.p;let r=p[2];if(-Math.sin(r)*.45+Math.cos(r)*-.9>0)r+=Math.PI;x.save();x.translate(p[0],p[1]);x.rotate(r);
      if(d.b){/* imamenin lale işli gümüş bileziği */const h=tH*.98,w=tL*bil*1.5;x.rotate(Math.PI/2);x.drawImage(q.i,...BIL,-h/2,-w/2,h,w)}
      else x.drawImage(q.t,((d.i*5+(d.i>>2))%6)*180,(d.i<n?1:0)*148,180,148,-tL*.515,-tH/2,tL*1.03,tH);x.restore()}};
  yol(0,1);goster(D);
  const k=R.iw/133;x.drawImage(q.i,R.cx-R.iw/2-60*k,R.ust-R.imY*.03-60*k,q.i.naturalWidth*k,q.i.naturalHeight*k)}
// Zikirmatik: fotoğraf yüzük; ekrana ışıklı sayı yazılır, alttaki düğme basılır
function zikirKur(){const q={foto:2,tv:document.createElement('canvas'),n:0,bas:0},i=new Image();i.onload=ciz;i.src=window.EZAN_GORSEL.yuzuk;const j=new Image();j.onload=ciz;j.src=window.EZAN_GORSEL.yuzukb;q.Y=[i,j];q.i=i;return q}
export function yuzuk(b){if(S.zikir){S.zikir.i=S.zikir.Y[b?1:0];ciz()}}
const SEG={0:'abcdef',1:'bc',2:'abged',3:'abgcd',4:'fgbc',5:'afgcd',6:'afgedc',7:'abc',8:'abcdefg',9:'abcdfg'};
function zikirCiz(q){const W=q.W,H=q.H;if(!q.i.complete||!q.i.naturalWidth||!W)return;const o=Math.min(devicePixelRatio,3),x=q.tv.getContext('2d'),iw=520,ih=722,k=Math.min((W+6)/iw,(H-16)/ih),dx=(W-iw*k)/2,dy=(H-8-ih*k)/2;
  x.setTransform(o,0,0,o,0,0);x.clearRect(0,0,W,H);x.imageSmoothingQuality='high';
  x.save();x.translate(W/2,dy+ih*k-6);x.scale(1,.16);const g=x.createRadialGradient(0,0,10,0,0,iw*k*.52);g.addColorStop(0,'rgba(0,0,0,.85)');g.addColorStop(1,'rgba(0,0,0,0)');x.fillStyle=g;x.fillRect(-iw*k,-iw*k,2*iw*k,2*iw*k);x.restore();
  x.translate(dx,dy);x.scale(k,k);x.drawImage(q.i,0,0);x.translate(-252,-160);/* bundan sonrası özgün fotoğrafın noktalarıyla */
  if(q.bas>0){const b=q.bas,cx=516.5,cy=742;x.save();x.beginPath();x.ellipse(cx,cy,104,78,0,0,7);x.clip();x.fillStyle='#2b1c08';x.fillRect(cx-110,cy-85,220,170);const m=1-.045*b;x.translate(cx,cy+3*b);x.scale(m,m);x.translate(-cx,-cy);x.beginPath();x.ellipse(cx,cy,104,78,0,0,7);x.clip();x.drawImage(q.i,252,160);x.fillStyle=`rgba(30,14,0,${.2*b})`;x.fillRect(cx-110,cy-85,220,170);x.restore()}
  const t=String(q.n%100000),r=[1.12,1.12,1,.76,.6][t.length-1],dw=74*r,dh=134*r,b=14.5*r,ar=17*r,gen=[...t].map(c=>c==='1'?b*1.5:dw),X0=512-(gen.reduce((a,c)=>a+c,0)+(t.length-1)*ar)/2,y0=348-dh/2;const by=q.i===q.Y[1];x.fillStyle=by?'#fffaf0':'#fff4d6';x.shadowColor=by?'#ffd9a0':'#ffae2e';x.shadowBlur=13*k*o;x.beginPath();
  const cub=(X,Y,ya)=>{const L=ya?dw-b:dh/2-b/2-1.5,m=b/2;if(ya){x.moveTo(X,Y+m);x.lineTo(X+m,Y);x.lineTo(X+L-m,Y);x.lineTo(X+L,Y+m);x.lineTo(X+L-m,Y+b);x.lineTo(X+m,Y+b)}else{x.moveTo(X+m,Y);x.lineTo(X+b,Y+m);x.lineTo(X+b,Y+L-m);x.lineTo(X+m,Y+L);x.lineTo(X,Y+L-m);x.lineTo(X,Y+m)}x.closePath()};
  let xx=X0;[...t].forEach((c,i)=>{const X=xx-(c==='1'?dw-b*1.25:0);xx+=gen[i]+ar;const v=f=>SEG[c].includes(f),hd=dh/2;v('a')&&cub(X+b/2,y0,1);v('g')&&cub(X+b/2,y0+hd-b/2,1);v('d')&&cub(X+b/2,y0+dh-b,1);v('f')&&cub(X,y0+b/2+1);v('b')&&cub(X+dw-b,y0+b/2+1);v('e')&&cub(X,y0+hd+2);v('c')&&cub(X+dw-b,y0+hd+2)});x.fill();x.shadowBlur=0;
  const m=q.n?((q.n-1)%33)+1:0;for(let i=0;i<33;i++){x.fillStyle=i<m?(by?'#ffe2b0':'#ffc55a'):'#34363b';x.beginPath();x.arc(512+(i-16)*7.7,457,i<m?2.7:2,0,7);x.fill()}}
export function zikir(n,canli){const q=S.zikir;if(!q)return;q.n=n;cancelAnimationFrame(q.k);q.bas=0;if(!canli){ciz();return}const t0=performance.now(),f=()=>{const t=Math.min(1,(performance.now()-t0)/170);q.bas=Math.sin(t*Math.PI);if(t===1)q.bas=0;ciz();if(t<1)q.k=requestAnimationFrame(f)};f()}
function ciz(){if(!aktif)return;const q=S[aktif];if(q.foto)return q.foto===2?zikirCiz(q):fotoCiz(q);R.render(q.s,q.c)}
export function goster(ad,kutu){if(ad==='kible'&&!hazirla())return false;S[ad]??=ad==='kible'?kibleKur():ad==='zikir'?zikirKur():tesbihKur();aktif=ad;kutu.replaceChildren(S[ad].foto?S[ad].tv:R.domElement);boyut(kutu);ciz();return true}
export function boyut(kutu){if(!aktif)return;const w=kutu.clientWidth,h=kutu.clientHeight;if(!w||!h)return;const q=S[aktif];if(q.foto){const o=Math.min(devicePixelRatio,3);q.W=w;q.H=h;q.tv.width=w*o;q.tv.height=h*o;q.tv.style.width=w+'px';q.tv.style.height=h+'px';ciz();return}const c=q.c;R.setSize(w,h);c.aspect=w/h;const f=5.35,fy=5.35,u=c.position.length();c.fov=2*Math.atan(Math.max(fy/2/u,f/2/u/c.aspect))*180/Math.PI;c.updateProjectionMatrix();ciz()}
export function gizle(){aktif=null}
let kare=0;
export function kible(aci,yon,tamam){const q=S.kible;if(!q)return;q.K.rotation.y=-aci*Math.PI/180;q.hedef=yon*Math.PI/180;q.h.material.emissive.set(tamam?0x1f7a35:0);q.isa.material.emissive.set(tamam?0x14a040:0x5a3a00);if(!kare)kare=requestAnimationFrame(yumusat)}
let sonKare=0;function yumusat(z){if(z-sonKare<30){kare=requestAnimationFrame(yumusat);return}sonKare=z;/* saniyede en çok 30 kare */kare=0;const q=S.kible;if(aktif!=='kible')return;let f=(q.hedef-q.hed)%(2*Math.PI);if(f>Math.PI)f-=2*Math.PI;if(f<-Math.PI)f+=2*Math.PI;q.hed+=f*.38;if(Math.abs(f)<.004)q.hed=q.hedef;q.d.rotation.y=q.hed;ciz();if(Math.abs(f)>=.004)kare=requestAnimationFrame(yumusat)}
export function tesbih(n,canli){const q=S.tesbih;if(!q)return;if(!canli){q.n=n;q.kay=0;ciz();return}
  q.n=n-1;const t0=performance.now();cancelAnimationFrame(q.k);const f=()=>{q.kay=Math.min(1,(performance.now()-t0)/170);ciz();if(q.kay<1)q.k=requestAnimationFrame(f);else{q.n=n;q.kay=0;ciz()}};f()}
