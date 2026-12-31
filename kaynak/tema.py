from PIL import Image
import numpy as np,cv2
U='/mnt/user-data/uploads/';F={6:'2ec343d9',7:'b0c6fd94',8:'5e34425b',9:'3b0be5bb',10:'a775dc0b'};A={}
for n,f in F.items():A[n]=np.asarray(Image.open(U+f+'-image.png').convert('RGB'))
a=A[7].copy();m=np.zeros(a.shape[:2],'uint8');m[384:462,836:914]=255
# avludaki yanlış kutu: yandaki zemin dokusuyla kapatılır
src=a[384:462,926:1004].copy()
yama=cv2.resize(a[384:462,986:1046],(78,78));g=cv2.GaussianBlur(cv2.erode(m,np.ones((9,9))),(0,0),4)[...,None]/255.;b=a.astype(float);b[384:462,836:914]=yama*g[384:462,836:914]+b[384:462,836:914]*(1-g[384:462,836:914]);
yan=cv2.inpaint(a[...,::-1].copy(),m,5,cv2.INPAINT_TELEA)[...,::-1];kn=(m>0)[...,None];b=np.where(kn,b*g+yan*(1-g),a).astype('uint8');A[7]=b
def gece(a,k=1.):
    f=a.astype(float)/255;l=f@[.3,.59,.11];s=f.max(2)-f.min(2);Y=np.linspace(0,1,f.shape[0])[:,None]
    sicak=np.clip((f[...,0]-f[...,2]-.33)/.3,0,1)*np.clip((l-.35)/.3,0,1)*(Y>.12)
    n=(l**1.55)[...,None]*np.array([.36,.50,.86])+f*np.array([.07,.10,.17])
    isik=f*np.array([.95,.78,.5])*.72
    yes=np.clip((f[...,1]-np.maximum(f[...,0],f[...,2])-.03)/.12,0,1)[...,None];n=n*(1-yes*.6)+f*np.array([.35,.85,.55])*yes*.6
    o=n*(1-sicak[...,None]*.75)+isik*sicak[...,None]*.75
    # gökyüzü yukarı doğru kararır
    o*=(.62+.38*np.clip(Y/.38,0,1))[...,None]
    return (np.clip(o,0,1)*255).astype('uint8')
A[8]=gece(A[8]);A[11]=gece(A[7]);A[12]=gece(A[10])
for n,a in A.items():
    i=Image.fromarray(a);i.save(f'temalar/{n}.jpg',quality=86);w=i.resize((1090,467),3);dx={6:45,7:20}.get(n,45);w=np.asarray(w.crop((dx,0,dx+1000,467))).astype(float);k_=np.clip((np.linspace(0,1,467)-.36)/.3,0,1)[:,None,None]*.86;w=Image.fromarray((w*(1-k_)+np.array([5,9,24])*k_).astype('uint8'));w.save(f'temalar/w{n}.jpg',quality=84)
I=Image.new('RGB',(1493,1290));k=0
for n in [7,8,11,12]:I.paste(Image.open(f'temalar/{n}.jpg').resize((746,320)),((k%2)*747,(k//2)*321));k+=1
I.crop((0,0,1493,642)).save('uyg/t.png')
from fontTools.ttLib import TTFont
f=TTFont('node_modules/@fontsource/amiri-quran/files/amiri-quran-arabic-400-normal.woff2');c=f.getBestCmap()
print({hex(x):x in c for x in [0x656,0x6cc,0x653,0x670,0x6d6,0x6da,0x615,0x6d9,0x6db,0x8de,0x640,0x6ea,0x8d5,0x6d8,0x627]})
