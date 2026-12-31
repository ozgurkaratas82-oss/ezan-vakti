// Tesbih ve zikirmatik çizimi; 3D kıble ayrı dosyadan gerektiğinde gelir.
let aktif=null,son3=null,yuk3;const S={};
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
function ciz(){if(!aktif||aktif==='kible')return;const q=S[aktif];q.foto===2?zikirCiz(q):fotoCiz(q)}
export function yukle3(){return window.EZAN_3D?Promise.resolve():yuk3??=new Promise((t,r)=>{const s=document.createElement('script');s.src=window.EZAN_KIBLE;s.onload=t;s.onerror=()=>{s.remove();yuk3=null;r()};document.head.append(s)})}
export function goster(ad,kutu){aktif=ad;if(ad==='kible'){yukle3().then(()=>{if(aktif!=='kible')return;if(!window.EZAN_3D.goster(kutu))kutu.textContent='';if(son3)window.EZAN_3D.kible(...son3)},()=>{});return}S[ad]??=ad==='zikir'?zikirKur():tesbihKur();kutu.replaceChildren(S[ad].tv);boyut(kutu)}
export function boyut(kutu){if(!aktif)return;if(aktif==='kible'){window.EZAN_3D?.boyut(kutu);return}const w=kutu.clientWidth,h=kutu.clientHeight;if(!w||!h)return;const q=S[aktif],o=Math.min(devicePixelRatio,3);q.W=w;q.H=h;q.tv.width=w*o;q.tv.height=h*o;q.tv.style.width=w+'px';q.tv.style.height=h+'px';ciz()}
export function gizle(){aktif=null;window.EZAN_3D?.gizle()}
export function kible(...a){son3=a;window.EZAN_3D?.kible(...a)}
export function tesbih(n,canli){const q=S.tesbih;if(!q)return;if(!canli){q.n=n;q.kay=0;ciz();return}
  q.n=n-1;const t0=performance.now();cancelAnimationFrame(q.k);const f=()=>{q.kay=Math.min(1,(performance.now()-t0)/170);ciz();if(q.kay<1)q.k=requestAnimationFrame(f);else{q.n=n;q.kay=0;ciz()}};f()}
