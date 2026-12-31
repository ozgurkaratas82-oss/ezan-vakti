import * as es from 'esbuild';import fs from 'fs';
const TS=[1,2,3,4,5,6,7,8,9,10,11,12];
const g=await es.build({entryPoints:['src/app.js'],bundle:true,minify:true,format:'iife',target:'safari15',write:false,loader:{'.json':'json'}});
const kod=g.outputFiles[0].text.replaceAll('</script','<\\/script'),b64=(p,m)=>`data:${m};base64,`+fs.readFileSync(p).toString('base64');
const kurf='node_modules/@fontsource/scheherazade-new/files/scheherazade-new-arabic-700-normal.woff2',stil=fs.readFileSync('src/stil.css','utf8'),html=fs.readFileSync('src/index.html','utf8');
const yap=(s,k,bas)=>html.replace('<!--BAS-->',()=>bas).replace('/*STIL*/',()=>s).replace('/*KOD*/',()=>k);
const gor={};for(const n of TS)gor[n]=b64(`temalar/${n}.jpg`,'image/jpeg');
gor.kemer=b64('temalar/tek10.jpg','image/jpeg');for(const n of ['tane','imame','yuzuk','yuzukb'])gor[n]=b64(`temalar/${n}.webp`,'image/webp');
fs.writeFileSync('Ezan Vakti.html',yap(stil.replace('FONT',b64(kurf,'font/woff2')),`window.EZAN_SIMGE=${JSON.stringify(b64('temalar/simge180.png','image/png'))};window.EZAN_GORSEL=${JSON.stringify(gor)};`+kod,''));
console.log('önizleme',(fs.statSync('Ezan Vakti.html').size/1e6).toFixed(2)+' MB');
/* ---- yayın klasörü ---- */
const GOOGLE='';/* Google Cloud istemci kimliği */const SITE='https://ozgurkaratas82-oss.github.io/ezan-vakti/',O='yayin/';
if(process.argv[2]==='yayin'){
  fs.rmSync(O,{recursive:true,force:true});for(const k of ['tema','vakit'])fs.mkdirSync(O+k,{recursive:true});
  for(const n of TS){fs.copyFileSync(`temalar/${n}.jpg`,`${O}tema/${n}.jpg`);fs.copyFileSync(`temalar/w${n}.jpg`,`${O}tema/w${n}.jpg`)}
  for(const a of [...TS.map(n=>'tek'+n),...[0,1].flatMap(t=>[0,1,2,3,4,5].map(i=>'pen'+t+i))])fs.copyFileSync(`temalar/${a}.jpg`,`${O}tema/${a}.jpg`);fs.copyFileSync('temalar/tek10.jpg',O+'tema/ornek.jpg');fs.copyFileSync(kurf,O+'kuran.woff2');for(const n of ['tane','imame','yuzuk','yuzukb'])fs.copyFileSync(`temalar/${n}.webp`,`${O}tema/${n}.webp`);for(const n of [180,512,'m'])fs.copyFileSync(`temalar/simge${n}.png`,`${O}simge${n}.png`);
  await es.build({stdin:{contents:`export {TR,ad,bul,ilce} from './src/vakit.js';export {timesFor} from 'mihrab-methods/diyanet'`,resolveDir:'.'},bundle:true,format:'esm',platform:'node',outfile:'/tmp/v.mjs',loader:{'.json':'json'}});
  const {TR,ad,timesFor}=await import('file:///tmp/v.mjs'),A=['fajr','sunrise','dhuhr','asr','maghrib','isha'],b=new Date(),bas=Date.UTC(b.getUTCFullYear(),b.getUTCMonth(),b.getUTCDate()-2);
  for(const p of TR){const j={};for(let i=0;i<400;i++){const d=new Date(bas+i*864e5),t=timesFor(p,{year:d.getUTCFullYear(),month:d.getUTCMonth()+1,day:d.getUTCDate()}).times;j[d.toISOString().slice(0,10)]=A.map(k=>t[k].printed.replace(':','')).join('')}fs.writeFileSync(`${O}vakit/${p.key}.json`,JSON.stringify(j))}
  fs.copyFileSync('src/sinir.json',O+'vakit/sinir.json');
  for(let a=0;a<13;a++){const i=new Date(Date.UTC(b.getUTCFullYear(),b.getUTCMonth()+a,1)),y=i.getUTCFullYear(),m=i.getUTCMonth()+1,g=new Date(Date.UTC(y,m,0)).getUTCDate(),j={};let tam=true;
    try{for(const p of TR){let s='';for(let d=1;d<=g;d++){const t=timesFor(p,{year:y,month:m,day:d}).times;s+=A.map(k=>t[k].printed.replace(':','')).join('')}if(s.length!==g*24)throw 0;j[p.key]=s}}catch(e){tam=false}
    if(tam)fs.writeFileSync(`${O}vakit/ay-${y}-${String(m).padStart(2,'0')}.json`,JSON.stringify(j));else console.log('ay yok',y,m)}
  fs.writeFileSync(O+'widget.js',fs.readFileSync('src/widget.js','utf8').replace('__SITE__',SITE).replace('__YERLER__',()=>JSON.stringify(TR.map(p=>[p.key,ad(p),p.lat,p.lon]))));
  const yuk=fs.readFileSync('src/yukleyici.js','utf8').replace('__SITE__',SITE);fs.writeFileSync(O+'yukleyici.txt',yuk);fs.writeFileSync(O+'uygulama.js',kod);
  const surum=(await import('crypto')).createHash('sha1').update(kod+stil+html+yuk+GOOGLE).update(fs.readFileSync('temalar/simge180.png')).digest('hex').slice(0,8);
  fs.writeFileSync(O+'index.html',yap(stil.replace('FONT','kuran.woff2'),'',`<link rel="manifest" href="manifest.json"><link rel="apple-touch-icon" href="simge180.png"><meta name="description" content="Diyanet vakitleri, kıble, namaz sureleri, tesbih, hadis ve tecvit">`).replace('<script></script>',()=>`<script>window.EZAN_SITE=1;window.EZAN_GOOGLE='${GOOGLE}';window.EZAN_SIMGE='simge180.png';window.EZAN_GORSEL={${TS.map(n=>`${n}:'tema/${n}.jpg'`)},kemer:'tema/ornek.jpg',tane:'tema/tane.webp',imame:'tema/imame.webp',yuzuk:'tema/yuzuk.webp',yuzukb:'tema/yuzukb.webp'};window.EZAN_YUKLEYICI=${JSON.stringify(yuk)}</script><script src="uygulama.js?${surum}"></script>`));
  fs.writeFileSync(O+'manifest.json',JSON.stringify({name:'Ezan Vakti',short_name:'Ezan Vakti',lang:'tr',start_url:'./',scope:'./',display:'standalone',background_color:'#0a1022',theme_color:'#0a1022',icons:[{src:'simge180.png',sizes:'180x180',type:'image/png'},{src:'simge512.png',sizes:'512x512',type:'image/png',purpose:'any'},{src:'simgem.png',sizes:'512x512',type:'image/png',purpose:'maskable'}]}));
  fs.writeFileSync(O+'sw.js',`const A='ezan-${surum}',L=['./','uygulama.js?${surum}','kuran.woff2','manifest.json','simge180.png','tema/tane.webp','tema/imame.webp','tema/ornek.jpg','tema/yuzuk.webp','tema/yuzukb.webp',${TS}].map(x=>typeof x==='number'?'tema/'+x+'.jpg':x);
self.oninstall=e=>e.waitUntil(caches.open(A).then(c=>c.addAll(L.map(u=>new Request(u,{cache:'reload'})))).then(()=>skipWaiting()));
self.onactivate=e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==A).map(x=>caches.delete(x)))).then(()=>clients.claim()));
self.onfetch=e=>{if(e.request.method!=='GET'||new URL(e.request.url).origin!==location.origin)return;e.respondWith(caches.match(e.request,{ignoreSearch:e.request.mode==='navigate'}).then(r=>r||fetch(e.request)))};`);
  console.log('yayın',TR.length,'yer, sürüm',surum);
}
