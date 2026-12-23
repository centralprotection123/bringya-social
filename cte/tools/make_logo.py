"""Cut the official website logo out of its flat grey viewer background. No redraw, no recolour."""
import sys, numpy as np
from PIL import Image
from scipy import ndimage as nd
im=np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(float)
m=np.abs(im-230).max(2)<=3; ys=[y for y in range(im.shape[0]) if m[y,:20].all()]
im=im[min(ys)+2:max(ys)-1]; d=np.linalg.norm(230-im,axis=2)
solid=nd.minimum_filter(d,3)>60; ink=d>6
idx=nd.distance_transform_edt(~solid,return_distances=False,return_indices=True)
dist=nd.distance_transform_edt(~solid); F=im[idx[0],idx[1]].copy()
F[dist>3]=[70,70,70]                       # hairlines and tagline: dark grey ink
v=230-F; a=np.clip(((230-im)*v).sum(2)/np.maximum((v*v).sum(2),1),0,1); a[solid]=1; a[~ink]=0
F[solid]=im[solid]
o=Image.fromarray(np.dstack([F,a*255]).round().astype('uint8'),'RGBA'); o=o.crop(o.getbbox()); o.save(sys.argv[2]); print(o.size)
