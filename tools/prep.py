from PIL import Image
import numpy as np
U='/mnt/user-data/uploads/'
BG={'shop':'3ecd0636','helpdesk':'b71da20d','title':'4a7ba040','pits':'9f2023a6','room':'66b0c5b3','hall':'336517bb','dungeon':'5490cc5b'}
SP={'hero':('a1551eac',136),'torque':('56e421db',158),'observa':('0224fddb',128),'interrupta':('6319058c',150),
    'gifts':('18d11cb8',152),'braxton':('9c4dbdc1',146),'kevin':('2c2deb6b',136),'madison':('40041d14',130),
    'jordan':('ff8d6832',134),'boss':('0b011e4c',150),'chad':('cdd342a2',150)}
for k,f in BG.items():
    im=Image.open(U+f+'-image.png').convert('RGB')
    print(k,im.size)
    im=im.resize((320,240),Image.LANCZOS)
    im.paste(im.crop((276,212,296,236)),(298,212))
    im.quantize(256,dither=Image.NONE).save(f'assets/bg_{k}.png',optimize=True)
for k,(f,th) in SP.items():
    h=np.asarray(Image.open(U+f+'-image.png').convert('RGB')).astype(int)
    r,g,b=h[...,0],h[...,1],h[...,2]
    mag=((r>140)&(b>140)&(g<120))|((r-g>60)&(b-g>60)&(abs(r-b)<70))
    H,W=mag.shape; mag[int(H*.9):,int(W*.85):]=True
    ys,xs=np.where(~mag)
    rgba=np.dstack([h,(~mag)*255]).astype(np.uint8)[ys.min():ys.max()+1,xs.min():xs.max()+1]
    sp=Image.fromarray(rgba,'RGBA'); tw=round(sp.width*th/sp.height)
    sp=sp.resize((tw,th),Image.NEAREST)
    a=np.asarray(sp).copy(); rr,gg,bb=a[...,0].astype(int),a[...,1].astype(int),a[...,2].astype(int)
    fr=(rr-gg>60)&(bb-gg>60)&(abs(rr-bb)<70); a[fr,3]=0
    Image.fromarray(a).save(f'assets/{k}.png',optimize=True); print(k,tw,th)
