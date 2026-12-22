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
T0=4.4; WK=0.8; FL=0.35; HOLD=0.17; T1=T0+11*WK+FL+HOLD+0.05; END=15.9
add(thud(),0.05,0.8); add(whoosh(0.5),0.4,0.6)
add(ping(1318),1.2,0.12); add(ping(1568),2.4,0.12)
add(whoosh(0.4),T0-0.4,0.4)
for w in range(12):
    st=T0+w*WK
    add(clank(),st+0.02,0.10)                 # machine spits out "the rest"
    add(whoosh(0.35),st+0.02,0.12)
    add(thud(),st+FL,0.16)                    # £400 bag lands left
    add(ping(1568),st+FL,0.05)                # budget card blocks it on the right
    add(ping(2093 if w%2 else 2637),st+FL+HOLD+0.15,0.07)   # £250 note lands in savings
add(whoosh(0.3),T0+2*WK,0.2); add(whoosh(0.3),T0+8*WK,0.2)
add(thud(),T1,0.9); add(whoosh(0.5),T1+0.5,0.5)
for f_ in (1046,1318,1568): add(ping(f_),T1+0.55,0.14)
add(whoosh(0.6),END,0.6); add(thud(),END+0.3,0.5)
add(ping(2093),END+1.2,0.2); add(ping(2637),END+2.4,0.25)
fade=np.ones(N); fi=int(0.3*SR); fo=int(1.2*SR)
fade[:fi]=np.linspace(0,1,fi); fade[-fo:]=np.linspace(1,0,fo)
mix*=fade
mix/=np.max(np.abs(mix))*1.12
st=np.stack([mix,mix],1)
wavfile.write('zerobased.wav',SR,(st*32767).astype(np.int16))
print('ok')
