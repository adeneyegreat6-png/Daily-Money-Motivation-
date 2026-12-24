exec(open('a_low.py').read().split('# SFX')[0])
def ping(f=1760):
    n=int(0.45*SR); tt=np.arange(n)/SR
    return (np.sin(2*np.pi*f*tt)+0.6*np.sin(2*np.pi*f*1.5*tt)+0.3*np.sin(2*np.pi*f*2.01*tt))*np.exp(-tt*9)
def whoosh(d=0.6):
    n=int(d*SR); x=np.random.RandomState(5).randn(n)
    x=np.convolve(x,np.ones(40)/40,'same'); e=np.sin(np.pi*np.arange(n)/n)
    return x*e
def thud():
    n=int(0.5*SR); tt=np.arange(n)/SR
    return np.sin(2*np.pi*(60+60*np.exp(-tt*20))*tt)*np.exp(-tt*6)
def tick():
    n=int(0.08*SR); tt=np.arange(n)/SR
    return np.sin(2*np.pi*1900*tt)*np.exp(-tt*60)
T0=7.0; MT=7.0/12; T1=14.0; END=15.6
add(thud(),0.05,0.8); add(whoosh(0.5),0.5,0.5)
for ti in (1.8,3.4,5.0): add(whoosh(0.4),ti,0.45); add(ping(1318),ti+0.25,0.09)   # each floor introduced
add(whoosh(0.4),T0-0.4,0.4)
for m in range(12): add(tick(),T0+m*MT,0.08); add(ping(1760 if m%2 else 1568),T0+(m+1)*MT-0.2,0.07)  # one item sold each month
for m in (6,12):                                                                  # half-way £545, full year £820
    tm=T0+m*MT-0.05; add(ping(1568),tm,0.18); add(ping(2093),tm+0.12,0.14)
add(thud(),T1,0.9); add(whoosh(0.5),T1+0.3,0.5)
for f_ in (1046,1318,1568): add(ping(f_),T1+0.8,0.14)
add(whoosh(0.6),END,0.6); add(thud(),END+0.3,0.5)
add(ping(2093),END+2.4,0.25)                                                      # Follow -> Following
fade=np.ones(N); fi=int(0.3*SR); fo=int(1.2*SR)
fade[:fi]=np.linspace(0,1,fi); fade[-fo:]=np.linspace(1,0,fo)
mix*=fade
mix/=np.max(np.abs(mix))*1.12
st=np.stack([mix,mix],1)
wavfile.write('declutter.wav',SR,(st*32767).astype(np.int16))
print('ok')
