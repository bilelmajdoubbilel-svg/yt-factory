import math,sys,json; sys.path.insert(0,'pipeline/fly/directed'); from head import *
H=735
def c(x,y,z,d,yaw=0,pitch=5,f=1450,roll=0):
    if y>=860 and d<=1200: y=round(H+(y-930)*.4-250*d/f)
    a,b=math.radians(yaw),math.radians(pitch); return [round(x+math.sin(a)*math.cos(b)*d),round(y+math.sin(b)*d),round(z+math.cos(a)*math.cos(b)*d),x,y,z,f,roll]
def mv(a,b,t=2.4,e=None): return [[0,a],[t,b]+([e] if e else [])]
def sh(at,bg,eye,items,snd=(),hit=None,**k):
    d={'bg':bg,'items':items,**k}
    if eye: d['eye']=eye
    if at: d['at']=at
    if snd: d['snd']=[list(s) for s in snd]
    if hit: d['hit']=hit
    return d
W='whoosh-short'
