# Diyanet Kur'an portalındaki (kuran.diyanet.gov.tr) yazıyı uygulamaya koyar; okunuşları Diyanet Namaz İlmihali yazımına uydurur
import json,re,unicodedata as u
D={}
for l in open('kaynak/diyanet.txt',encoding='utf8'):
    k,t=l.strip().split('|',1);D[k]=[re.sub('[\u08d0-\u08ff\u0640\u06d6-\u06dc\u0615]','',a).strip() for a in re.split('﴿[٠-٩]+﴾',t) if a.strip()]
J=json.load(open('src/sureler.json',encoding='utf8'))
AD={'Fâtiha':'1','Kadir':'97','Asr':'103','Fîl':'105','Kureyş':'106','Mâûn':'107','Kevser':'108','Kâfirûn':'109','Nasr':'110','Tebbet':'111','İhlâs':'112','Felak':'113','Nâs':'114','Âyetü’l-Kürsî':'2-255','Rabbenâ Âtinâ':'2-201','Rabbenağfirlî':'14-41'}
def is_(s):
    s=s.replace('ی','ي').replace('ى','ي').replace('ؤ','و').replace('ئ','ي')
    s=''.join(c for c in s if u.category(c)[0]=='L' and c not in 'اأإآٱءۥۦـ');return s.replace('ي','').replace('و','')
OK=[('nesteîn.','neste’în.'),(' feale ',' fe’ale '),('Fe cealehüm','Fe ce’alehüm'),('Li îlâfi kureyş','Li îlâfi kurayş'),('at’amehüm','et’amehüm'),('cûiv','cû’iv'),('Eraeytellezî','Era’eytellezî'),('taâmil','ta’âmil'),('yemneûnel mâûn','yemne’ûnel mâ’ûn'),('raeytennâse','ra’eytennâse'),('Kul eûzü','Kul e’ûzü'),('matleil','matle’il'),('Semiallâhü','Semi’allâhü'),('Ve teâlâ','Ve te’âlâ'),('ğayrük','ğayruk'),('nesteînüke','neste’înüke'),('nestağfirüke','nestağfiruke'),('nahleu','nahle’u'),('yeşfeu','yeşfe’u'),('Vesia','Vesi’a'),('yeûdühû','ye’ûdühû')]
say={a:0 for a,_ in OK}
for s in J:
    k=AD.get(s['ad'].replace(' Suresi',''))
    if k:
        y=D[k];assert len(y)==len(s['ar']),s['ad']
        for a,b in zip(s['ar'],y):
            if is_(a)!=is_(b):print('FARK',s['ad'],is_(a),is_(b))
        s['ar']=y
    for i,t in enumerate(s['ok']):
        for a,b in OK:
            if a in t:say[a]+=t.count(a);t=t.replace(a,b)
        s['ok'][i]=t
print('bulunmayan',[a for a in say if not say[a]],'| sure',sum(1 for s in J if AD.get(s['ad'].replace(' Suresi',''))))
json.dump(J,open('src/sureler.json','w',encoding='utf8'),ensure_ascii=False)
