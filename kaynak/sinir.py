# İlçe sınırları (geoBoundaries TUR ADM2, CC BY) -> Diyanet yer kodu; ortak kenarlar birlikte sadeleştirilir
import json,subprocess,math,sys
from shapely.geometry import shape,Point
from shapely import coverage_simplify,make_valid
from shapely.ops import unary_union
F=json.load(open('/home/claude/sinir/a.json',encoding='utf8'))['features']
js=subprocess.run(['node','-e',"import('/tmp/v.mjs').then(({TR,ad})=>import('/home/claude/namaz/node_modules/turkey-neighbourhoods/'+JSON.parse(require('fs').readFileSync('node_modules/turkey-neighbourhoods/package.json')).main.replace('./','')).then(m=>{const c=(m.default?.getCities?m.default:m);const L=[];for(const x of c.getCities())for(const d of c.getDistrictsByCityCode(x.code))L.push([x.name,d]);console.log(JSON.stringify([TR.map(p=>[p.key,ad(p),p.lat,p.lon]),L]))}))"],capture_output=True,text=True)
if js.returncode or not js.stdout:sys.exit(js.stderr[-800:])
TR,ILC=json.loads(js.stdout)
def n(s):
    s=s.replace('İ','i').replace('I','ı').lower()
    for a,b in zip('çğıöşüâîû','cgiosuaiu'):s=s.replace(a,b)
    return ''.join(c for c in s if c.isalnum())
km=lambda a,b,c,d:111*math.hypot(a-c,(b-d)*math.cos(math.radians(a)))
G=[make_valid(shape(f['geometry'])) for f in F];AD=[f['properties']['shapeName'] for f in F]
G=[unary_union([p for p in (g.geoms if hasattr(g,'geoms') else [g]) if p.geom_type in('Polygon','MultiPolygon')]) for g in G]
Tn={}
for t in TR:Tn.setdefault(n(t[1]),[]).append(t)
IL={}
for c,d in ILC:IL.setdefault(n(d),set()).add(c)
MER={c:min(Tn[n(c)],key=lambda t:0) for c in {c for c,_ in ILC} if n(c) in Tn}
print('il merkezi',len(MER),'eksik',{c for c,_ in ILC}-set(MER))
key=[];yok=[];kon=0
for g,a in zip(G,AD):
    c=g.representative_point();y,x=c.y,c.x
    T=[t for t in Tn.get(n(a),[]) if g.buffer(.12).contains(Point(t[3],t[2]))]
    if not T:# merkezi haritada kaymış yerler: ad aynı, il aynı
        o={'Arsuz':'Arsuz','Aziziye':'Aziziye','Beylikdüzü':'Beylikdüzü','Kartepe':'Kartepe'}.get(a) or ('Karadeniz Ereğli' if a=='Ereğli' and x<32 and y>41 else None);T=[t for t in TR if t[1]==o]
    if T:key.append(T[0]);kon+=1;continue
    ic=[t for t in TR if g.contains(Point(t[3],t[2]))]
    il=[MER[c] for c in IL.get(n(a),[]) if c in MER]
    if not il:
        il=[MER[k] for k in MER if n(k) in n(a)]
    if len(ic)==1:key.append(ic[0]);yok.append((a,'içindeki',ic[0][1]));continue
    t=min(il or MER.values(),key=lambda t:km(y,x,t[2],t[3]));key.append(t);yok.append((a,'il',t[1],round(km(y,x,t[2],t[3]))))
print('sınır',len(F),'ad ile',kon,'kalan',len(yok));print(yok)
kul={t[0] for t in key};print('sınıra bağlanmayan Diyanet yerleri',[t[1] for t in TR if t[0] not in kul])
S=coverage_simplify(G,.006)
def enc(v):
    v=~(v<<1) if v<0 else v<<1;s=''
    while v>=32:s+=chr((32|(v&31))+63);v>>=5
    return s+chr(v+63)
O={}
for g,t in zip(S,key):
    for p in (g.geoms if hasattr(g,'geoms') else [g]):
        if p.geom_type!='Polygon' or p.area<2e-6:continue
        for r in [p.exterior,*p.interiors]:
            px=py=0;s=''
            for x,y in list(r.coords)[:-1]:
                X,Y=round(x*1e3),round(y*1e3);s+=enc(Y-py)+enc(X-px);px,py=X,Y
            O.setdefault(t[0],[]).append(s)
json.dump(O,open('src/sinir.json','w'),separators=(',',':'),ensure_ascii=False)
json.dump({'kontrol':[[t[0],a,g.representative_point().y,g.representative_point().x] for g,t,a in zip(G,key,AD)]},open('/home/claude/sinir/k.json','w'))
