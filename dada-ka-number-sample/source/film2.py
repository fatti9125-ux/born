import sys,os,cv2;D_=os.path.dirname(os.path.abspath(__file__));exec(open(D_+'/rig2.py').read());exec(open(D_+'/shots2.py').read())
o,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
for f in range(a,b): cv2.imwrite(f'{o}/{f:05d}.jpg',frame(f),[1,96])
