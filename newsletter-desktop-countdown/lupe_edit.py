import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
im = Image.open('src.png').convert('RGB'); a = np.asarray(im).astype(np.float32)
H, W = a.shape[:2]
r, g, b = a[...,0], a[...,1], a[...,2]
mx, mn = a.max(-1), a.min(-1)
white = (mn > 150) & ((mx - mn) < 70)
yy, xx = np.mgrid[0:H, 0:W]
def box(x0,y0,x1,y1): return (xx>=x0)&(xx<x1)&(yy>=y0)&(yy<y1)
# text zones: big 3 + TAGE in lens, outer numbers left and right
lum = a.mean(-1)
def _bb(x,rr):
    y=x.copy()
    for _ in range(3):
        c=np.cumsum(np.pad(y,((0,0),(rr+1,rr)),mode='edge'),axis=1); y=(c[:,2*rr+1:]-c[:,:-2*rr-1])/(2*rr+1)
        c=np.cumsum(np.pad(y,((rr+1,rr),(0,0)),mode='edge'),axis=0); y=(c[2*rr+1:,:]-c[:-2*rr-1,:])/(2*rr+1)
    return y
bgl = _bb(lum, 40)
inner = box(400,250,720,662)
outer = (box(20,425,265,575) | box(1205,425,1445,575)) & (b > r + 60)
m = (white & inner) | ((lum - bgl > 18) & outer)
mi = Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(11)).filter(ImageFilter.GaussianBlur(2))
mf = np.asarray(mi).astype(np.float32)/255
hard = mf > 0.05
# normalized convolution fill
w = (~hard).astype(np.float32)
def blur(x, rad):
    # gaussian via downscale-blur-upscale on 8-bit-safe normalized data (keeps float precision via 16-bit 'I;16')
    x = x.astype(np.float32); lo, hi = float(x.min()), float(x.max()); span = max(hi-lo,1e-6)
    q = ((x-lo)/span*65535).astype(np.uint16)
    out = np.zeros_like(x)
    # separable box blur x3 using cumsum
    y = (x-lo)/span
    rr = max(1,int(rad*0.9))
    for _ in range(3):
        c = np.cumsum(np.pad(y,((0,0),(rr+1,rr)),mode='edge'),axis=1); y = (c[:,2*rr+1:]-c[:,:-2*rr-1])/(2*rr+1)
        c = np.cumsum(np.pad(y,((rr+1,rr),(0,0)),mode='edge'),axis=0); y = (c[2*rr+1:,:]-c[:-2*rr-1,:])/(2*rr+1)
    return y*span+lo
fill = np.zeros_like(a)
num = np.stack([blur((a[...,c]*w).astype(np.float32), 18) for c in range(3)], -1)
den = blur(w, 18)[...,None]
fill = num/np.maximum(den,1e-3)
# second pass larger radius where den small
num2 = np.stack([blur((a[...,c]*w).astype(np.float32), 45) for c in range(3)], -1); den2 = blur(w,45)[...,None]
fill2 = num2/np.maximum(den2,1e-3)
fill = np.where(den>0.15, fill, fill2)
out = a*(1-mf[...,None]) + fill*mf[...,None]
# slight grain to match
rng = np.random.default_rng(1); out += rng.normal(0,1.2,out.shape)*mf[...,None]
base = Image.fromarray(np.clip(out,0,255).astype(np.uint8))
base.save('clean.png')

# text layer
def font(sz, wt='ExtraBold'):
    f = ImageFont.truetype('Montserrat.ttf', sz); f.set_variation_by_name(wt); return f
txt = Image.new('L', (W,H), 0); d = ImageDraw.Draw(txt)
cx = 555
f1 = font(330); bb = d.textbbox((0,0),'1',font=f1)
d.text((cx-(bb[0]+bb[2])/2, 418-(bb[1]+bb[3])/2), '1', font=f1, fill=255)
f2 = font(96); bb = d.textbbox((0,0),'TAG',font=f2)
d.text((cx-(bb[0]+bb[2])/2, 618-(bb[1]+bb[3])/2), 'TAG', font=f2, fill=255)
# bulge warp inside lens
lcx, lcy, R = 555, 470, 300
dx, dy = xx-lcx, yy-lcy; rr = np.sqrt(dx**2+dy**2)/R
k = 0.18
scale = np.where(rr<1, 1 - k*(1-rr**2), 1.0)  # sample closer to centre -> magnify centre
sx = (lcx + dx*scale).astype(np.float32); sy = (lcy + dy*scale).astype(np.float32)
t = np.asarray(txt).astype(np.float32)
xi = np.clip(sx.round().astype(int),0,W-1); yi = np.clip(sy.round().astype(int),0,H-1)
tw = t[yi, xi]
tw = np.asarray(Image.fromarray(tw.astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.7))).astype(np.float32)/255
# outer small numbers (faded, no warp)
o = Image.new('L',(W,H),0); od = ImageDraw.Draw(o); fo = font(118,'Bold')
for s,x in (('3',95),('2',190),('0',1250)):
    bb = od.textbbox((0,0),s,font=fo); od.text((x-(bb[0]+bb[2])/2, 498-(bb[1]+bb[3])/2), s, font=fo, fill=255)
ow = np.asarray(o).astype(np.float32)/255*0.62
res = np.asarray(base).astype(np.float32)
col = np.array([255,255,255],np.float32)
# subtle glow under main text
glow = np.asarray(Image.fromarray((tw*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(14))).astype(np.float32)/255*0.25
res = res*(1-glow[...,None]) + np.array([150,175,255])*glow[...,None]
res = res*(1-tw[...,None]) + col*tw[...,None]
res = res*(1-ow[...,None]) + np.array([200,212,255])*ow[...,None]
Image.fromarray(np.clip(res,0,255).astype(np.uint8)).save('lupe-1-tag.png')
print('ok')
