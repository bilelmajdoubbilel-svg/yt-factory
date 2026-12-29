from lib import *
P=lambda n,x,pose,face,**k:[n,{'x':x,'s':1,'pose':pose,'face':face,**k}]
B=lambda s,x,y,**k:['bubble',{'px':92,'s':s,'x':x,'y':y,**k}]
N=lambda v,fmt='#',px=170,c='bad',y=300,**k:['num',{'v':v,'fmt':fmt,'ui':1,'x':540,'y':y,'px':px,'col':c,**k}]
TX=lambda s,at=None,px=250,col='cap',y=330,**k:['text',{'s':s,'ui':1,'x':540,'y':y,'px':px,'col':col,**({'pop':1,'at':at} if at is not None else {}),**k}]
COB=lambda at=None,**k:['cobweb',{'x':1080,'y':0,'s':1.45,'ui':1,**({'at':at} if at else {}),**k}]
DK={'place':'dark'}; OFF={'place':'office'}; OFN={'place':'office','time':'night'}; ST={'place':'street','time':'day'}; SN={'place':'street','time':'night'}; HO={'place':'hall'}; SEA={'place':'sea','time':'day'}; HA={'place':'chesshall'}; CA={'place':'carpet','time':'night'}
RAY=['rays',{}]
def done(id,S,cast,mood,**k):
    print(save(id,S,mood=mood,cast=cast,draw={'nohook':1},**k),sum(map(len,S)),'shots')
def castof(id): return json.load(open(R+F[id]+'1.json'))['cast']
