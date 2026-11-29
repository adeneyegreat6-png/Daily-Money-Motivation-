exec(open('a_compound.py').read().split('T0,T1,END')[0])
T0,T1,END=4.6,14.2,15.8; MT=(T1-T0)/365
add(thud(),0.05,0.8); add(whoosh(0.5),0.0,0.6); add(ping(1318),0.35,0.1)
add(whoosh(1.2),0.9,0.35)                                          # tracks build
for i in range(6): add(clank(),1.0+i*0.45,0.04)
for j in range(3): add(ping(784+j*98),1.8+j*0.5,0.09)              # day 1 / day 2 / day 365 rules
add(ping(523),3.3,0.08)                                            # reverse rule
add(ping(1046),2.2,0.07)                                           # start 1 January
add(whoosh(0.4),T0-0.4,0.4)
for d in range(0,365,7):                                           # weekly ticks, pitch rises with the pot
    add(ping(700+d*2.2),T0+d*MT+0.02,0.035)
for k in range(int((T1-T0)/0.2)): add(clank(),T0+k*0.2,0.012)      # coaster clatter
for d in (1,60,120,182,250,300,365):                               # pop beats
    add(ping(988+d*1.5),T0+(d-0.5)*MT,0.1); add(clank(),T0+(d-0.5)*MT+0.05,0.05)
add(ping(1568),T0+(182+35)*MT,0.09)                                # halfway markers appear
add(ping(330),T0+334*MT,0.08)                                      # December zone
add(thud(),T1+0.05,0.9); add(whoosh(0.6),T1,0.5)
for f_ in (1046,1318,1568): add(ping(f_),T1+0.15,0.14)
add(ping(1760),T1+0.45,0.1)
add(whoosh(0.6),END,0.6); add(thud(),END+0.3,0.5)
add(ping(2093),END+1.2,0.2); add(ping(2637),END+2.4,0.25); add(ping(3136),END+3.0,0.2)
fade=np.ones(N); fi=int(0.3*SR); fo=int(1.2*SR)
fade[:fi]=np.linspace(0,1,fi); fade[-fo:]=np.linspace(1,0,fo)
mix*=fade
mix/=np.max(np.abs(mix))*1.12
st=np.stack([mix,mix],1)
wavfile.write('penny.wav',SR,(st*32767).astype(np.int16))
print('ok')
