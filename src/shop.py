import cv2,numpy as np
from PIL import Image,ImageEnhance,ImageFilter
im=cv2.imread('/mnt/user-data/uploads/7a164138-image.jpg')
src=np.float32([[75,62],[1845,-23],[1845,1493],[100,1310]]);W,H=1770,1330
dst=np.float32([[0,0],[W,0],[W,H],[0,H]])+np.float32([60,40])
M=cv2.getPerspectiveTransform(src,dst)
o=cv2.warpPerspective(im,M,(2050,1420),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE).astype(float);L=o.copy()
rng=np.random.default_rng(1)
# lift the flare haze off the dark panel
R=(slice(64,239),slice(620,1160));P=o[R];g=P.min(-1).astype('float32');lo=cv2.erode(g,np.ones((25,25)));lo=cv2.GaussianBlur(lo,(0,0),14);base=float(np.median(L[100:230,370:440].min(-1)));hz=np.clip(lo-base,0,90)[...,None]
o[R]=np.clip((P-hz)*(255/(255-hz)),0,255)
# panel: smooth colour from its clean left half, mirrored (sign is symmetrical about x=761)
x0,x1,y0,y1=953,1161,65,166
mir=L[y0:y1,2*761-x1:2*761-x0][:,::-1].copy()          # clean left side incl. wrench
tgt=L[168:172,x0:960].mean((0,1));gain=np.linspace(1,1,1)
bg=mir.copy()
a=np.ones((y1-y0,x1-x0));a[:,:8]=np.linspace(0,1,8);a[-8:,:]*=np.linspace(1,0,8)[:,None];a=a[...,None]
# keep the end of the word "Mostafa" (ends ~x=945) untouched
o[y0:y1,x0:x1]=o[y0:y1,x0:x1]*(1-a)+bg*a
# orange frame: top strip and right strip
top=np.median(L[46:60,700:900],axis=(0,1));right=np.median(L[215:300,1166:1180],axis=(0,1))
def fill(xa,xb,ya,yb,c0,c1,f=6):
    n=rng.normal(0,2.2,(yb-ya,xb-xa,1));t=np.linspace(0,1,xb-xa)[None,:,None];new=c0*(1-t)+c1*t+n
    m=np.zeros((yb-ya,xb-xa));m[:, :]=1;m[:,:40]*=np.linspace(0,1,40);m[-f:]*=np.linspace(1,0,f)[:,None];m[:3]*=np.linspace(.3,1,3)[:,None];o[ya:yb,xa:xb]=o[ya:yb,xa:xb]*(1-m[...,None])+new*m[...,None]
fill(900,1183,41,64,top,right,2)
n=rng.normal(0,2.2,(180,22,1));t=np.ones((180,1,1));t[-60:]=np.linspace(1,0,60)[:,None,None];o[62:242,1161:1183]=o[62:242,1161:1183]*(1-t)+(right+n)*t
o=np.clip(o,0,255).astype('uint8')[18:1372,22:1982]
a=np.array(Image.fromarray(o[...,::-1])).astype(float)/255
a=np.where(a>.8,.8+(a-.8)*.6,a);a=a**1.06
h,wd=a.shape[:2];y,x=np.mgrid[0:h,0:wd];v=1-.38*np.clip((x-1790)/170,0,1)-.3*np.clip((y-1290)/64,0,1)-.5*np.clip((26-y)/26,0,1);a*=v[...,None]
p=Image.fromarray((np.clip(a,0,1)*255).astype('uint8'));p=ImageEnhance.Contrast(p).enhance(1.07);p=ImageEnhance.Color(p).enhance(1.04).filter(ImageFilter.UnsharpMask(1.6,60,3))
p.thumbnail((1700,1700),Image.LANCZOS);p.save('dist/shop.jpg',quality=86,optimize=True);p.crop((240,0,1120,280)).save('/home/claude/c.jpg')
