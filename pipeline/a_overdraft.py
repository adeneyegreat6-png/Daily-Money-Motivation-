exec(open('a_compound.py').read().split('T0,T1,END')[0])
T0,T1,END=4.6,14.2,15.8; MT=(T1-T0)/12
add(thud(),0.05,0.8); add(whoosh(0.5),0.0,0.6); add(ping(1175),0.35,0.1)
add(whoosh(1.2),0.9,0.35)                                          # tracks build
for i in range(6): add(clank(),1.0+i*0.45,0.04)
for j in range(3): add(ping(698+j*175),1.8+j*0.55,0.1)             # intro lines
add(whoosh(0.4),T0-0.4,0.4)
for k in range(int((T1-T0)/0.2)): add(clank(),T0+k*0.2,0.012)      # coaster clatter
for m in range(12):
    tp=T0+(m+0.3)*MT
    add(whoosh(0.3),tp-0.15,0.18); add(ping(880+m*30),tp,0.05)     # payday lift
    td=T0+(m+0.95)*MT
    add(thud(),td,0.25)                                            # the dip
    if m+1 in (2,5,8,11): add(ping(415),td+0.05,0.08)              # -£500 again
    if m+1==10: add(ping(1318),td+0.05,0.14); add(ping(1568),td+0.2,0.12)  # out!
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
wavfile.write('overdraft.wav',SR,(st*32767).astype(np.int16))
print('ok')
