// Vakitler: Diyanet'in ilçe tablosu. Hepsi telefonda hesaplanır, internet gerekmez.
import {nearestPlace,timesFor,places} from 'mihrab-methods/diyanet';
import AD from './adlar.json';
import SINIR from './sinir.json';
export const V=[['fajr','İmsak'],['sunrise','Güneş'],['dhuhr','Öğle'],['asr','İkindi'],['maghrib','Akşam'],['isha','Yatsı']];
const TUM=typeof places==='function'?places():places;
export const ad=p=>AD[p.key]||p.name.toLowerCase().replace(/(^|[ (-])(\p{L})/gu,(m,a,b)=>a+b.toUpperCase());
export const TR=TUM.filter(p=>p.country==='TR').sort((a,b)=>ad(a).localeCompare(ad(b),'tr'));
// Konum hangi ilçenin gerçek sınırı içindeyse o ilçe; sınır dışında (deniz, yurt dışı) en yakın yer
export function ilce(S,la,lo){const X=lo*1e3,Y=la*1e3;for(const k in S){let ic=false;for(const s of S[k]){let i=0,x=0,y=0,p=null,b=null;const sy=()=>{let v=0,h=0,c;do{c=s.charCodeAt(i++)-63;v|=(c&31)<<h;h+=5}while(c>=32);return v&1?~(v>>1):v>>1},kes=(a,b)=>{if((a[1]>Y)!==(b[1]>Y)&&X<(b[0]-a[0])*(Y-a[1])/(b[1]-a[1])+a[0])ic=!ic};while(i<s.length){y+=sy();x+=sy();const n=[x,y];p?kes(p,n):b=n;p=n}if(b)kes(p,b)}if(ic)return k}return null}
export const bul=(la,lo)=>{const k=ilce(SINIR,la,lo);return k?yer(k):nearestPlace('diyanet',la,lo)?.place};
export const yer=k=>TUM.find(p=>p.key===k);
export function tarih(p,n=0){const [y,a,g]=new Date().toLocaleDateString('en-CA',{timeZone:p.tz}).split('-').map(Number),d=new Date(Date.UTC(y,a-1,g+n));return{year:d.getUTCFullYear(),month:d.getUTCMonth()+1,day:d.getUTCDate()}}
export const gun=(p,n=0)=>timesFor(p,tarih(p,n)).times;
