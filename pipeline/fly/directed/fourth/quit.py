from common import *
LR={'place':'room','wall':'#C98A5A','floor':'#5A3A26','window':-400,'time':'day'}; BR={'place':'room','wall':'#33508A','floor':'#1E2236','window':-400,'time':'dusk'}; TR={'place':'track','time':'day'}; TD={'place':'track','time':'dusk'}; ST2={'place':'street','time':'dusk'}
CAR=lambda x,y=0,s=1,col='#2F6FD0',num='8',**k:['stock',{'x':x,'y':y,'s':s,'col':col,'num':num,**k}]
SCR=lambda x=330,show='race',s=1.05:[['table',{'x':x,'y':0,'w':330,'h':300,'dz':-80}],['monitor',{'x':x,'y':-300,'s':s,'show':show,'dz':-70}]]
RIG=lambda x=-60,**k:['wheel',{'x':x,'y':-470,'s':.62,'dz':70,**k}]
JAR=lambda x,y,s,**k:['jar',{'x':x,'y':y,'z':s,'s':'CREAM',**k}]
S=[]
S.append([
 sh(None,LR,mv([420,420,1500,40,520,0,1250,5],[-60,420,1150,0,560,0,1250,-2],1.7),[['sofa',{'x':150,'y':0,'s':1.0,'dz':-190}],['cl',{'x':[[0,-420],[1.7,130]],'s':1.05,'pose':[[0,'run'],['yells','yell']],'face':[[0,'angry'],['yells','scream']],'fx':'steam','dz':40}],['paper',{'x':[[0,-200],[1.6,-380]],'y':[[0,-900],[1.6,-60]],'w':170,'h':120,'rows':2,'r':-24,'dz':90}]],[['cc0:stinger-hit-short',.05,.8],['cc0:whoosh-medium-1s','yells',.7]],hit='yells'),
 sh('because',TR,mv([-500,260,1500,0,260,0,1250,-5],[0,300,1000,0,280,0,1250,2],1.5),[['group' if 0 else 'smoke',{'x':0,'y':0,'n':16,'h':420,'col':'#E8E4DA','v':[[0,0],['disappeared',0],['disappeared+.1',1]],'dz':60}],CAR([[0,0],['disappeared',0],['disappeared+.05',5000]],0,1.05)],[['cc0:whoosh-medium-1s',.1,.7],['cc0:disappear','disappeared',1]],hit='disappeared'),
 sh('on',BR,mv(c(260,760,0,900,60,4),c(280,740,0,560,0,-1),1),SCR(300,'race',1.5),[['cc0:question','computer',.7]],hit='computer'),
])
S.append([
 sh(None,TR,mv([420,240,1700,40,420,0,1250,4],[-60,240,1350,0,440,0,1250,-1],2.4),[['weeds',{'x':0,'y':0,'s':1,'n':9,'dz':-60}],['sign',{'x':-200,'y':0,'dz':90,'s':'CLOSED','px':100,'post':330,'at':'no','drop':1}],COB('races')],[['cc0:switch-1','no',.7],['cc0:downlifter-2s','races',.5]],hit='races'),
 sh('so',BR,mv([-420,460,1350,0,540,0,1250,-5],[20,480,1000,20,560,0,1250,2],2.2),[P('f1',-60,'grab','focus',dz=20),RIG(20)]+SCR(320),[['cc0:switch-1','home',.6]],hit='home'),
 sh('in',DK,mv(c(0,520,0,1300,-16,3),c(0,520,0,1000,2,0),.9),[RAY,['gamepad',{'x':0,'y':-500,'s':1.7}]],[['cc0:success-2','game',.8]],hit='game'),
 sh('and',HO,mv([0,700,1700,0,480,0,1250,0],[0,420,1350,0,520,0,1250,0],2.4),[['crowd',{'x':0,'y':0,'n':7,'pose':'up','face':'yell','s':.62,'dz':0}],N([[0,0],['million',970000]],'#',210,'cap',y=300)],[['crowd','million',.8],['cc0:success-4','watching',.6]],hit='million'),
])
S.append([
 sh(None,TR,mv([-460,280,1450,-60,240,0,1250,-5],[60,300,1050,40,240,0,1250,2],2),[CAR(0,0,1.1),['sign',{'x':120,'y':-230,'s':'CREAM','px':84,'post':0,'at':'sponsor','pop':1,'dz':50}],P('bw',-330,'point','happy',s=.92,dz=-120)],[['cc0:pop-1','sponsor',.8]],hit='hood'),
 sh('a',DK,mv(c(0,240,0,1050,-20,6),c(0,200,0,640,6,0),1.7),[RAY,JAR(0,0,1.35),TX('SORE?','sore',220,'cap')],[['cc0:pop-2','cream',.7]],hit='cream'),
 sh('then',TR,mv([380,300,1500,0,240,0,1250,4],[60,300,1100,0,240,0,1250,-2],1.3),[CAR([[0,120],['hits',120],['hits+.4',330]],0,.95,r=[[0,0],['hits',0],['hits+.4',-7]]),CAR([[0,-900],['hits',-330],['hits+.5',-200]],0,.95,col='#F2C22E',num='0',dz=60)],[['cc0:whoosh-short','another',.7],['boom','hits',.9]],hit='hits'),
 sh('and',TR,mv([-380,340,1400,60,300,0,1250,-4],[0,340,1050,80,280,0,1250,3],.9),[['stage',{'x':330,'y':0,'w':330,'h':760,'col':'#C9CDD6','dz':-20}],CAR([[0,-500],['wall',10]],[[0,0],['wall',-30],['wall+.3',0]],1,r=[[0,0],['wall',-14],['wall+.3',-6]]),['smoke',{'x':120,'y':0,'n':12,'h':520,'v':[[0,0],['wall',0],['wall+.1',1]],'dz':50}]],[['cc0:dry-thud','wall',1],['crack','wall+.05',.6]],hit='wall'),
])
S.append([
 sh(None,BR,mv(c(-40,920,0,860,-14,2),c(0,955,0,470,0,0),1.2),[P('bw',0,[[0,'grab'],["it",'cross']],[[0,'angry'],['it','flat']],fx=[[0,'steam'],['it',None]])],[['cc0:stinger-serious-low','it',.5]],hit='it'),
 sh('this',BR,mv([360,440,1300,0,560,0,1250,4],[40,460,1050,0,580,0,1250,-2],1.7),[P('bw',-140,[[0,'shrug'],['serious','push']],[[0,'smug'],['serious','flat']])]+SCR(310,'lose'),[['cc0:back-nav','serious',.6]],hit='serious'),
 sh('peace',BR,mv(c(20,920,0,820,12,-2),c(0,945,0,560,0,2),.8),[P('bw',0,'wave','smug'),TX('PEACE OUT!',.05,170,'cap')],[['cc0:pop-1',.1,.8]],hit='out'),
 sh('click',DK,mv(c(0,60,0,700,-20,14),c(0,50,0,340,4,4),.5),[RAY,['pcmouse',{'x':0,'y':0,'s':1.9}]],[['cc0:click-sharp',.03,1]],hit='click'),
 sh('and#2',BR,mv([-320,420,1200,0,460,0,1250,-4],[0,440,1400,0,500,0,1250,1],1.2),[['chair',{'x':-120,'y':0,'s':1.0,'r':[[0,-6],[.4,5],[.8,-2],[1.2,0]]}]]+SCR(300,'off'),[['cc0:whoosh-soft',.05,.7]],hit='gone'),
])
S.append([
 sh(None,TR,mv([460,260,1500,0,240,0,1250,4],[-40,260,1150,0,260,0,1250,-2],.9),[CAR([[0,0],['car',0],['car+.05',5000]],0,1.05),['smoke',{'x':0,'y':0,'n':16,'h':420,'col':'#E8E4DA','v':[[0,0],['car',0],['car+.08',1]],'dz':60}],['sign',{'x':120,'y':-230,'s':'CREAM','px':84,'post':0,'dz':50,'pose':0} if 0 else {'x':[[0,120],['car',120],['car+.05',5000]],'y':-230,'s':'CREAM','px':84,'post':0,'dz':50}]],[['cc0:disappear','car',1]],hit='car'),
 sh('with',TD,mv([0,200,1500,0,220,0,1250,0],[0,200,1150,0,300,0,1250,0],1.2),[['sign',{'x':0,'y':[[0,-900],['logo',-60]],'s':'CREAM','px':130,'post':0,'r':[[0,-30],['logo',-8]]}]],[['cc0:dry-thud','logo',.9]],hit='logo'),
 sh('and',LR,mv([-420,420,1400,40,540,0,1250,-4],[0,440,1100,30,560,0,1250,2],2.3),[['sofa',{'x':-60,'y':0,'s':1.05,'dz':-150}],P('cl',-60,[[0,'sit'],['boss','stand'],['yells','yell']],[[0,'smug'],['boss','shock'],['yells','scream']],y=[[0,-70],['boss',-70],['boss+.12',0]],dz=20)],[['cc0:clock-tick','home',.5],['cc0:whoosh-short','boss',.7]],hit='yells'),
 sh("i'm",LR,mv(c(-20,930,0,760,-10,0),c(0,955,0,380,0,0),1.2),[P('cl',0,[[0,'point'],['cent','yell']],[[0,'angry'],['cent','scream']],fx='steam'),TX('$0','cent',330,'bad')],[['boom','cent',.8]],hit='cent'),
])
S.append([
 sh(None,ST2,mv([-380,260,1500,0,440,0,1250,-4],[40,260,1200,0,460,0,1250,2],1.8),[['house',{'x':190,'y':0,'s':1.3,'dz':-260}],P('k1',-190,'think','worry',s=.72),P('k2',20,'stand','sad',s=.62),P('cl',290,[[0,'stand'],['dad','cover']],[[0,'smug'],['dad','shy']],flip=1)],[['cc0:question','dad',.7]],hit='dad'),
 sh('where',ST2,mv(c(-30,640,0,900,14,-2),c(-10,660,0,520,0,-4),1.2),[P('k1',0,[[0,'shrug'],['go','eyes']],'shock',s=.72)],[['cc0:pop-2','car',.6]],hit='car'),
])
S.append([
 sh(None,OFF,mv([360,420,1300,0,560,0,1250,4],[20,440,1050,0,580,0,1250,-2],1.6),[P('cl',-60,[[0,'read'],['everybody','point']],[[0,'angry'],['everybody','smug']],hold=['smart',{'s':.32},'F'])],[['cc0:keyboard-typing-1s','writes',.9]],hit='everybody'),
 sh('bye',DK,mv(c(0,640,0,1300,14,2,1450,5),c(0,640,0,850,-2,0,1450,-1),1.2),[RAY,['smart',{'x':0,'y':-640,'z':1.9,'col':'#3FA05A','s':1.9}],['text',{'s':'BYE BYE,','x':0,'y':-800,'px':120,'col':'cream','at':.05,'pop':1,'dz':40}],['text',{'s':'BUBBA.','x':0,'y':-640,'px':150,'col':'cap','at':'bubba','pop':1,'dz':40}]],[['cc0:notification-2',.05,.9],['cc0:send-whoosh-up','bubba',.6]],hit='bubba'),
 sh("we're",BR,mv([-340,440,1250,0,580,0,1250,-4],[0,460,960,0,600,0,1250,2],1.7),[P('bw',0,[[0,'read'],['drivers','eyes']],[[0,'flat'],['drivers','shock']],hold=['smart',{'s':.32},'F'])],[['cc0:tick-soft','drivers',.7]],hit='drivers'),
 sh('not',DK,mv(c(0,480,0,1300,0,0,1450,-8),c(0,480,0,1000,0,0,1450,2),.7),[RAY,['stage',{'x':0,'y':-300,'w':640,'h':330,'col':'#C2322B'}],['text',{'s':'QUITTER','x':0,'y':-470,'px':150,'col':'cream','dz':70}]],[['cc0:stamp-thud','quitters',1]],hit='quitters'),
])
S.append([
 sh(None,BR,mv(c(-20,900,0,820,-10,0),c(0,940,0,560,0,2),1),[P('bw',0,[[0,'cover'],['laughs','cheer']],[[0,'happy'],['laughs','happy']])],[['cc0:stinger-steel-drums-short','laughs',.6]],hit='laughs'),
 sh('he',BR,mv([320,440,1200,0,560,0,1250,4],[20,460,980,0,580,0,1250,-2],2),[P('bw',-80,[[0,'read'],['ruined','smug' if 0 else 'point']],[[0,'smug'],['ruined','happy']],hold=['smart',{'s':.32},'F'])]+SCR(320,'off'),[['cc0:keyboard-typing-1s','writes',.9]],hit='day'),
 sh('a',BR,mv(c(30,930,0,700,10,0),c(0,955,0,420,0,-3),1),[P('bw',0,'arms','yell'),TX('A VIDEO GAME!','video#2',150,'cap')],[['cc0:question','game#2',.8]],hit='game#2'),
 sh('one',DK,mv(c(0,60,0,620,-16,14),c(0,50,0,360,4,4),.5),[RAY,['pcmouse',{'x':0,'y':0,'s':1.9}]],[['cc0:click-sharp','click',1]],hit='click'),
 sh('one#2',TR,mv([360,280,1400,0,260,0,1250,4],[0,280,1100,0,260,0,1250,-2],1),[CAR([[0,0],['gone',0],['gone+.45',1500]],0,1.0,dz=0),['sign',{'x':[[0,120],['gone',120],['gone+.45',1620]],'y':-220,'s':'CREAM','px':84,'post':0,'dz':50}]],[['cc0:pop-1','sponsor',.7],['cc0:whoosh-short','gone',.9]],hit='gone'),
 sh('and',DK,mv(c(0,240,0,1050,18,6),c(0,200,0,640,-6,0),1.6),[RAY,JAR(0,0,1.35),TX('FOR PAIN','pain',220,'cap')],[['cc0:bell-ding','pain',.6]],hit='pain'),
 sh('he#2',BR,mv(c(-20,900,0,820,-10,0),c(0,940,0,520,0,2),1.3),[P('bw',-70,[[0,'stand'],['some','shrug']],[[0,'hurt'],['some','smug']],hold=['jar',{'s':'CREAM','z':.42},'F'])],[['cc0:stinger-sax-short','some',.7]],hit='some'),
])
cast=castof('bc-quit-s2')
cast.update({'bw':{**cast['bw'],'s':1,'hv':2},'cl':{**cast['sp'],'s':1,'hv':6,'stache':1},'f1':{**cast['f1'],'hv':4,'s':1},'k1':{'base':'kid','c1':'#FF8A3A','skin':0,'hairc':1,'hv':3},'k2':{'base':'kid','c1':'#E86AA6','skin':0,'hairc':2,'hv':0,'long':1}})
done('bc-quit-s2',S,cast,'tension')
