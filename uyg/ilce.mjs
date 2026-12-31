import {places} from 'mihrab-methods/diyanet';import * as T from 'turkey-neighbourhoods';import fs from 'fs';import {createRequire} from 'module';
const {ILLER}=createRequire(import.meta.url)('../site/iller.js');
const P=(typeof places==='function'?places():places).filter(p=>p.country==='TR');
const n=s=>s.toLocaleLowerCase('tr').replace(/[çğıöşüâîû]/g,c=>({'ç':'c','ğ':'g','ı':'i','ö':'o','ş':'s','ü':'u','â':'a','î':'i','û':'u'})[c]).replace(/i̇/g,'i').replace(/[^a-z0-9]/g,'');
const M={};for(const i of ILLER)M[n(i.ad)]=i.ad;const D=T.getDistrictsOfEachCity();for(const k in D)for(const x of D[k])M[n(x)]??=x;
const out={},yok=[];for(const p of P){const a=M[n(p.name.toLowerCase())];if(!a)yok.push(p.name);out[p.key]=a||p.name.toLowerCase().replace(/(^|[ (-])([a-z])/g,(m,b,c)=>b+(c==='i'?'İ':c.toUpperCase()))}
console.log(P.length,'yer, eşleşmeyen',yok.length,yok.slice(0,80).join(', '));fs.writeFileSync('uyg/adlar.json',JSON.stringify(out));
