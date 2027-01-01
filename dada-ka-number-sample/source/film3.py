import sys,os,cv2;D_=os.path.dirname(os.path.abspath(__file__))
for m_ in('rig2','shots2b','shots3','phonecu'): exec(open(f'{D_}/{m_}.py').read())
SIM0=SHF['sim']
for k_,v_ in dict(sim=s_sim,dial=s_dial,screen=s_screen,photo=s_photo,ph_listen=s_listen,bed_talk=s_bed,sleep=s_sleep,boy=s_boy,ear_ring=s_ear,mph=s_mph,suno=s_suno,man_breathe=s_breathe,khaana=s_khaana,nahi=s_nahi,dada_rise=s_rise,hall=s_hall,feet=s_feet,ringfg=s_ringfg,mkt=s_mkt,dada_call=s_dcall,chair=s_chair,dial2=s_dial2,smile=s_smile,dadi_ask=s_ask,papa=s_papa,bills=s_bills,papadesk=s_desk,papa2=s_papa2).items(): SHF[k_]=v_
if __name__=='__main__':
    if sys.argv[1]=='sheet':        # sheet cols shot@sec ...
        c=int(sys.argv[2]);o=[]
        for a in sys.argv[3:]:
            n,_,t=a.partition('@');f=int(round(S[n][0]*FPS))+int(float(t or 1)*FPS) if n in S else int(float(n)*FPS);q=cv2.resize(frame(f)[Y0:Y0+PH],(1920//c,PH//c),interpolation=cv2.INTER_AREA);cv2.putText(q,a,(5,16),0,.5,(0,255,255),1);o.append(q)
        while len(o)%c:o.append(o[0]*0)
        cv2.imwrite('v.jpg',np.concatenate([np.concatenate(o[i:i+c],1) for i in range(0,len(o),c)]))
    else:
        o,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
        for f in range(a,b): cv2.imwrite(f'{o}/{f:05d}.jpg',frame(f),[1,96])
