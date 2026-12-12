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
def clink():
    n=int(0.25*SR); tt=np.arange(n)/SR
    return (np.sin(2*np.pi*2600*tt)+0.5*np.sin(2*np.pi*3900*tt))*np.exp(-tt*22)
def buzz():
    n=int(0.35*SR); tt=np.arange(n)/SR
    return np.sign(np.sin(2*np.pi*110*tt))*np.exp(-tt*8)*0.5
# "How to stop living paycheck to paycheck" — paycheck.html timings
T0=7.0; T1=14.0; END=15.6; MT=(T1-T0)/12
LEFT=[0]*12; AHEAD=10
add(thud(),0.05,0.8); add(whoosh(0.5),0.3,0.6)
add(whoosh(0.4),1.8,0.4); add(ping(988),2.0,0.12); add(buzz(),3.0,0.12)        # ground floor: spends it all
add(whoosh(0.4),3.4,0.4); add(clink(),3.7,0.12); add(clink(),4.2,0.18)           # 1st floor: trims £100
add(whoosh(0.4),5.0,0.4); add(whoosh(0.3),5.5,0.3); add(ping(1568),5.9,0.14)    # top floor: payday -> vault
add(whoosh(0.4),T0-0.4,0.4)
for m in range(12):
    st=T0+m*MT
    add(whoosh(0.25),st,0.12)                    # payday envelope to vault
    add(ping(2093 if m%2 else 2349),st+0.05,0.05)
    for k in range(2): add(clink(),st+0.1+k*0.2,0.05)    # trimmed £100 into jar
    if LEFT[m]==0: add(buzz(),st+0.3,0.04)
    else: add(ping(1318),st+0.3,0.05)
for f_ in (1568,2093): add(ping(f_),T0+AHEAD*MT,0.16)   # 1 MONTH AHEAD badge
add(thud(),T1,0.9); add(whoosh(0.5),T1+0.4,0.5)
for f_ in (1046,1318,1568): add(ping(f_),T1+0.5,0.14)
add(whoosh(0.6),END,0.6); add(thud(),END+0.3,0.5)
add(ping(2093),END+1.2,0.2); add(ping(2637),END+2.4,0.25)
fade=np.ones(N); fi=int(0.3*SR); fo=int(1.2*SR)
fade[:fi]=np.linspace(0,1,fi); fade[-fo:]=np.linspace(1,0,fo)
mix*=fade
mix/=np.max(np.abs(mix))*1.12
st=np.stack([mix,mix],1)
wavfile.write('paycheck.wav',SR,(st*32767).astype(np.int16))
print('ok')
