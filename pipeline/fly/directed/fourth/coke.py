from common import *
BT=lambda x,y,s=1,col='#8E1B2A',lab='#F4F6FB',**k:['bottle',{'x':x,'y':y,'s':s,'col':col,'label':lab,**k}]
NEW=lambda x,y,z=1,**k:['bottle',{'x':x,'y':y,'z':z,'col':'#C9702A','label':'#FFE28A','s':'NEW',**k}]
OLD=lambda x,y,z=1,**k:['bottle',{'x':x,'y':y,'z':z,'col':'#7A1220','label':'#FFF6E2','s':'OLD',**k}]
PH=lambda x,y,s=.8,**k:['phone',{'x':x,'y':y,'s':s,'ring':1,**k}]
TB=lambda w=900,**k:['table',{'x':0,'y':0,'w':w,'h':290,'dz':40,**k}]
CEL={'place':'room','wall':'#5A4A44','floor':'#2E2622'}; HOM={'place':'room','wall':'#7F9FBF','floor':'#6B4326','window':-380,'time':'day'}; BLU={'place':'room','wall':'#2F5FC0','floor':'#1E2F6B','window':-380,'time':'day'}
S=[]
S.append([
 sh(None,OFF,mv([-260,560,1250,0,600,0,1250,-6],[40,600,1000,0,620,0,1250,2],1.6),[P('bs',0,[[0,'omg'],['calls','cover']],[[0,'worry'],['calls','scream']],dz=-60),TB(1000),PH(-360,-290,.85,dz=70),PH(-120,-290,.8,dz=90),PH(130,-290,.8,dz=90),PH(370,-290,.85,dz=70),PH(-290,-590,.55,dz=20,r=-16),PH(300,-610,.55,dz=20,r=14),N([[0,0],['calls',8000]],'#',250,'bad')],[['cc0:alert-soft',.03,.8],['cc0:bell-ding',.45,.7]],hit='calls'),
 sh('every',HO,mv([360,420,1250,60,620,0,1250,4],[60,420,1050,0,640,0,1250,-2],1),[P('op',-280,'phone','scream'),P('o2',0,'phone','yell',dz=40),P('o3',290,'phone','scream',flip=1),TX('EVERY DAY!','every',160,'cap')],[['cc0:alert-soft',.05,.7],['boom','day',.5]],hit='day'),
 sh('because',OFF,mv(c(-50,930,0,900,-16,2),c(0,960,0,460,-2,0),2),[P('bs',0,[[0,'hold'],['better','cheer']],[[0,'smug'],['better','happy']],hold=['bottle',{'z':.42,'col':'#C9702A','label':'#FFE28A','s':'NEW'},'F'],act=1)],[['cc0:pop-2','soda',.7],['cc0:stinger-sax-short','better',.6]],hit='better'),
])
S.append([
 sh(None,DK,mv(c(0,560,0,1500,0,0,1450,8),c(0,560,0,1200,0,0,1450,-2),1.6),[RAY,BT([[0,-230],['pepsi',-230]],[[0,-420],['ground',-60]],1.35),BT(230,[[0,-160],['ground',-560]],1.35,'#1F4FB8','#F4F6FB'),['arrow',{'a':[-20,-300],'b':[-20,-900],'at':'ground','dz':40}]],[['cc0:downlifter-2s','losing',.5],['cc0:pop-1','pepsi',.6]],hit='pepsi'),
 sh('so',OFF,mv([-300,300,1160,0,640,0,1250,-4],[-40,300,960,0,680,0,1250,2],1.4),[P('bs',0,[[0,'think'],['new','cheer']],[[0,'focus'],['new','yell']],hold=[['bottle',{'z':.45,'col':'#C9702A','label':'#FFE28A','s':'NEW','at':'new','pop':1}],'F'] if 0 else None),NEW(250,-560,1.1,at='new',pop=1,dz=60)],[['cc0:success-2','new',.7]],hit='new'),
 sh('on',ST,mv([0,1500,1600,0,440,0,1250,-5],[0,820,1350,0,560,0,1250,2],1.8),[['crowd',{'x':0,'y':0,'dz':-160,'n':11,'pose':'hold','face':'focus'}],P('w1',-260,'hold','happy',dz=60,hold=['bottle',{'s':.34,'col':'#C9702A','label':'#FFE28A'},'both']),P('w2',20,'hold','happy',dz=90,hold=['bottle',{'s':.34,'col':'#C9702A','label':'#FFE28A'},'both']),P('w3',290,'hold','happy',dz=60,flip=1,hold=['bottle',{'s':.34,'col':'#C9702A','label':'#FFE28A'},'both']),N([[0,0],['people',200000]],'#',210,'cap')],[['crowd',.1,.7]],hit='people'),
 sh('and',HOM,mv(c(40,900,0,860,16,2),c(0,960,0,480,2,-1),1.5),[P('w2',0,[[0,'hold'],['more','arms']],[[0,'happy'],['more','yell']]),NEW(260,-40,1,dz=40)],[['cc0:success-1','more',.7]],hit='more'),
])
S.append([
 sh(None,OFF,mv([-380,320,1350,60,520,0,1250,-4],[60,320,1150,60,540,0,1250,3],1.4),[P('bs',-200,[[0,'stand'],['go','kick']],[[0,'smug'],['go','yell']]),OLD([[0,170],['go',170],['go+.35',1150]],[[0,0],['go',0],['go+.35',-620]],1.25,r=[[0,0],['go',0],['go+.35',240]],dz=30)],[['kick','go',.9],['cc0:whoosh-short','go+.05',.7]],hit='go'),
 sh('the#2',DK,mv(c(0,420,0,1450,-18,6),c(0,400,0,1000,4,1),1.8),[RAY,['safe',{'x':0,'y':0,'s':1.9}],['paper',{'x':0,'y':[[0,-1240],['locked',-960]],'w':420,'h':240,'head':'SECRET','px':96,'rows':1,'dz':-30,'to':'locked+.1'}],['sign',{'x':0,'y':-850,'s':'BANK','px':130,'post':0,'dz':-20}]],[['cc0:paper-shuffle',.1,.6],['cc0:dry-thud','locked',1]],hit='locked'),
 sh('and',OFF,mv(c(-40,930,0,900,-14,2),c(0,960,0,420,0,0),2.4),[P('b2',0,[[0,'stand'],['never','hips'],['confident','up']],[[0,'smug'],['confident','yell']])],[['cc0:stinger-win-brass','confident',.6]],hit='confident'),
])
S.append([
 sh(None,BLU,mv([340,400,1350,0,600,0,1250,4],[60,400,1150,0,620,0,1250,-2],1.4),[P('p1',-290,[[0,'think'],['won','cheer']],[[0,'focus'],['won','yell']]),P('p2',0,[[0,'stand'],['won','arms']],[[0,'smug'],['won','yell']],dz=40),P('p3',290,[[0,'think'],['won','cheer']],[[0,'happy'],['won','yell']],flip=1),['confetti',{'at':'won'}]],[['cc0:question','pepsi',.5],['crowd','won',.8]],hit='won'),
 sh('and#2',SEA,mv([-420,300,1500,0,480,0,1250,-4],[160,300,1250,0,500,0,1250,2],1.8),[['p1',{'x':-290,'y':0,'s':1,'pose':'cheer','face':'happy'}],P('p2',30,'arms','yell',dz=60),['p3',{'x':320,'y':0,'s':1,'pose':'wave','face':'happy','flip':1}],['ball',{'x':[[0,-300],[.8,320],[1.6,-300]],'y':[[0,-1040],[.4,-1250],[.8,-1040],[1.2,-1250],[1.6,-1040]],'size':70,'kind':'beach' if 0 else 'soccer'}],['palm',{'x':60,'y':0,'s':1.4,'w':640,'dz':-160}],TX('DAY OFF!','day',190,'good')],[['cc0:stinger-steel-drums-short',.1,.8]],hit='off'),
])
S.append([
 sh(None,ST,mv([0,1300,1500,0,480,0,1250,5],[0,760,1200,0,620,0,1250,-2],1.4),[['crowd',{'x':0,'y':0,'dz':-170,'n':9,'pose':'arms','face':'angry'}],P('w1',-280,'omg','scream',dz=60),P('w3',20,[[0,'arms'],['mind','cover']],'scream',dz=90),P('w2',310,'arms','angry',flip=1,dz=60,fx='steam')],[['crowd',.05,.9],['boom','mind',.7]],hit='mind'),
 sh('people',ST,mv([420,200,1300,60,360,0,1250,4],[80,200,1050,60,400,0,1250,-2],1.8),[P('w1',-190,'point','angry'),['grate',{'x':190,'y':-14,'s':1.15,'pour':'pour' and 1,'px':10,'ph':520,'dz':60}],NEW(190,-640,1,r=180,dz=70)],[['cc0:whoosh-soft','pour',.7],['cc0:drop-item','sewer',.6]],hit='sewer'),
 sh('one',ST,mv([-420,300,1500,0,480,0,1250,-4],[100,300,1300,0,500,0,1250,2],2),[['store',{'x':60,'y':0,'s':1,'dz':-300,'label':'SODA'}],P('w3',-290,[[0,'run'],['buys','arms']],'yell')]+[OLD(x,y,.8,dz=60,at=f'buys+{i*.09:.2f}',drop=1) for i,(x,y) in enumerate(((-60,0),(110,0),(280,0),(30,-250),(200,-250),(115,-500)))]+[N([[0,0],['worth',1000]],'$#',230,'cap')],[['cc0:cash-register-cha-ching','thousand',.7],['cc0:pop-1','buys',.6]],hit='worth'),
 sh('somebody',CEL,mv([460,520,1650,0,460,0,1250,4],[-60,560,1250,0,520,0,1250,-2],2),[OLD(x,y,.62,dz=z) for z,y in ((-160,0),(-160,-200),(-160,-400)) for x in (-560,-420,-280,-140,0,140,280,420,560)]+[P('w4',0,'cross','smug',dz=40)]+[N([[0,0],['bottles',900]],'#',260,'cap')],[['cc0:swell-soft-3s',.05,.6],['cc0:pop-2','bottles',.7]],hit='basement'),
])
S.append([
 sh(None,OFF,mv([-380,300,1250,0,640,0,1250,-4],[40,300,1000,0,660,0,1250,2],2),[P('w5',-220,[[0,'walk'],['autograph','hold']],'happy',hold=['paper',{'s':.42,'head':'NAME?','px':100},'both']),P('bs',230,[[0,'stand'],['autograph','up']],[[0,'flat'],['autograph','happy']],flip=1)],[['cc0:pop-1','autograph',.7]],hit='autograph'),
 sh('because',DK,mv(c(0,640,0,1250,-14,4,1450,6),c(0,640,0,1020,0,0,1450,-3),2.4),[RAY,['paper',{'x':0,'y':-640,'w':760,'h':460,'head':'SIGNED','px':130,'rows':2}],['stamp',{'x':0,'y':-560,'s':'DUMBEST BOSS','px':96,'at':'dumbest','r':-9,'dz':30}]],[['cc0:pencil-write','signature',.8],['cc0:stamp-thud','dumbest',.9]],hit='dumbest'),
 sh('will',OFF,mv(c(30,930,0,760,12,0),c(0,960,0,400,0,0),1.3),[P('bs',0,[[0,'up'],['fortune','sad']],[[0,'shock'],['fortune','sad']])]+[['moneybag',{'x':x,'y':0,'s':.8,'at':f'worth+{i*.1:.1f}','drop':1,'dz':-50}] for i,x in enumerate((-300,300,-420,420))],[['cc0:cash-register-cha-ching','fortune',.7]],hit='fortune'),
])
S.append([
 sh(None,DK,mv(c(0,640,0,1300,0,0,1450,-10),c(0,640,0,950,0,0,1450,2),1.3),[RAY,['calendar',{'x':0,'y':-640,'s':1.6,'big':79,'top':'DAYS'}]],[['cc0:page-turn',.05,.8]],hit='days'),
 sh('they',OFF,mv(c(40,900,0,880,14,2),c(0,950,0,520,2,0),1),[P('bs',0,[[0,'stand'],['give','cover']],[[0,'worry'],['give','sad']],fx=[[0,'sweat']])],[['cc0:error-buzz-soft','give',.6]],hit='up'),
 sh('the',DK,mv(c(0,420,0,1500,-16,5,1450,-6),c(0,430,0,950,0,0,1450,2),1.4),[RAY,OLD(0,0,2.3,at=0,drop=1),['crown',{'x':0,'y':-800,'s':1.1,'at':'back','drop':1}] if 0 else ['star',{'x':0,'y':-980,'s':1.3,'at':'back','pop':1}],['confetti',{'at':'back'}]],[['cc0:dry-thud',.3,.8],['cc0:stinger-fanfare-short','back',.7]],hit='back'),
 sh('tv',HOM,mv([300,420,1400,0,560,0,1250,3],[0,440,1150,0,560,0,1250,-2],1.9),[['sofa',{'x':0,'y':-20,'s':1.25,'col':'#3E8A54','dz':60}],['tv',{'x':0,'y':-800,'w':620,'h':420,'dz':-140,'view':{'bg':{'place':'dark'},'cam':[0,-640,.8],'items':[OLD(0,-200,2.4),['text',{'s':'NEWS','x':0,'y':-1200,'px':260,'col':'bad'}]]}}],P('w1',-190,[[0,'sit'],['news','cheer']],[[0,'shock'],['news','yell']],y=-60,dz=70),P('w2',190,[[0,'sit'],['news','arms']],[[0,'shock'],['news','yell']],y=-60,flip=1,dz=70)],[['cc0:notification-3',.05,.8],['crowd','news',.5]],hit='news'),
])
S.append([
 sh(None,OFN,mv([-320,520,1250,0,600,0,1250,-4],[-40,520,950,0,620,0,1250,2],1.4),[P('bs',0,'eyes','flat',dz=-60),TB(760),['envelope',{'x':0,'y':-370,'s':1.3,'dz':90}]],[['cc0:paper-handle-1','letter',.7]],hit='letter'),
 sh('it',DK,mv(c(0,640,0,1400,0,0,1450,10),c(0,640,0,1000,0,0,1450,-3),2.2),[RAY,['envelope',{'x':0,'y':-640,'z':3.1,'s':3.1}],['text',{'s':'TO:|CHIEF DODO','x':0,'y':-640,'px':96,'col':'ink','sw':0,'at':'chief','pop':1,'dz':30}]],[['cc0:stamp-thud','chief',.7],['cc0:stinger-sax-short','dodo',.7]],hit='dodo'),
 sh('and#2',OFN,mv(c(-30,930,0,760,-12,0),c(0,960,0,430,0,0),1.2),[P('bs',0,[[0,'read'],['most','cover']],[[0,'angry'],['most','sad']],fx=[[0,'steam'],['most',None]])],[['cc0:stinger-serious-low','upset',.5]],hit='most'),
 sh('was#2',OFF,mv([380,300,1250,0,640,0,1250,4],[40,300,1000,0,660,0,1250,-2],2),[P('mm',-230,[[0,'walk'],['mailman','hold'],['him#2','wave']],'happy',hold=['envelope',{'s':.95},'F']),P('bs',230,[[0,'stand'],['brought','omg']],[[0,'flat'],['brought','scream']],flip=1)],[['cc0:bell-ding','mailman',.7],['cc0:stinger-hit-short','him#2',.7]],hit='him#2'),
])
cast=castof('bo-coke-s2')
cast.update({'bs':{**cast['bs'],'s':1,'hv':4,'glasses':1},'b2':{'base':'suit','c1':'#3A5F4A','tie':'#FFD23A','hairc':3,'skin':0,'hv':1},'w1':{**cast['w1'],'s':1,'hv':2},'w2':{**cast['w2'],'s':1,'hv':0},'w3':{'base':'man','c1':'#3FA05A','skin':4,'hairc':0,'hv':5},'w4':{'base':'woman','c1':'#8E4FA0','skin':0,'hairc':5,'long':2,'hv':0,'glasses':1},'w5':{'base':'man','c1':'#FF8A3A','skin':1,'hairc':0,'hv':6},
 'op':{**cast['op'],'hv':0},'o2':{'base':'man','c1':'#E86AA6','skin':4,'hairc':0,'hat':'headset'},'o3':{'base':'man','c1':'#FFD23A','skin':0,'hairc':1,'hat':'headset'},'p1':{'base':'man','c1':'#2F6FD0','skin':0,'hairc':1,'hv':3},'p2':{'base':'woman','c1':'#2F6FD0','skin':3,'hairc':0,'long':2,'hv':0},'p3':{'base':'man','c1':'#2F6FD0','skin':2,'hairc':0,'hv':5},'mm':{'base':'man','c1':'#3A6FB0','leg':'#26305E','hat':'cap','hatc':'#26305E','skin':0,'hairc':1,'stache':1}})
done('bo-coke-s2',S,cast,'drive')
