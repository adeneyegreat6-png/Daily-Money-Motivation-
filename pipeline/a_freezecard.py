exec(open('a_compound.py').read().split('T0,T1,END')[0])
T0,T1,END=4.4,14.2,15.9; MD=21; WN=(T1-T0)/MD
add(thud(),0.05,0.8); add(whoosh(0.5),0.0,0.6)
for tt in (1.0,1.5,2.0): add(ping(1318),tt,0.11)            # motivated tags
for tt in (2.6,3.0,3.4): add(ping(1568),tt,0.12)            # disciplined tags
add(whoosh(0.4),4.1,0.4)
add(ping(1760),T0+0.35,0.1)                                  # "it's only £60" bubble
for k in range(MD):                                          # each month: swipe + two payments
    tt=T0+k*WN
    add(ping(330),tt+0.02,0.05)                              # swipe (low)
    add(clank(),tt+0.15,0.05); add(ping(1046+k*30),tt+0.18,0.05)   # payment plates off
add(thud(),T1+0.2,0.9); add(whoosh(0.5),T1+0.2,0.5)
for f_ in (1046,1318,1568): add(ping(f_),T1+0.3,0.14)
add(whoosh(0.6),END,0.6); add(thud(),END+0.3,0.5)
add(ping(2093),END+1.2,0.2); add(ping(2637),END+2.4,0.25)
fade=np.ones(N); fi=int(0.3*SR); fo=int(1.2*SR)
fade[:fi]=np.linspace(0,1,fi); fade[-fo:]=np.linspace(1,0,fo)
mix*=fade
mix/=np.max(np.abs(mix))*1.12
st=np.stack([mix,mix],1)
wavfile.write('freezecard.wav',SR,(st*32767).astype(np.int16))
print('ok')
