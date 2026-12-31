from PIL import Image
import numpy as np
from scipy import ndimage as nd
U='/mnt/user-data/uploads/';X0,Y0,X1,Y1=252,160,772,882
def kes(src,dst,tas):
    a=np.asarray(Image.open(U+src).convert('RGB')).astype(float);l=a.mean(2);sat=a.max(2)-a.min(2);Y,X=np.mgrid[0:1024,0:1024]
    g=(l<(190 if tas else 135))|(sat>(26 if tas else 42))
    if tas:g&=(Y<560)|(l<120)|(sat>40)
    g=nd.binary_closing(g,iterations=5) if tas else g
    L,n=nd.label(g);g=nd.binary_fill_holes(L==1+int(np.argmax(nd.sum(g,L,range(1,n+1)))));g=nd.binary_opening(g,iterations=4)
    r=np.where(g[842])[0];xl,xr=r.min(),r.max();print(dst,xl,xr);m=(xl+xr)/2;hw=(xr-xl)/2
    t=np.clip((Y-842)/35,0,1);g=np.where(Y>842,(np.abs(X-m)<hw*(1-t**2.3)**(1/2.3))&(Y<877),g)
    al=nd.gaussian_filter(g.astype(float),1.2);al=np.clip((al-.5)/.42,0,1)
    ic=nd.binary_erosion(g,iterations=3);d,ix=nd.distance_transform_edt(~ic,return_indices=True)
    c=np.where((d>0)[...,None],np.minimum(a,a[ix[0],ix[1]]+18),a)
    o=Image.fromarray(np.dstack([c,al*255]).astype('uint8')).crop((X0,Y0,X1,Y1));o.save('temalar/'+dst,quality=92,method=6)
kes('b422b7f1-image.png','yuzuk.webp',0);kes('ddd1e267-image.png','yuzukb.webp',1)
