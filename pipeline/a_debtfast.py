exec(open('a_compound.py').read().split('T0,T1,END')[0])
TR=[1.4,2.5,3.6]; TTOT=4.8; T0=6.0; T1=14.4; MS=(T1-T0)/42; TF=T0+25*MS; END=15.8
add(thud(),0.05,0.8); add(whoosh(0.5),0.0,0.6); add(ping(1175),0.35,0.1)
for i,tr in enumerate(TR):                                   # chips appear on both sides
    add(ping(587-i*30),tr,0.1); add(clank(),tr+0.05,0.04); add(ping(1245+i*120),tr+0.1,0.09)
add(ping(392),TTOT,0.12); add(ping(1568),TTOT+0.15,0.1)      # 42 vs 25 months
add(whoosh(0.4),T0-0.4,0.4)
for m in range(1,43):                                        # monthly payment ticks
    add(clank(),T0+m*MS,0.012 if m%3 else 0.025)
for k in range(1,4):                                         # year markers
    tt=T0+12*k*MS
    add(ping(330),tt,0.06); add(ping(988+k*90),tt+0.06,0.08)
add(whoosh(0.5),TF-0.1,0.5); add(thud(),TF+0.1,0.8)         # card snaps: debt-free at 25
for f_ in (1046,1318,1568,2093): add(ping(f_),TF+0.2,0.11)
for m in range(26,43,3): add(ping(1175+(m-26)*30),T0+m*MS,0.05)   # savings grow
add(thud(),T1,0.6); add(ping(784),T1+0.05,0.1); add(ping(2093),T1+0.2,0.13)
add(whoosh(0.6),END,0.6); add(thud(),END+0.3,0.5)
for f_ in (1046,1318,1568): add(ping(f_),END+0.6,0.1)
add(ping(1760),END+1.0,0.12)
add(ping(2093),END+1.4,0.2); add(ping(2637),END+2.4,0.25)
fade=np.ones(N); fi=int(0.3*SR); fo=int(1.2*SR)
fade[:fi]=np.linspace(0,1,fi); fade[-fo:]=np.linspace(1,0,fo)
mix*=fade
mix/=np.max(np.abs(mix))*1.12
st=np.stack([mix,mix],1)
wavfile.write('debtfast.wav',SR,(st*32767).astype(np.int16))
print('ok')
