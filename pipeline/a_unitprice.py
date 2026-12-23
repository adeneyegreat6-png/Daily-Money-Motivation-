exec(open('a_low.py').read().split('# SFX')[0])
def ping(f=1760):
    n=int(0.45*SR); tt=np.arange(n)/SR
    return (np.sin(2*np.pi*f*tt)+0.6*np.sin(2*np.pi*f*1.5*tt)+0.3*np.sin(2*np.pi*f*2.01*tt))*np.exp(-tt*9)
def whoosh(d=0.6):
    n=int(d*SR); x=np.random.RandomState(3).randn(n)
    x=np.convolve(x,np.ones(40)/40,'same'); e=np.sin(np.pi*np.arange(n)/n)
    return x*e
def thud():
    n=int(0.5*SR); tt=np.arange(n)/SR
    return np.sin(2*np.pi*(60+60*np.exp(-tt*20))*tt)*np.exp(-tt*6)
def tick():
    n=int(0.08*SR); tt=np.arange(n)/SR
    return np.sin(2*np.pi*1900*tt)*np.exp(-tt*60)
def buzz():
    n=int(0.35*SR); tt=np.arange(n)/SR
    return np.sign(np.sin(2*np.pi*110*tt))*np.exp(-tt*7)*0.5
T0=3.8; WK=0.16; T1=T0+52*WK; END=15.6
add(thud(),0.05,0.8); add(whoosh(0.5),0.5,0.5); add(whoosh(0.5),1.0,0.5)
add(ping(1318),1.2,0.1)
add(whoosh(0.4),T0-0.4,0.4)
for w in range(52): add(tick(),T0+w*WK,0.05 if w%2 else 0.07)   # weekly shop coins
for w in (13,39): add(ping(1046),T0+w*WK,0.1)   # quarter markers
for k in range(1,9): add(ping(1318 if k%2 else 1175),T0+k*0.9,0.05)  # shelf tag flips
add(ping(1568),T0+26*WK,0.2); add(ping(2093),T0+26*WK+0.12,0.15)  # half-year milestone
add(buzz(),T0+36*WK,0.35)                              # big-box trap
add(ping(1760),T0+36*WK+0.2,0.12)
add(thud(),T1,0.9); add(whoosh(0.5),T1+0.3,0.5)
for f_ in (1046,1318,1568): add(ping(f_),T1+0.8,0.14)
add(ping(1760),T1+1.3,0.15)
add(whoosh(0.6),END,0.6); add(thud(),END+0.3,0.5)
add(ping(2093),END+2.4,0.25)
fade=np.ones(N); fi=int(0.3*SR); fo=int(1.2*SR)
fade[:fi]=np.linspace(0,1,fi); fade[-fo:]=np.linspace(1,0,fo)
mix*=fade
mix/=np.max(np.abs(mix))*1.12
st=np.stack([mix,mix],1)
wavfile.write('unitprice.wav',SR,(st*32767).astype(np.int16))
print('ok')
