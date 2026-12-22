import sys, numpy as np
from PIL import Image
im=np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(float)
bg=np.median(im[240:300,140:200].reshape(-1,3),axis=0); print('bg',bg)
m=np.abs(im-bg).max(2)<12
ys,xs=np.where(m); y0,y1,x0,x1=ys.min(),ys.max(),xs.min(),xs.max(); print(x0,y0,x1,y1)
c=im[y0:y1+1,x0:x1+1]
navy=np.array([60,57,95.]);blue=np.array([72,155,212.])
# exact ink colours
f=c.reshape(-1,3)
navy=np.median(f[np.abs(f-navy).max(1)<20],axis=0); blue=np.median(f[np.abs(f-blue).max(1)<20],axis=0); print('navy',navy,'blue',blue)
# pixel = a*ink+(1-a)*bg for navy, blue or white ink: choose best fit, recomposite on alpha
best=np.full(c.shape[:2],1e9); A=np.ones(c.shape[:2]); C=c.copy()
for ink in (navy,blue,np.array([255.,255,255])):
    d=ink-bg; a=np.clip(((c-bg)@d)/(d@d),0,1); e=np.abs(c-(a[...,None]*ink+(1-a[...,None])*bg)).sum(2)
    k=e<best; best[k]=e[k]; A[k]=a[k]; C[k]=ink
bad=best>30   # blends between two inks stay opaque
A[bad]=1; C[bad]=c[bad]; A[A<.06]=0
out=np.dstack([C,A*255]).round().astype('uint8')
Image.fromarray(out,'RGBA').save(sys.argv[2])
w=Image.new('RGBA',(out.shape[1],out.shape[0]),'white'); w.alpha_composite(Image.fromarray(out,'RGBA')); w.convert('RGB').save('/tmp/logo_check.png'); print(out.shape)
