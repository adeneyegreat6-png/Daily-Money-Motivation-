"""Generates prayer/bg/nightsky.mp4: a seamless 10 s loop of a starry night with a moon and hills (original, made in code)."""
import numpy as np, subprocess, os
W,H,FPS,SEC=1080,1920,30,10; N=FPS*SEC
rs=np.random.RandomState(7)
y=np.linspace(0,1,H)[:,None]
top=np.array([5,9,28.]);bot=np.array([30,40,82.])
base=(top+(bot-top)*y[...,None]**1.4)*np.ones((H,W,1))
# moon glow
mx,my=905,160;yy,xx=np.mgrid[0:H,0:W];d=np.sqrt((xx-mx)**2+(yy-my)**2)
base+=np.clip(1-d/520,0,1)[...,None]**2.2*np.array([70,72,82.])
moon=d<58;base[moon]=[250,248,236];rim=(d>=58)&(d<62);base[rim]=base[rim]*0.5+np.array([238,236,222])*0.5
# hills
def hill(amp,off,freq,ph):return (H*off+amp*np.sin(np.linspace(0,np.pi*freq,W)+ph)+amp*0.4*np.sin(np.linspace(0,np.pi*freq*2.7,W)+ph*2))
h1=hill(40,0.86,2.2,0.4);h2=hill(55,0.91,1.6,1.9)
for h,c in ((h1,[14,18,38]),(h2,[7,9,20])):
    m=yy>h[None,:];base[m]=c
stars=[(rs.randint(0,W),rs.randint(0,int(H*0.82)),rs.uniform(0.6,2.6),rs.randint(1,4),rs.uniform(0,6.28)) for _ in range(260)]
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','20','-preset','veryfast','-pix_fmt','yuv420p',os.path.join(os.path.dirname(os.path.abspath(__file__)),'bg','nightsky.mp4')],stdin=subprocess.PIPE)
for f in range(N):
    t=f/N;fr=base.copy()
    for x,yv,r,k,ph in stars:
        if yv>h1[x]-4:continue
        a=0.55+0.45*np.sin(2*np.pi*k*t+ph);ri=int(np.ceil(r))+1
        y0,y1,x0,x1=max(0,yv-ri),min(H,yv+ri+1),max(0,x-ri),min(W,x+ri+1)
        sy,sx=np.mgrid[y0:y1,x0:x1];fall=np.clip(1-np.sqrt((sx-x)**2+(sy-yv)**2)/(r+0.8),0,1)*a
        fr[y0:y1,x0:x1]=fr[y0:y1,x0:x1]*(1-fall[...,None])+255*fall[...,None]
    p.stdin.write(np.clip(fr,0,255).astype(np.uint8).tobytes())
p.stdin.close();p.wait();print('nightsky ok')
