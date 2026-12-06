exec(open('a_compound.py').read().split('T0,T1,END')[0])
TR=[1.6,2.7,3.8,4.9,6.0]; TTOT=7.6; T0=10.0; MT=0.9; T1=T0+6*MT; END=15.8
add(thud(),0.05,0.8); add(whoosh(0.5),0.0,0.6); add(ping(1318),0.35,0.1)
for i,tr in enumerate(TR):                                         # each habit appears, then gets swapped
    add(ping(523-i*25),tr,0.1); add(clank(),tr+0.05,0.04)
    add(whoosh(0.3),tr+0.38,0.2); add(ping(1318+i*110),tr+0.45,0.11)
add(ping(392),TTOT,0.12); add(ping(1760),TTOT+0.12,0.1)            # £25 a week
add(whoosh(0.4),T0-0.4,0.4)
for k in range(6):                                                  # six 5-week steps
    tt=T0+k*MT
    add(clank(),tt+0.05,0.06); add(ping(330),tt+0.08,0.05); add(ping(1175+k*90),tt+0.12,0.08)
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
wavfile.write('student.wav',SR,(st*32767).astype(np.int16))
print('ok')
