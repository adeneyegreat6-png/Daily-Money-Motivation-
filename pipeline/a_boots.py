exec(open('a_compound.py').read().split('T0,T1,END')[0])
T0,T1,END=4.4,14.2,15.9; WN=(T1-T0)/6
add(thud(),0.05,0.8); add(whoosh(0.5),0.0,0.6)
for tt in (1.0,1.5,2.0): add(ping(1318),tt,0.11)            # cheap tags
for tt in (2.6,3.0,3.4): add(ping(1568),tt,0.12)            # good tags
add(whoosh(0.4),4.1,0.4)
add(clank(),T0+0.05,0.07); add(ping(988),T0+0.1,0.08)       # winter 1 purchases
add(ping(1760),T0+0.3,0.1)                                   # "saved £80" bubble
for k in range(1,6):                                         # winters 2..6: new cheap pair + polish
    tt=T0+k*WN
    add(clank(),tt,0.07); add(ping(330),tt+0.03,0.06); add(ping(1175+k*80),tt+0.25,0.07)
add(thud(),T0+3*WN+0.1,0.7); add(ping(2093),T0+3*WN+0.15,0.15)   # winter 4 crossover
add(thud(),T1+0.2,0.9); add(whoosh(0.5),T1+0.2,0.5)
for f_ in (1046,1318,1568): add(ping(f_),T1+0.3,0.14)
add(whoosh(0.6),END,0.6); add(thud(),END+0.3,0.5)
add(ping(2093),END+1.2,0.2); add(ping(2637),END+2.4,0.25)
fade=np.ones(N); fi=int(0.3*SR); fo=int(1.2*SR)
fade[:fi]=np.linspace(0,1,fi); fade[-fo:]=np.linspace(1,0,fo)
mix*=fade
mix/=np.max(np.abs(mix))*1.12
st=np.stack([mix,mix],1)
wavfile.write('boots.wav',SR,(st*32767).astype(np.int16))
print('ok')
