from lib import *
RM={'place':'room','wall':'#B4512E','floor':'#6B3A24','window':-320,'time':'night'}; OFF={'place':'office'}; OFN={'place':'office','time':'night'}; ST={'place':'street','time':'day'}; SN={'place':'street','time':'night'}; DK={'place':'dark'}; SEA={'place':'sea','time':'dusk'}
P=lambda n,x,pose,face,**k:[n,{'x':x,'s':1,'pose':pose,'face':face,**k}]
TB=lambda w=980,**k:['table',{'x':0,'y':0,'w':w,'h':250,'col':'#8A5A34',**k}]
PL=lambda x,n,**k:['plates',{'x':x,'y':-290,'n':n,'s':.95,**k}]
CR=lambda x,y=-275,s=.5,**k:['crab',{'x':x,'y':y,'s':s,**k}]
N=lambda v,fmt='#',px=170,c='bad',y=300,**k:['num',{'v':v,'fmt':fmt,'ui':1,'x':540,'y':y,'px':px,'col':c,**k}]
B=lambda s,x,y,**k:['bubble',{'s':s,'x':x,'y':y,'px':92,**k}]
CRAB={'hold':['crab',{'s':.42},'both']}
S=[]
S.append([
 sh(None,RM,mv([-240,820,1000,0,600,0,1250,-6],[40,760,1180,0,580,0,1250,2],2),[P('g1',0,[[0,'eyes'],[.9,'cheer']],[[0,'yell'],[.9,'happy']],dz=-90),TB(),PL(-360,13,dz=30),PL(360,16,dz=30),CR(-60,dz=60),CR(150,s=.4,dz=80,seed=2)],[['cc0:stinger-pizzicato-short',.05,.6],['cc0:cash-register-cha-ching','millions',.6]],hit='millions'),
 sh('because',RM,mv(c(-60,930,0,900,-16,2),c(0,960,0,430,-3,0),1.7),[P('g1',0,[[0,'hold'],['hungry','yell']],[[0,'smug'],['hungry','yell']],hold=['crab',{'s':.4},'both']),PL(-420,20,dz=-120),PL(420,18,dz=-120)],[['cc0:pop-large-bubble' if 0 else 'cc0:pop-2','still',.6],['boom','hungry',.5]],hit='hungry'),
])
S.append([
 sh(None,OFF,mv([260,340,1160,0,640,0,1250,4],[60,340,950,0,700,0,1250,-2],1.5),[P('bs',0,[[0,'think'],['idea','up']],[[0,'focus'],['idea','happy']],fx=[[0,None],['idea','shockline']])],[['cc0:success-2','idea',.6]],hit='idea'),
 sh('one',DK,mv(c(0,640,0,1300,0,0,1450,8),c(0,640,0,980,0,0,1450,-2),1.2),[['rays',{}],['sign',{'x':0,'y':-820,'s':'1 PRICE','px':170,'post':0,'w':720}]],[['cc0:stamp-thud','price',.8]],hit='price'),
 sh('and',DK,mv([-420,420,1500,0,520,0,1250,-5],[260,420,1250,0,520,0,1250,3],2),[['rays',{}]]+[CR(x,y,s,at=f'eat+{.13*i:.2f}',pop=1,seed=i,dz=z) for i,(x,y,s,z) in enumerate(((0,-420,.9,0),(-300,-120,.7,80),(300,-120,.7,80),(-330,-760,.6,-60),(330,-760,.6,-60),(0,-60,.75,140)))],[['cc0:pop-1','eat',.6],['cc0:pop-2','eat+.25',.6],['cc0:pop-1','eat+.5',.6]],hit='crab'),
 sh('what',OFF,mv(c(40,930,0,820,14,0),c(0,960,0,450,2,0),1.2),[P('bs',0,[[0,'cross'],['wrong','hips']],'smug')],[['cc0:question','wrong',.6]],hit='wrong'),
])
S.append([
 sh(None,DK,mv(c(0,360,0,1100,-14,8),c(0,380,0,760,-4,5),2),[['rays',{}],TB(700),['plates',{'x':0,'y':-290,'s':1.5,'n':[[0,0],['one',1],['two',2]]}],['num',{'v':[[0,1],['two',2]],'hold':1,'fmt':'PLATE #','ui':1,'x':540,'y':320,'px':170,'col':'cap','at':'one'}]],[['cc0:clank' if 0 else 'cc0:pop-1','one',.7],['cc0:pop-2','two',.7]],hit='two'),
 sh('and',ST,mv([500,420,1400,60,620,0,1250,4],[120,420,1250,0,620,0,1250,-2],1.4),[['store',{'x':-120,'y':0,'s':1,'dz':-200,'label':'CRAB HOUSE'}],['g2',{'x':[[0,-120],['home',360]],'s':1,'pose':'walk','face':'happy'}],['g3',{'x':[[0,-420],['home',60]],'s':1,'pose':[[0,'walk'],['home','wave']],'face':'happy'}]],[['cc0:footsteps' if 0 else 'cc0:whoosh-medium-soft' if 0 else 'cc0:bell-ding','goes',.4]],hit='home'),
 sh('but',RM,mv([-420,560,1300,0,620,0,1250,-4],[-120,560,1050,0,640,0,1250,2],1.2),[P('g2',-290,'cross','smug',dz=-90),P('g1',10,'cross','smug',dz=-90),P('g3',300,'cross','smug',flip=1,dz=-90),TB(),PL(-330,3,dz=30),PL(0,4,dz=30),PL(330,3,dz=30)],[['cc0:stinger-serious-low','nobody',.6]],hit='nobody'),
 sh('they',RM,mv(c(-40,900,0,900,-20,0),c(0,930,0,640,-4,0),.8),[P('g1',0,'hold','yell',**CRAB)],[['cc0:pop-2',.1,.7]],hit='eat'),
 sh('and#2',RM,mv(c(40,900,0,900,20,0),c(0,930,0,640,4,0),.8),[P('g2',0,'hold','yell',flip=1,**CRAB)],[['cc0:pop-1',.1,.7]],hit='eat#2'),
 sh('and#3',RM,mv([0,700,1100,0,560,0,1250,0],[0,2100,2100,0,520,0,1250,6],1.1),[P('g1',-20,'arms','yell',dz=-90),P('g3',-330,'cheer','yell',dz=-120),P('g2',330,'arms','yell',flip=1,dz=-120),TB(),PL(-380,18,dz=40),PL(-140,22,dz=60),PL(140,20,dz=60),PL(380,24,dz=40),CR(0,s=.45,dz=120)],[['boom','eat#3',.8],['crowd','eat#3',.4]],hit='eat#3'),
])
S.append([
 sh(None,DK,mv(c(0,640,0,1250,0,0,1450,-10),c(0,640,0,950,0,0,1450,3),1),[['rays',{}],['calendar',{'x':0,'y':-640,'s':1.5,'big':7,'top':'WEEKS'}]],[['cc0:page-turn',.05,.7],['cc0:stamp-thud','seven',.7]],hit='weeks'),
 sh('more',ST,mv([-500,260,1300,-120,480,0,1250,-4],[260,260,1250,120,480,0,1250,3],2.2),[['group',{'x':[[0,-420],['gone',420]],'y':0,'s':1,'items':[['crab',{'x':0,'y':-10,'s':.95}],['moneybag',{'x':0,'y':-190,'s':.95}]]}],N([[0,0],['dollars',3300000]],'-$#',140)],[['cc0:cash-register-cha-ching','three',.6],['cc0:whoosh-long' if 0 else 'cc0:downlifter-2s','million',.5]],hit='gone'),
 sh('one',OFN,mv(c(-60,930,0,900,-16,2),c(0,950,0,640,-3,0),2.2),[P('bs',0,[[0,'sad'],['second','shrug']],'worry'),PL(330,2,y=-120,dz=60)],[['cc0:stinger-calm-pad' if 0 else 'cc0:downlifter-1s' if 0 else 'cc0:error-buzz-soft','second',.4]],hit='second'),
 sh('it#2',DK,mv(c(0,500,0,1200,0,2,1450,8),c(0,540,0,720,0,0,1450,-2),.8),[['rays',{}],['plates',{'x':0,'y':-430,'s':2.1,'n':[[0,2],['third',3]]}],['text',{'s':'3RD!','ui':1,'x':540,'y':380,'px':250,'col':'bad','pop':1,'at':'third'}]],[['boom','third',.8]],hit='third'),
 sh('and',OFN,mv(c(60,930,0,900,16,0),c(0,960,0,480,3,0),1.7),[P('b2',0,[[0,'cross'],['fourth','point']],[[0,'flat'],['fourth','sad']],flip=1),['text',{'s':'4TH!','ui':1,'x':540,'y':300,'px':250,'col':'bad','pop':1,'at':'fourth'}]],[['cc0:stinger-sax-short','fourth',.7]],hit='fourth'),
])
S.append([
 sh(None,{'place':'hall'},mv([420,380,1400,60,600,0,1250,4],[120,380,1200,0,600,0,1250,-2],1.8),[['pr',{'x':[[0,-200],['down',220]],'s':1,'pose':'walk','face':'sad','hold':['suitcase',{'s':.5},'F']}]],[['cc0:stinger-serious-low','steps',.6]],hit='down'),
 sh('the#3',SEA,mv([0,180,1300,0,420,0,1250,3],[0,200,1700,0,480,0,1250,-1],1.7),[['crab',{'x':[[0,-120],['too',420]],'y':-10,'s':.9}],['suitcase',{'x':[[0,-420],['too',120]],'y':-10,'s':.55}]],[['cc0:swell-soft-3s','gone',.5]],hit='gone'),
 sh('so',OFF,mv(c(-40,930,0,880,-14,0),c(0,960,0,460,-2,0),2),[P('bs',0,[[0,'up'],['right','stand']],[[0,'smug'],['right','worry']],fx=[[0,None],['right','sweat']])],[['cc0:success-1','lesson',.5],['cc0:question','right',.6]],hit='right'),
])
S.append([
 sh(None,OFF,mv([-260,300,1160,0,640,0,1250,-5],[-60,300,980,0,680,0,1250,2],1.6),[P('nb',-190,[[0,'stand'],['endless','up']],[[0,'happy'],['endless','yell']]),['shrimp',{'x':250,'y':-240,'s':1.2,'at':'shrimp','pop':1,'dz':60}],['text',{'s':[[0,'2003'],['later','2023']],'ui':1,'x':540,'y':320,'px':240,'col':'cap'}]],[['cc0:data-countup-short' if 0 else 'cc0:clock-tick',.1,.6],['cc0:clock-tick',.4,.6],['cc0:stinger-win-brass','shrimp',.5]],hit='shrimp'),
 sh('for',DK,mv(c(0,640,0,1250,0,0,1450,-9),c(0,640,0,900,0,0,1450,3),1),[['rays',{}],['shrimp',{'x':0,'y':-360,'s':1.5}],['text',{'s':'$20','ui':1,'x':540,'y':420,'px':330,'col':'good','pop':1,'at':'twenty'}]],[['cc0:cash-register-cha-ching','twenty',.7]],hit='dollars'),
 sh('and',DK,mv([-700,560,1250,-420,560,0,1250,0],[700,560,1250,420,560,0,1250,0],2.6),[['rays',{}]]+[['calendar',{'x':x,'y':-560,'s':.72,'big':i+1,'top':d,'dz':0,'at':f'every+{i*.09:.2f}' if i else 'not','pop':1}] for i,(x,d) in enumerate(zip((-660,-330,0,330,660),('MON','TUE','WED','THU','FRI')))]+[['shrimp',{'x':x,'y':-150,'s':.62,'dz':40,'at':f'every+{i*.09:.2f}','pop':1}] for i,x in enumerate((-660,-330,0,330,660))],[['cc0:pop-1','every',.6],['cc0:pop-2','every+.18',.6],['cc0:pop-1','every+.36',.6]],hit='day'),
])
S.append([
 sh(None,ST,mv([-420,380,1500,0,620,0,1250,-3],[-100,380,1300,0,620,0,1250,2],1.6),[['store',{'x':0,'y':0,'s':1,'dz':-260,'label':'SHRIMP HOUSE'}],P('nb',-280,'wave','happy'),P('g3',160,'walk','happy',flip=1),N([[0,0],['twenty',20]],'+#%',240,'good')],[['cc0:pop-1','twenty',.5]],hit='twenty'),
 sh('they#2',ST,mv([0,1500,1500,0,480,0,1250,5],[0,760,1300,0,600,0,1250,-2],1.4),[['store',{'x':0,'y':0,'s':1,'dz':-420,'label':'SHRIMP HOUSE'}],['crowd',{'x':0,'y':0,'dz':-160,'n':9,'pose':'cheer','face':'yell'}],P('g1',-260,'cheer','yell',dz=60),P('g2',40,'arms','yell',dz=90),P('g3',320,'cheer','yell',flip=1,dz=60),N([[0,20],['forty',40]],'+#%',240,'bad')],[['crowd',.05,.8],['boom','forty',.6]],hit='forty'),
 sh('and',RM,mv([-300,560,1250,0,600,0,1250,-3],[-60,560,1050,0,620,0,1250,1],1.7),[P('g1',-200,'cross',[[0,'flat'],['sit','smug']],dz=-90),P('g2',180,'cross',[[0,'flat'],['sit','smug']],flip=1,dz=-90),TB(),PL(-330,9,dz=30),PL(330,11,dz=30),['clock',{'x':0,'y':-1010,'s':.95,'dz':-200}],['cobweb',{'x':1080,'y':0,'s':1.4,'ui':1,'at':'just'}]],[['cc0:clock-tick','just',.7],['cc0:clock-tick','sit',.7]],hit='sit'),
 sh('and#2',RM,mv([-500,320,1200,-160,640,0,1250,0],[300,320,1200,160,640,0,1250,0],.9),[['wa',{'x':[[0,-360],[.9,360]],'s':1,'pose':'run','face':'worry','hold':['shrimp',{'s':.42},'both']}],PL(-420,12,y=0,dz=-160)],[['cc0:'+W,.05,.8]],hit='order'),
 sh('and#3',RM,mv([500,320,1100,160,640,0,1250,0],[-300,320,1100,-160,640,0,1250,0],.9),[['wa',{'x':[[0,360],[.9,-360]],'s':1,'flip':1,'pose':'run','face':'yell','hold':['shrimp',{'s':.5},'both'],'fx':'sweat'}],PL(420,17,y=0,dz=-160)],[['cc0:'+W,.05,.9]],hit='order#2'),
 sh('another',ST,mv([560,260,1300,160,480,0,1250,4],[-260,260,1200,-120,480,0,1250,-3],1.8),[['group',{'x':[[0,420],['gone',-420]],'y':0,'s':1,'items':[['shrimp',{'x':0,'y':-150,'s':1}],['moneybag',{'x':20,'y':-330,'s':.8}]]}],N([[0,3300000],['million',11000000]],'-$#',132)],[['cc0:cash-register-cha-ching','eleven',.6],['cc0:downlifter-2s','million',.5]],hit='gone'),
])
S.append([
 sh(None,SN,mv([360,300,1500,0,640,0,1250,4],[80,300,1200,0,660,0,1250,-1],2.2),[['store',{'x':0,'y':0,'s':1.1,'dz':-160,'label':'SHRIMP HOUSE','closed':1,'dark':1}],['stamp',{'x':0,'y':-560,'s':'BANKRUPT','px':150,'at':'bankrupt','dz':40}],['rain',{}]],[['cc0:stamp-thud','bankrupt',.9]],hit='bankrupt'),
 sh('not',DK,mv(c(0,560,0,1200,12,0),c(0,560,0,900,2,0),1.3),[['rays',{}],['shrimp',{'x':0,'y':-430,'s':1.6}]],[['cc0:tick-soft','shrimp',.5]]),
 sh('but',OFN,mv([-420,260,1160,0,680,0,1250,-5],[-100,260,950,0,720,0,1250,2],2.2),[P('tb',0,[[0,'cross'],['enough','hips']],[[0,'flat'],['enough','angry']],fx=[[0,0],['enough','steam']])],[['cc0:stinger-hit-short','enough',.7]],hit='enough'),
 sh('he',OFN,mv(c(0,930,0,860,-12,0),c(0,950,0,560,-2,0),2),[P('tb',-60,[[0,'stand'],['stop','push']],[[0,'focus'],['stop','smug']]),['table',{'x':330,'y':0,'w':420,'h':560,'dz':50}],['crab',{'x':[[0,300],['eating',330],['lobster',900]],'y':-590,'s':.55,'dz':60}]],[['cc0:'+W,'eating',.7],['cc0:stinger-sax-short','lobster',.7]],hit='lobster'),
])
o=json.load(open(R+F['bo-crab-s2']+'1.json')); cast=o['cast']
cast.update({'g1':{**cast['g1'],'hv':6,'c1':'#E0A92E','fat':1},'g2':{**cast['g2'],'hv':0},'g3':{'base':'man','c1':'#2F6FD0','skin':4,'hairc':1,'hv':2,'glasses':1},'bs':{**cast['bs'],'hv':4},'b2':{**cast['b2'],'hv':1,'stache':1},'pr':{'base':'woman','c1':'#7A3E8E','skin':0,'hairc':4,'long':2,'hv':0},'nb':{'base':'suit','c1':'#2E7F6B','tie':'#FFD23A','hairc':3,'skin':2,'hv':3},
 'wa':{'base':'man','c1':'#F4F6FB','leg':'#26232F','apron':1,'skin':0,'hairc':0,'hv':5},'tb':{'base':'suit','c1':'#26232F','tie':'#3FC1A5','hairc':1,'skin':2,'hv':4,'glasses':1}})
D={'mood':'drive','cast':cast,'draw':{'nohook':1}}
if __name__=='__main__': print(save('bo-crab-s2',S,**D),sum(map(len,S)),'shots')
