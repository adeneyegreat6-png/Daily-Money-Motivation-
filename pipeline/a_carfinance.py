exec(open('a_compound.py').read().split('T0,T1,END')[0])
TR=[1.4,2.5,3.6]; TTOT=4.8; T0=6.0; T1=14.4; MS=(T1-T0)/48; TB=T0+40*MS; END=15.8
add(thud(),0.05,0.8); add(whoosh(0.5),0.0,0.6); add(ping(1318),0.35,0.1)
for i,tr in enumerate(TR):                                   # chips appear on both sides
    add(ping(523-i*25),tr,0.1); add(clank(),tr+0.05,0.04); add(ping(1318+i*110),tr+0.1,0.09)
add(ping(392),TTOT,0.12); add(ping(1760),TTOT+0.12,0.1)      # totals
add(whoosh(0.4),T0-0.4,0.4)
for k in range(1,5):                                         # each year of payments
    tt=T0+12*k*MS
    add(clank(),tt,0.06); add(ping(330),tt+0.03,0.05); add(ping(1175+k*90),tt+0.06,0.08)
add(whoosh(0.5),TB-0.1,0.5); add(thud(),TB+0.15,0.7)        # bought in cash
for f_ in (1046,1318,1568,2093): add(ping(f_),TB+0.2,0.11)
add(thud(),T1,0.6); add(ping(2093),T1+0.05,0.15)
add(whoosh(0.6),END,0.6); add(thud(),END+0.3,0.5)
for f_ in (1046,1318,1568): add(ping(f_),END+0.6,0.1)
add(ping(1760),END+1.0,0.12)
add(ping(2093),END+1.4,0.2); add(ping(2637),END+2.4,0.25)
fade=np.ones(N); fi=int(0.3*SR); fo=int(1.2*SR)
fade[:fi]=np.linspace(0,1,fi); fade[-fo:]=np.linspace(1,0,fo)
mix*=fade
mix/=np.max(np.abs(mix))*1.12
st=np.stack([mix,mix],1)
wavfile.write('carfinance.wav',SR,(st*32767).astype(np.int16))
print('ok')
