import {nearestPlace,timesFor} from 'mihrab-methods/diyanet';
const veri=`01-01 06:50 08:22 13:12 15:32 17:53 19:19
01-15 06:50 08:20 13:18 15:44 18:06 19:31
02-10 06:33 07:59 13:23 16:11 18:38 19:59
03-10 05:54 07:18 13:20 16:34 19:11 20:30
04-10 04:57 06:27 13:11 16:50 19:44 21:08
05-10 04:02 05:45 13:06 16:59 20:16 21:52
06-10 03:26 05:25 13:08 17:08 20:42 22:32
07-10 03:37 05:34 13:14 17:13 20:45 22:33
08-10 04:21 06:01 13:15 17:06 20:18 21:51
09-10 05:04 06:32 13:06 16:41 19:31 20:53
10-10 05:38 07:03 12:56 16:06 18:40 19:59
11-10 06:11 07:38 12:53 15:33 17:58 19:20
12-10 06:39 08:10 13:02 15:22 17:43 19:09`.split('\n');
const r=nearestPlace('diyanet',41.0082,28.9784);console.log(JSON.stringify(r).slice(0,900));
const A=['fajr','sunrise','dhuhr','asr','maghrib','isha'];let f=0,n=0;
const bak=(p,d,v)=>{const t=timesFor(p,d);const b=A.map(k=>t.times[k].printed);v.split(' ').forEach((x,i)=>{n++;if(x!==b[i]){f++;console.log('FARK',d,A[i],b[i],x)}});return t};
let s;for(const l of veri)s=bak(r.place,'2027-'+l.slice(0,5),l.slice(6));console.log(s.status,s.certifiedUntil);
const ar=nearestPlace('diyanet',41.1105,42.7022).place;bak(ar,'2026-12-31','05:55 07:27 12:16 14:35 16:56 18:23');bak(ar,'2026-05-10','03:06 04:50 12:11 16:05 19:22 20:58');bak(ar,'2026-12-25','05:53 07:26 12:14 14:32 16:52 18:19');
console.log(n,'saat',f,'fark');for(const [x,a,b] of [['Kurtköy',40.91,29.3],['Büyükçekmece',41.02,28.58],['Şile',41.17,29.61]]){const q=nearestPlace('diyanet',a,b);console.log(x,q.place.name??JSON.stringify(q.place).slice(0,200),timesFor(q.place,'2026-12-31').times.dhuhr.printed)}
