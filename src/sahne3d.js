// 3D kıble. Yalnız Kıble açılınca yüklenir; yalnız bir şey değişince çizer.
import * as T from 'three';
import {RoomEnvironment} from 'three/examples/jsm/environments/RoomEnvironment.js';
import {RoundedBoxGeometry} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
let R,cev,q=null,acik=false;
function hazirla(){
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
function ciz(){if(acik&&q)R.render(q.s,q.c)}
function goster(kutu){if(!hazirla())return false;q??=kibleKur();acik=true;kutu.replaceChildren(R.domElement);boyut(kutu);return true}
function boyut(kutu){const w=kutu.clientWidth,h=kutu.clientHeight;if(!w||!h||!q)return;const c=q.c;R.setSize(w,h);c.aspect=w/h;const f=5.35,u=c.position.length();c.fov=2*Math.atan(Math.max(f/2/u,f/2/u/c.aspect))*180/Math.PI;c.updateProjectionMatrix();ciz()}
let kare=0;
function kible(aci,yon,tamam){if(!q)return;q.K.rotation.y=-aci*Math.PI/180;q.hedef=yon*Math.PI/180;q.h.material.emissive.set(tamam?0x1f7a35:0);q.isa.material.emissive.set(tamam?0x14a040:0x5a3a00);if(!kare)kare=requestAnimationFrame(yumusat)}
let sonKare=0;function yumusat(z){if(z-sonKare<30){kare=requestAnimationFrame(yumusat);return}sonKare=z;/* saniyede en çok 30 kare */kare=0;if(!acik)return;let f=(q.hedef-q.hed)%(2*Math.PI);if(f>Math.PI)f-=2*Math.PI;if(f<-Math.PI)f+=2*Math.PI;q.hed+=f*.38;if(Math.abs(f)<.004)q.hed=q.hedef;q.d.rotation.y=q.hed;ciz();if(Math.abs(f)>=.004)kare=requestAnimationFrame(yumusat)}
window.EZAN_3D={goster,boyut,kible,gizle(){acik=false}};
