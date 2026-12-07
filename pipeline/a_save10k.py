exec(open('a_compound.py').read().split('T0,T1,END')[0])
T0,T1,END=4.6,14.2,15.8; MT=(T1-T0)/24
DIPS=(7,12,19,24)
add(thud(),0.05,0.8); add(whoosh(0.5),0.0,0.6); add(ping(1318),0.35,0.1)
add(whoosh(1.2),0.9,0.35)                                          # tracks build
for i in range(6): add(clank(),1.0+i*0.45,0.04)
for j in range(3): add(ping(784+j*130),1.8+j*0.55,0.1)             # £10,000 / 24 = £417 = £96 a week
add(whoosh(0.4),T0-0.4,0.4)
for k in range(int((T1-T0)/0.2)): add(clank(),T0+k*0.2,0.012)      # coaster clatter
for m in range(1,25):                                              # payday deposit each month, pitch rises
    tt=T0+(m-0.5)*MT
    add(ping(660+m*28),tt,0.05)
    if m in DIPS: add(thud(),tt,0.45); add(whoosh(0.3),tt-0.05,0.18)  # leftover saver dips into the pot
add(ping(1568),T0+14*MT,0.09)                                      # year-1 markers
add(thud(),T1+0.05,0.9); add(whoosh(0.6),T1,0.5)
for f_ in (1046,1318,1568): add(ping(f_),T1+0.15,0.14)
add(ping(1760),T1+0.45,0.1)
add(whoosh(0.6),END,0.6); add(thud(),END+0.3,0.5)
add(ping(2093),END+1.2,0.2); add(ping(2637),END+2.4,0.25)
fade=np.ones(N); fi=int(0.3*SR); fo=int(1.2*SR)
fade[:fi]=np.linspace(0,1,fi); fade[-fo:]=np.linspace(1,0,fo)
mix*=fade
mix/=np.max(np.abs(mix))*1.12
st=np.stack([mix,mix],1)
wavfile.write('save10k.wav',SR,(st*32767).astype(np.int16))
print('ok')
