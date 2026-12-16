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
def clank():
    n=int(0.3*SR); tt=np.arange(n)/SR
    return (np.sin(2*np.pi*420*tt)+0.7*np.sin(2*np.pi*1130*tt)+0.4*np.sin(2*np.pi*2290*tt))*np.exp(-tt*16)
T0=4.4; T1=14.2; M=116; MT=(T1-T0)/M; FL=0.32; END=15.9; FREE=T0+27*MT
add(thud(),0.05,0.8); add(whoosh(0.5),0.4,0.6)
add(ping(1318),1.2,0.12); add(ping(1568),2.4,0.12)
add(whoosh(0.4),T0-0.4,0.4)
for k in range(M):
    st=T0+k*MT
    if k%2==0: add(clank(),st+0.02,0.04)          # machine spits interest
    if k%12==0: add(ping(1175),st+0.1,0.06)       # minimum payment pop (left)
    if k<27 and k%6==0: add(ping(1760),st+0.12,0.07)  # £75 pop (right)
add(whoosh(0.3),T0+2*MT,0.2); add(whoosh(0.3),T0+60*MT,0.2)
add(thud(),FREE,0.7); 
for f_ in (1318,1568,2093): add(ping(f_),FREE+0.05,0.13)   # right: DEBT FREE
add(thud(),T1,0.9); add(whoosh(0.5),T1+0.5,0.5)
for f_ in (1046,1318,1568): add(ping(f_),T1+0.55,0.14)
add(whoosh(0.6),END,0.6); add(thud(),END+0.3,0.5)
add(ping(2093),END+1.2,0.2); add(ping(2637),END+2.4,0.25)
fade=np.ones(N); fi=int(0.3*SR); fo=int(1.2*SR)
fade[:fi]=np.linspace(0,1,fi); fade[-fo:]=np.linspace(1,0,fo)
mix*=fade
mix/=np.max(np.abs(mix))*1.12
st=np.stack([mix,mix],1)
wavfile.write('mintrap.wav',SR,(st*32767).astype(np.int16))
print('ok')
