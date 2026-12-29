from common import *
YA={'place':'farm','time':'day'}; YD={'place':'farm','time':'dusk'}; RB={'place':'room','wall':'#6E8E5A','floor':'#5A4632','window':-400,'time':'day'}; WH={'place':'factory'}; SR={'place':'street','time':'day'}
V=lambda x,y=0,s=1,col='#C2322B',**k:['vacuum',{'x':x,'y':y,'s':s,'col':col,**k}]
VAN=lambda x,y=0,s=1,**k:['truck',{'x':x,'y':y,'s':s,'col':'#D8262E','label':'VAN',**k}]
TK=lambda x,y,s=1,**k:['ticketx' if 0 else 'cheque',{'x':x,'y':y,'s':s,'to':'2 x BRITAIN TO USA','a':'FREE FLIGHT','d':'',**k}]
S=[]
S.append([
 sh(None,YA,mv([-420,420,1800,-20,360,0,1250,-5],[60,360,1450,10,400,0,1250,2],2),[VAN(-150,0,.9,dz=-40),['trailer',{'x':330,'y':0,'s':.85,'dz':20}],P('fa',60,'cross','smug',dz=160,s=.9)],[['cc0:stinger-serious-low',.05,.6],['cc0:dry-thud','prisoner',.8]],hit='prisoner'),
 sh('for',DK,mv(c(0,640,0,1300,0,0,1450,-9),c(0,640,0,950,0,0,1450,2),1.1),[RAY,['calendar',{'x':0,'y':-640,'s':1.6,'big':13,'top':'DAYS'}]],[['cc0:page-turn',.05,.8]],hit='days'),
 sh('because',RB,mv([320,460,1150,0,400,0,1250,5],[0,460,900,0,360,0,1250,-2],1.4),[['washer',{'x':0,'y':0,'s':1.45,'on':1}],['smoke',{'x':0,'y':-520,'n':8,'h':420}]],[['cc0:question','washing',.7]],hit='machine'),
])
S.append([
 sh(None,SR,mv([-380,280,1600,0,520,0,1250,-4],[0,280,1300,0,560,0,1250,2],1.5),[['flag',{'x':-250,'y':0,'s':1.1,'kind':'gb'}],V(200,0,1.3),TX('1992','nineteen' if 0 else '1992',240,'cap')],[['cc0:page-turn',.05,.6]],hit='1992'),
 sh('hoover',WH,mv([500,420,1700,120,360,0,1250,4],[-260,420,1500,-40,400,0,1250,-2],2.4),[V(x,y,.8,col,dz=z) for z,row in ((-200,3),(-60,2),(80,1)) for y in range(0,-1,-1) for x,col in ((-520,'#C2322B'),(-310,'#3A8FE0'),(-100,'#3FA05A'),(110,'#C2322B'),(320,'#E0A92E'),(530,'#3A8FE0'))]+[V(x,-420,.8,col,dz=-200) for x,col in ((-420,'#3FA05A'),(-200,'#E0A92E'),(20,'#3A8FE0'),(240,'#C2322B'),(450,'#3FA05A'))]+[P('bs',0,'omg','worry',dz=200,s=.85)],[['cc0:whoosh-long-2s',.1,.6]],hit='vacuums'),
 sh('so',OFF,mv(c(-40,920,0,860,-14,2),c(0,955,0,480,0,0),1.4),[P('bs',0,[[0,'think'],['idea','up']],[[0,'worry'],['idea','yell']])],[['cc0:bell-ding','idea',.9]],hit='idea'),
 sh('spend',DK,mv(c(0,400,0,1300,14,5),c(0,400,0,1000,-2,0),1.3),[RAY,V(0,0,1.7,on=1),N(100,'£#',260,'cap')],[['cc0:cash-register-cha-ching','hundred',.7]],hit='pounds'),
 sh('and#2' if 0 else 'fly',{'place':'plain','cols':['#3FA0E8','#CDEBFA']},mv([-300,640,1500,0,620,0,1250,-5],[120,640,1250,0,620,0,1250,3],2.2),[['plane',{'x':[[0,-900],['free',-40],['people',160]],'y':[[0,-560],['free',-700]],'s':1.5}],V([[0,-820],['free',40],['people',240]],[[0,-590],['free',-730]],.55,dz=30),['flag',{'x':330,'y':0,'s':.9,'kind':'us','at':'america','pop':1}],TX('2 FREE FLIGHTS','two',125,'good')],[['cc0:whoosh-medium-1s','fly',.8],['cc0:success-1','people',.7]],hit='people'),
])
S.append([
 sh(None,DK,mv(c(0,640,0,1400,-14,4,1450,-6),c(0,640,0,1050,0,0,1450,2),1.4),[RAY,['paper',{'x':0,'y':-640,'w':760,'h':420,'head':'2 TICKETS','px':130,'rows':1}],N([[0,100],['six',600]],'£#',230,'bad')],[['cc0:cash-register-cha-ching','six',.8]],hit='hundred'),
 sh('an',OFF,mv([360,300,1250,0,620,0,1250,4],[0,300,980,0,640,0,1250,-2],2),[P('rk',0,[[0,'read'],['no','cross']],[[0,'focus'],['this','flat'],['no','angry']],hold=['paper',{'s':.45,'head':'THE PLAN','px':80,'rows':3,'to':'no'},'both'])],[['cc0:paper-handle-1','looks',.7],['cc0:error-buzz-soft','sense',.8]],hit='sense'),
 sh('hoover',OFF,mv(c(-20,930,0,800,-10,0),c(0,955,0,430,0,0),1.1),[P('bs',0,[[0,'shrug'],['anyway','yell']],[[0,'smug'],['anyway','yell']])],[['boom','anyway',.6]],hit='anyway'),
])
S.append([
 sh(None,SR,mv([-360,300,1500,0,480,0,1250,-4],[0,300,1300,0,500,0,1250,1],1.5),[['store',{'x':0,'y':0,'s':1.1,'dz':-260,'label':'VACUUMS','col':'#C2322B'}],P('w1',-230,'walk','happy'),P('m1',200,'wave','happy'),N([[0,0],['thousand',50000]],'#',210,'cap')],[['cc0:tick-soft','thousand',.7]],hit='thousand'),
 sh('three',SR,mv([0,560,1500,0,480,0,1250,3],[0,900,2100,0,640,0,1250,-1],1.6),[['store',{'x':0,'y':0,'s':1.1,'dz':-420,'label':'VACUUMS','col':'#C2322B'}],['crowd',{'x':0,'y':0,'n':11,'dz':-160,'pose':'up','face':'yell'}],['crowd',{'x':60,'y':0,'n':9,'dz':20,'pose':'cheer','face':'yell','seed':5}],P('w1',-330,'run','yell',dz=150),P('m1',-40,'run','yell',dz=190),P('m2',280,'run','yell',dz=150),N([[0,50000],['thousand#2',300000]],'#',200,'bad')],[['crowd',.05,.9],['cc0:sweep-long','three',.6]],hit='come'),
 sh('and',RB,mv([340,420,1200,0,500,0,1250,4],[0,420,980,0,520,0,1250,-2],1.4),[V(170,0,1.2),P('w1',-190,[[0,'stand'],['wants','shrug']],[[0,'happy'],['wants','flat']]),['cross',{'x':190,'y':-330,'size':190,'at':'wants','dz':80}]],[['cc0:error-buzz-soft','wants',.6]],hit='vacuum'),
 sh('they#2',SR,mv([-420,300,1500,-40,440,0,1250,-4],[40,300,1250,20,480,0,1250,2],2.4),[['table',{'x':80,'y':0,'w':760,'h':230}],V(-120,-230,.7,'#3A8FE0'),V(90,-230,.7),V(300,-230,.7,'#3FA05A'),P('m2',-330,[[0,'hold'],['sell','yell']],[[0,'smug'],['sell','yell']],dz=40),['stamp',{'x':90,'y':-120,'s':'FOR SALE','px':110,'at':'sell','dz':70,'r':-5}]],[['cc0:pop-1','cheapest',.6],['cc0:stamp-thud','sell',.9]],hit='sell'),
])
S.append([
 sh(None,YA,mv([360,300,1500,0,560,0,1250,4],[0,300,1250,0,600,0,1250,-2],1.2),[P('fa',-60,[[0,'eyes'],['tickets','shrug']],[[0,'focus'],['tickets','worry']]),['envelope',{'x':230,'y':-300,'s':1.0,'r':-8,'at':9,'dz':20}] if 0 else ['sign',{'x':270,'y':-330,'s':'MAIL','px':90,'post':330}]],[['cc0:question','tickets',.8]],hit='tickets'),
 sh('david',YD,mv([-420,300,1600,0,520,0,1250,-3],[0,300,1250,0,560,0,1250,1],1.6),[P('fa',-40,'cross','tired'),['sign',{'x':270,'y':-330,'s':'MAIL','px':90,'post':330}],COB('waits'),['clock',{'x':-280,'y':-1230,'s':.7,'dz':-60}]],[['cc0:clock-tick','dixon',.8],['cc0:clock-tick','waits',.8]],hit='waits'),
 sh('and',RB,mv([320,460,1200,40,400,0,1250,5],[-20,460,950,40,420,0,1250,-2],1.8),[['washer',{'x':170,'y':0,'s':1.25,'on':1,'shake':['breaks',26,3]}],P('fa',-190,[[0,'stand'],['breaks','omg']],[[0,'tired'],['breaks','scream']]),['smoke',{'x':170,'y':-420,'n':12,'h':520,'v':[[0,0],['breaks',0],['breaks+.15',1]]}],['water' if 0 else 'patch',{'x':150,'y':-6,'w':300,'h':26,'col':'#6FC3E8','at':'breaks'}]],[['cc0:glitch-soft-1','breaks',.8],['boom','breaks',.6]],hit='breaks'),
 sh('so',YA,mv([-380,280,1700,0,420,0,1250,-4],[60,280,1350,40,480,0,1250,2],1.7),[VAN([[0,-1300],['sends',-140]],0,.9,dz=-60),P('rp',310,'wave','smug',at='repairman',pop=1,flip=1,dz=60)],[['cc0:whoosh-medium-1s','hoover',.7],['skate' if 0 else 'cc0:dry-thud','repairman',.5]],hit='repairman'),
])
S.append([
 sh(None,RB,mv([360,400,1250,0,600,0,1250,4],[0,400,1000,0,620,0,1250,-2],2),[P('rp',-190,[[0,'hips'],['washing','point']],'smug'),P('fa',210,[[0,'stand'],['america','shrug']],[[0,'flat'],['america','shy']],flip=1)],[['cc0:pop-1','washing',.5]],hit='america'),
 sh('you#3',RB,mv(c(30,930,0,760,12,0),c(0,955,0,380,0,0),1.1),[P('rp',0,'cheer','happy'),TX('IDIOT!','idiot',260,'bad')],[['boom','idiot',.8]],hit='idiot'),
 sh('so',YA,mv([-420,340,1900,-40,340,0,1250,-4],[60,340,1500,20,380,0,1250,2],2),[VAN(-200,0,.9,dz=-40),['trailer',{'x':[[0,1500],['blocks',330]],'y':0,'s':.9,'dz':30}]],[['cc0:whoosh-medium-1s',.1,.8],['cc0:dry-thud','blocks',1]],hit='blocks'),
 sh('with',YA,mv([300,420,1050,0,330,0,1250,5],[0,420,760,0,350,0,1250,-2],1.3),[['trailer',{'x':0,'y':0,'s':1.15}],['flybat' if 0 else 'bug',{'x':[[0,-260],[.7,200],[1.4,-150]],'y':[[0,-560],[.7,-640],[1.4,-520]],'s':.5,'dead':0,'dz':50}]],[['cc0:stinger-sax-short','manure',.7]],hit='manure'),
 sh("i'm",YA,mv(c(-30,930,0,820,-12,0),c(0,955,0,420,0,0),2),[P('fa',0,[[0,'cross'],['stupid','point']],[[0,'flat'],['stupid','smug']])],[['cc0:tick-soft','stupid',.6]],hit='stupid'),
 sh('at',YD,mv([420,300,1900,60,420,0,1250,4],[-100,300,1700,-20,460,0,1250,-2],2),[VAN(-330,0,.62,dz=-420),['trailer',{'x':-60,'y':0,'s':.55,'dz':-380}],['rp',{'x':[[0,-40],[2,330]],'s':1,'pose':'walk','face':'sad','dz':40}]],[['cc0:stinger-pizzicato-short','walk',.7]],hit='home'),
])
S.append([
 sh(None,OFF,mv([-420,420,1500,0,560,0,1250,-4],[0,420,1200,0,580,0,1250,2],1.4),[[n,{'x':x,'s':.95,'pose':'omg','face':'shock','y':[[0,0],[f'fires+{i*.18:.2f}',0],[f'fires+{i*.18+.4:.2f}',900]],'dz':20}] for i,(n,x) in enumerate((('bs',-290),('b2',0),('b3',290)))],[['cc0:whoosh-short','fires',.8],['cc0:whoosh-short','fires+.18',.8],['cc0:whoosh-short','fires+.36',.8]],hit='bosses'),
 sh('pays',DK,mv(c(0,360,0,1500,-16,8),c(0,420,0,1150,2,0),2),[RAY,['plane',{'x':[[0,-900],['plane',0]],'y':-760,'s':1.2}]]+[['moneybag',{'x':x,'y':0,'s':1.0,'at':f'fifty+{i*.1:.1f}','drop':1,'dz':z}] for i,(x,z) in enumerate(((-380,0),(380,0),(-190,80),(190,80),(0,140)))]+[N([[0,0],['million',50000000]],'£#',128,'bad')],[['cc0:coins-handful-1','fifty',.7],['cc0:cash-register-cha-ching','million',.7]],hit='million'),
 sh('and#2',SR,mv([360,300,1600,0,600,0,1250,4],[0,300,1300,0,620,0,1250,-2],1.8),[['factory' if 0 else 'store',{'x':0,'y':0,'s':1.25,'dz':-160,'label':'HOOVER' if 0 else 'VACUUMS','closed':1,'dark':1}],['stamp',{'x':0,'y':-620,'s':'SOLD','px':240,'at':'sells','dz':40}]],[['cc0:stamp-thud','sells',1]],hit='company'),
])
S.append([
 sh(None,{'place':'city','time':'day'} if 0 else SR,mv([-400,300,1600,0,560,0,1250,-4],[20,300,1300,0,600,0,1250,2],2.8),[['flag',{'x':330,'y':0,'s':1.1,'kind':'us','dz':-60}],P('w1',-280,[[0,'wave'],['america','cheer']],'happy',hold=None),P('m1',-40,'arms','yell',dz=50),P('m2',190,'up','happy'),N([[0,0],['thousand',220000]],'#',210,'good')],[['cc0:success-1','thousand',.6],['crowd','america',.6]],hit='america'),
 sh('and',{**RB,'time':'night','wall':'#3E5A4A'},mv([0,520,1700,0,420,0,1250,-3],[0,420,950,0,360,0,1250,0],2.6),[V(0,0,1.25),COB('vacuum')],[['cc0:clock-tick','home',.8],['cc0:clock-tick','vacuum',.8],['cc0:stinger-sax-short','wanted',.6]],hit='wanted'),
])
cast=castof('bo-hoover-s2')
cast.update({'bs':{**cast['bs'],'s':1,'hv':4},'b2':{'base':'suit','c1':'#5A3A5E','tie':'#FFD23A','hairc':3,'skin':0,'hv':6,'stache':1},'b3':{'base':'suit','c1':'#2F5E4A','tie':'#F4F6FB','hairc':5,'skin':0,'hv':1,'glasses':1},'rk':{**cast['rk'],'hv':3},'fa':{**cast['fa'],'s':1},'m1':{**cast['m1'],'hv':2},'m2':{**cast['m2'],'hv':5},'w1':{**cast['w1'],'long':2,'hv':0}})
done('bo-hoover-s2',S,cast,'bright')
