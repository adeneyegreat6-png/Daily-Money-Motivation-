exec(open('a_compound.py').read().split('T0,T1,END')[0])
T0,WK,ML,MR,END=4.4,0.37,26,17,15.9; T1=T0+ML*WK+0.08
add(thud(),0.05,0.8); add(whoosh(0.5),0.0,0.6)
add(ping(1318),1.2,0.11); add(ping(1568),2.0,0.12)          # tags
add(clank(),2.3,0.15); add(whoosh(0.6),2.6,0.5)             # machine spits the £600 refunds
add(ping(880),3.2,0.12)                                     # left: bags (spent)
add(thud(),3.3,0.5); add(ping(1760),3.35,0.14)              # right: -£600 off the card
add(whoosh(0.4),4.1,0.4)
for k in range(ML):                                         # each month: payment tick
    tt=T0+k*WK
    add(clank(),tt+0.03,0.04); add(ping(1046+(k%13)*25),tt+0.05,0.05)
tf=T0+MR*WK                                                 # right debt free
for f_ in (1318,1568,2093): add(ping(f_),tf+0.02,0.14)
add(ping(523),T0+(MR+1)*WK,0.1)                             # "9 more months?!"
add(thud(),T1+0.2,0.9); add(whoosh(0.5),T1+0.2,0.5)
for f_ in (1046,1318,1568): add(ping(f_),T1+0.3,0.14)
add(whoosh(0.6),END,0.6); add(thud(),END+0.3,0.5)
add(ping(2093),END+1.2,0.2); add(ping(2637),END+2.4,0.25)
fade=np.ones(N); fi=int(0.3*SR); fo=int(1.2*SR)
fade[:fi]=np.linspace(0,1,fi); fade[-fo:]=np.linspace(1,0,fo)
mix*=fade
mix/=np.max(np.abs(mix))*1.12
st=np.stack([mix,mix],1)
wavfile.write('windfall.wav',SR,(st*32767).astype(np.int16))
print('ok')
