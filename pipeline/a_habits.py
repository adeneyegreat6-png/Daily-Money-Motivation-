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
T0,T1,END=4.4,14.2,15.9; WK=(T1-T0)/52
add(thud(),0.05,0.8); add(whoosh(0.5),0.0,0.6)
for tt in (1.0,1.5,2.0): add(ping(1318),tt,0.11)
for tt in (2.6,3.0,3.4): add(ping(1568),tt,0.12)
add(whoosh(0.4),4.1,0.4)
for w in range(52):   # disciplined coin tick every week; motivated clank in January, bag rustle after
    st=T0+w*WK
    add(ping(2350),st+WK*0.5,0.04)
    if w<4: add(clank(),st+WK*0.1,0.07)
    elif w%2==0: add(whoosh(0.12),st+WK*0.1,0.05)
add(whoosh(0.3),T0+11*WK,0.25)                   # 'Just one coffee.' bubble
for w0 in (5,19,27): add(thud(),T0+w0*WK,0.45); add(clank(),T0+w0*WK+0.05,0.12)   # LEAK pops
for m in (1,2,3,5,6):
    add(ping(1760+(m%4)*110),T0+m*8*WK+0.05,0.14)
add(thud(),T1+0.2,0.9); add(whoosh(0.5),T1+0.2,0.5)
for f_ in (1046,1318,1568): add(ping(f_),T1+0.3,0.14)
add(whoosh(0.6),END,0.6); add(thud(),END+0.3,0.5)
add(ping(2093),END+1.2,0.2); add(ping(2637),END+2.4,0.25)
fade=np.ones(N); fi=int(0.3*SR); fo=int(1.2*SR)
fade[:fi]=np.linspace(0,1,fi); fade[-fo:]=np.linspace(1,0,fo)
mix*=fade
mix/=np.max(np.abs(mix))*1.12
st=np.stack([mix,mix],1)
wavfile.write('habits.wav',SR,(st*32767).astype(np.int16))
print('ok')
