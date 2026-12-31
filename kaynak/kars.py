import json,re,unicodedata
S={s['ad']:s for s in json.load(open('../src/sureler.json'))}
AD={1:'Fâtiha Suresi',97:'Kadir Suresi',103:'Asr Suresi',105:'Fîl Suresi',106:'Kureyş Suresi',107:'Mâûn Suresi',108:'Kevser Suresi',109:'Kâfirûn Suresi',110:'Nasr Suresi',111:'Tebbet Suresi',112:'İhlâs Suresi',113:'Felak Suresi',114:'Nâs Suresi'}
def al(e,s):
    d=json.load(open(f'{e}_{s}.json'));return [v['text'] for v in d['chapter']] if isinstance(d.get('chapter'),list) else [d['text']]
def iskelet(t):
    t=t.replace('ی','ي').replace('ک','ك').replace(' ٰ','')
    return ''.join(c for c in unicodedata.normalize('NFD',t.replace('ٱ','ا')) if 'ء'<=c<='ي' and c!='ـ')
def _e(t):# harf iskeleti
    t=t.replace('ٱ','ا').replace('ـٰ','');return ''.join(c for c in unicodedata.normalize('NFD',t) if 'ء'<=c<='ي' and c!='ـ')
def hareke(t):
    M={'ۡ':'ْ','ٞ':'ٌ','ٗ':'ً','ٖ':'ٍ','ۢ':'','ۥ':'','ۦ':'','ۖ':'','ۗ':'','ۚ':'','ۛ':'','ۜ':'','ۘ':'','ۙ':'','ࣰ':'ً','ࣱ':'ٌ','ࣲ':'ٍ','ٰ':'','ٓ':'','ٔ':'','ٕ':'','ـ':'','ۤ':'','۟':''}
    t=''.join(M.get(c,c) for c in unicodedata.normalize('NFD',t));return ''.join(sorted(c for c in t if 'ً'<=c<='ّ')),iskelet(t)
print('== ARAPÇA: bizim metin / diğer kaynaklar')
for n,a in [*AD.items(),('2-201','Rabbenâ Âtinâ'),('14-41','Rabbenağfirlî'),('2-255','Âyetü’l-Kürsî')]:
    b=S[a]['ar']
    for e in ['ara-quranuthmanihaf','ara-quranacademy']:
        k=al(e,n)
        if n=='2-201':k=[' '.join(k[0].split()[3:])]
        f=[]
        for i,(x,y) in enumerate(zip(b,k)):
            if hareke(x)!=hareke(y):f.append((i+1,x,y))
        print(n,a,e,'ayet',len(b),len(k),'FARK' if f or len(b)!=len(k) else 'aynı');[print('   ',*z,sep=' | ') for z in f]
print('\n== OKUNUŞ (biz / latinalphabet)')
for n,a in [*AD.items(),('2-201','Rabbenâ Âtinâ'),('14-41','Rabbenağfirlî'),('2-255','Âyetü’l-Kürsî')]:
    print('#',a)
    for x,y in zip(S[a]['ok'],al('tur-latinalphabet',n)):print('  B:',x);print('  K:',y)
