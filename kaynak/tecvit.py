# Arapça metinde sâkin nun/tenvin + (ي م ن و ل ر) olan her yeri bulur ve okunuşta birleşmenin yazıldığını sınar
import json,re,unicodedata
S=json.load(open('src/sureler.json'));top=0
K={'ي':'y','م':'m','ن':'n','و':'v','ل':'l','ر':'r'}
for s in S:
    for a,o in zip(s['ar'],s['ok']):
        t=a.replace('ٱ','ا');yer=[]
        for m in re.finditer(r'(ن[ْۡ]?|[ًٌٍٖٞٗ][اى]?) +([يمنولر])',t):
            if m.group(1)=='ن' and t[m.start()+1]!=' ':continue
            yer.append((t[max(0,m.start()-8):m.end()+8],K[m.group(2)]))
        for y,h in yer:
            top+=1;v=bool(re.search(h+r"\s?"+h,o.lower()));print('tamam' if v else 'BAK',s['ad'],'|',y,'|',h+h,'|',o)
print(top,'yer')
