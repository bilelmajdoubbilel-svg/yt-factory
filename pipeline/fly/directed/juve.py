from lib import *
PI={'place':'pitch','time':'day'}; PN={'place':'pitch','time':'night'}; ST={'place':'street','time':'morning'}; KI={'place':'room','wall':'#A9764A','floor':'#6B4630'}; CLUB={'place':'room','wall':'#8A7A5A','floor':'#5A4030','window':1}; DK={'place':'dark'}; MUD={'place':'pitch','time':'grey'}
SZ={'boy':.7,'girl':.7}
P=lambda n,x,pose,face,**k:[n,{'x':x,'s':SZ.get(n,1),'pose':pose,'face':face,**k}]
BL=lambda **k:['ball',{'kind':'soccer','size':54,**k}]
S=[]
S.append([
 sh(None,PI,mv([-520,200,1500,-60,620,0,1250,-5],[260,260,1350,40,640,0,1250,3],1.7),[P('p3',-340,'hips','smug'),P('p1',0,'cross','smug',dz=30),P('p2',340,'hips','smug',flip=1)],[['cc0:stinger-pizzicato-short',.05,.6]],hit='pink'),
 sh('with',PI,mv(c(0,900,0,700,-14,2),c(0,900,0,470,-4,0),1.1),[P('p1',0,[[0,'stand'],['tie','hips']],[[0,'flat'],['tie','happy']])],[['cc0:zip',0,0]][:0]+[['cc0:pop-1','tie',.6]],hit='tie'),
 sh('and',PI,mv([300,1700,1300,0,360,-100,1250,6],[100,1350,1300,0,460,-100,1250,-3],1.9),[P('p1',0,'stand','shy',dz=200),['crowd',{'x':0,'y':0,'dz':-330,'n':7}],P('boy',-340,'point','happy',dz=60),P('girl',340,'point','happy',flip=1,dz=60)],[['crowd','half',.5],['cc0:pop-2','world',.4]]),
 sh('just',PI,mv(c(0,940,0,620,12,2),c(0,960,0,400,3,0),1.3),[P('p1',0,'shrug','shy')],[['cc0:question','like',.5]],hit='this'),
])
S.append([
 sh(None,ST,mv([-600,1100,1500,0,520,0,1250,5],[-250,760,1250,0,560,0,1250,-2],1.5),[P('s1',-300,'read','focus'),P('s2',20,'think','flat',dz=-40),P('s3',330,'stand','happy',flip=1)],[['cc0:bell-ding',.05,.5]]),
 sh('a',ST,mv([0,1900,900,0,380,0,1250,-7],[60,1500,950,0,440,0,1250,5],1.6),[P('s1',-330,'cheer','happy'),P('s2',0,'up','yell',dz=-60),P('s3',330,'cheer','happy',flip=1),BL(x=0,y=[[0,-60],['club',-1000]],spin=4,dz=120)],[['cc0:success-1','club',.6]],hit='club'),
 sh('they',ST,mv(c(0,820,0,900,-20,4),c(0,880,0,680,-8,2),1.2),[P('s2',0,'shrug','sad'),['coin',{'x':[[0,150],['money',260]],'y':[[0,-520],['money',-20]],'size':34,'a':'1'}]],[['cc0:coin-drop','no',.7]],hit='money'),
 sh('so',KI,mv(c(40,700,0,1250,26,5),c(20,740,0,980,12,3),2),[P('mum',-190,[[0,'scrub'],['shirts','up']],[[0,'focus'],['shirts','happy']]),['shirt',{'x':230,'y':-420,'s':1,'col':'#F29AB8','pop':1,'at':'sews'}]],[['cc0:drag-item','sews',.4],['cc0:success-chime','shirts',.5]],hit='shirts'),
])
wash=lambda sz:[P('p2' if sz else 'f2',-150,'scrub','focus'),['bucket',{'x':60,'y':20,'s':1.1,'dz':40}],['smoke',{'x':70,'y':-240,'h':420,'w':200,'size':34,'col':'#DDF2FF'}]]
S.append([
 sh(None,KI,mv(c(0,640,0,1250,0,2),c(0,640,0,820,-8,0),1.2),[['shirt',{'x':0,'y':-400,'s':1.7,'col':'#F29AB8','sway':1}]],[['cc0:paper-rip','thin',.6]],hit='thin'),
 sh('they',MUD,mv([-420,160,900,-60,520,0,1200,-6],[-200,120,820,0,540,0,1200,4],.7),[P('p1',-60,'kick','yell'),BL(fly=[.1,.7,[60,-60],[1100,-900],60],trail=1)],[['cc0:dry-thud',.1,.7]]),
 sh('they#2',KI,mv(c(-40,560,0,1000,18,14),c(-40,560,0,880,8,12),.7),wash(1),[['cc0:drag-item',0,.6]]),
 sh('they#3',MUD,mv([420,1300,900,0,420,0,1200,6],[260,1100,860,0,440,0,1200,-4],.7),[P('f1',-190,'dive','focus',dz=40),P('f2',240,'slap','yell',flip=1),BL(x=120,y=-50,spin=6)],[['cc0:dry-thud',.1,.7]]),
 sh('they#4',KI,mv(c(-40,560,0,820,-20,10),c(-40,560,0,700,-10,8),.7),wash(0),[['cc0:drag-item',0,.6]]),
 sh('and',PI,mv([-300,120,1000,0,640,0,1250,4],[-80,140,820,0,720,0,1250,-2],1.5),[P('f1',-200,[[0,'down'],['gone','omg']],[[0,'flat'],['gone','shock']]),P('f2',210,[[0,'down'],['gone','cover']],[[0,'worry'],['gone','shy']],flip=1,fx=0)],[['cc0:disappear','gone',.7]],hit='gone'),
])
S.append([
 sh(None,MUD,mv(c(0,900,0,900,-22,-4),c(0,950,0,480,-6,-2),1.4),[P('sav',0,[[0,'eyes'],['says','yell']],[[0,'shock'],['says','yell']])],[['cc0:stinger-hit-short','says',.5]],hit='says'),
 sh('we',MUD,mv([-700,420,1000,-420,560,0,1250,-4],[600,420,1000,380,560,0,1250,4],2),[P('w1',-460,'sad','hurt'),P('w2',-120,'kneel','tired',dz=60),P('w3',210,'stand','hurt'),P('w1b',520,'sad','sad',flip=1),['smoke',{'x':-300,'y':0,'dz':-200,'h':500,'w':300}],['smoke',{'x':400,'y':0,'dz':-200,'h':500,'w':300}]],[['cc0:stinger-serious-low',0,.6]],hit='survivors'),
 sh('so',CLUB,mv([420,1500,700,-20,620,0,1250,8],[240,1150,760,0,660,0,1250,-2],1.7),[P('sav',-150,'read','focus'),['paper',{'x':200,'y':-600,'w':420,'h':460,'top':'DEAR ENGLAND','head':'HELP!','px':120,'rows':3,'at':'letter','pop':1}]],[['cc0:pencil-write',0,.7],['cc0:paper-handle-1','letter',.5]]),
 sh('send',{'place':'sea','time':'day'},mv([-500,500,1500,0,560,0,1250,-5],[300,420,1300,0,520,0,1250,3],1.4),[['ship',{'x':[[0,-420],[1.5,120]],'y':-20,'s':1}]],[['cc0:whoosh-long-2s',0,.5]]),
 sh('and',CLUB,mv(c(0,760,0,1250,-14,3),c(0,800,0,1050,-4,2),1.7),[P('f1',-210,'think','happy'),P('f2',210,'eyes','happy',flip=1),['thought',{'x':20,'y':-1270,'w':460,'h':300}],['shirt',{'x':570,'y':510,'s':.46,'ui':1,'col':'#D8262E','at':'red','pop':1}]],[['cc0:swell-soft-3s',0,.5],['cc0:success-bell','red',.5]],hit='red'),
])
cal=lambda b,t,**k:['calendar',{'x':0,'y':-1010,'s':.8,'top':t,'big':b,'dz':-90,**k}]
S.append([
 sh(None,CLUB,mv([0,560,1500,0,640,0,1300,0],[0,560,1440,0,640,0,1300,0],1.2),[cal('1','WEEK'),P('f1',-270,[[0,'eyes'],['nothing','shrug']],'happy'),P('f2',270,'stand','happy',flip=1)],[['cc0:clock-tick',.05,.7],['cc0:clock-tick',.5,.6]]),
 sh('two',CLUB,mv([0,560,1420,0,640,0,1300,0],[0,560,1360,0,640,0,1300,0],1.2),[cal('2','WEEKS'),P('f1',-270,'sit','tired'),P('f2',270,'think','worry',flip=1,fx=0)],[['cc0:clock-tick',.05,.7],['cc0:clock-tick',.5,.6]]),
 sh('almost',CLUB,mv([0,560,1340,0,640,0,1300,0],[0,560,1220,0,640,0,1300,0],1),[cal('4','WEEKS'),P('fb1',-270,'sit','sleep'),P('fb2',270,'sit','sleep',flip=1)],[['cc0:clock-tick',.05,.7],['cc0:impact-soft-1','month',.5]],hit='month'),
 sh('then',CLUB,mv([-60,120,1100,0,560,0,1250,4],[0,110,900,0,620,0,1250,-3],1.5),[['door',{'x':0,'y':0,'dz':-60,'open':.1,'in':'#FFF3C4'}],P('sav',0,[[0,'stand'],['box','hold']],[[0,'flat'],['box','smug']]),['parcel',{'x':60,'y':-420,'s':.75,'dz':30,'at':'walks'}]],[['cc0:impact-wood-light',.1,.7],['cc0:stinger-hit-short','box',.5]],hit='box'),
 sh('they',CLUB,mv([0,2000,900,0,260,0,1200,-10],[60,1700,900,0,300,0,1200,8],1.1),[['parcel',{'x':0,'y':0,'s':.9}],['fb1',{'x':[[0,-900],[.8,-300]],'s':1,'pose':'run','face':'happy'}],['fb2',{'x':[[0,900],[.8,300]],'s':1,'flip':1,'pose':'run','face':'happy'}],['f1',{'x':[[0,-500],[.8,-90]],'dz':-260,'s':1,'pose':'run','face':'happy'}]],[['cc0:whoosh-medium-1s',0,.6]]),
 sh('they#2',CLUB,mv([-40,150,640,0,900,-40,1000,-6],[40,150,520,0,900,-40,1000,5],1.7),[P('fb1',-330,'down','happy',dz=-60),P('fb2',330,'down','happy',flip=1,dz=-60),P('sav',0,'down','smug',dz=-200)],[['cc0:paper-rip',.1,.8],['cc0:riser-short-2s','and',.5]],hit='open'),
])
S.append([
 sh(None,DK,mv(c(0,640,0,1400,0,0),c(0,640,0,900,0,0),.6),[['rays',{}],['shirt',{'x':0,'y':-400,'s':1.7,'col':'#26232F'}]],[['boom',.05,.8]],hit='black'),
 sh('and',DK,mv(c(0,640,0,1300,0,0,1450,5),c(0,640,0,850,0,0,1450,-3),1.2),[['rays',{}],['shirt',{'x':0,'y':-400,'s':1.7,'col':'#F4F6FB','stripes':['#26232F',56,.5]}]],[['boom',.05,.8],['cc0:stinger-serious-low','stripes',.6]],hit='stripes'),
 sh('it',{'place':'road','time':'grey'},mv([-420,420,1100,-100,560,0,1250,3],[200,380,1050,60,580,0,1250,-2],1.4),[P('j1',-300,'sad','sad'),P('j2',0,'sad','sad',dz=40),P('j1b',300,'sad','sad',flip=1),['rain',{}]],[['cc0:stinger-calm-pad',0,.6]],hit='funeral'),
 sh('the',CLUB,mv([-500,900,760,0,760,0,1200,-7],[300,880,820,0,760,0,1200,4],1.2),[P('fb1',-260,'omg','shock'),P('f2',30,'cover','shock',dz=60,fx=0),P('f1',300,'omg','shock',flip=1,fx=0)],[['cc0:question','shocked',.5]],hit='shocked'),
 sh('some',CLUB,mv(c(0,760,0,1150,18,5),c(0,800,0,900,8,3),1.8),[P('fb1',-190,'yell','yell',fx='red+steam'),P('sav',220,'shrug','shy',flip=1,dz=-30),['bubble',{'s':'#?!*!','x':-60,'y':-1180,'px':130,'at':'swear','pop':1}]],[['cc0:error-buzz-soft','swear',.7]],hit='swear'),
])
S.append([
 sh(None,CLUB,mv(c(0,520,0,1300,-20,10),c(0,560,0,1080,-8,7),1.4),[['parcel',{'x':160,'y':0,'s':1}],P('f1',-180,[[0,'think'],['back','shrug']],'flat')],[['cc0:drop-item','back',.5]]),
 sh('they',CLUB,mv([-240,180,900,0,620,0,1250,4],[-60,220,860,0,680,0,1250,-2],1),[P('j1',-190,'down','flat'),P('j2',200,'hips','flat',flip=1)],[['cc0:pop-large',0,0]][:0]+[['cc0:pop-2','on',.6]],hit='on'),
 sh('and',PI,mv([600,160,900,120,560,0,1200,6],[320,140,860,120,560,0,1200,-5],1.3),[P('j1',-60,[[0,'run'],['win','kick']],'yell'),BL(trail=1,fly=['win','end',[60,-60],[1300,-1000],60],at='start')],[['cc0:dry-thud','win',.9],['crowd','win',.7]],hit='win'),
 sh('until',PN,mv([0,300,900,0,560,0,1250,-3],[0,1000,1700,0,640,0,1250,2],2.4),[P('j2',0,'arms','yell',dz=60)]+[['trophy',{'x':x,'y':0,'s':.85,'dz':z,'at':a,'pop':1}] for x,z,a in ((-300,60,0),(300,60,.15),(-480,-120,'club'),(480,-120,'club'),(-190,-200,'italy'),(190,-200,'italy'),(-640,60,'more'),(640,60,'more'))]+[['confetti',{'at':'more'}]],[['cc0:success-bell',0,.5],['cc0:success-bell','club',.5],['cc0:success-bell','italy',.5],['cc0:stinger-win-brass','more',.5],['crowd','titles',.7]],hit='titles'),
])
S.append([
 sh(None,CLUB,mv(c(0,560,0,1300,-16,3),c(0,600,0,860,-4,1),1.8),[['shirt',{'x':0,'y':-400,'s':1.5,'col':'#F4F6FB','stripes':['#26232F',56,.5],'sway':1}]],[['cc0:swell-soft-3s',0,.5]]),
 sh('is',PN,mv([-700,700,1200,-260,560,0,1250,5],[600,560,1200,220,600,0,1250,-3],2),[P('girl',-430,'cheer','happy',dz=80),P('j3',-160,'cheer','yell'),P('j4',150,'cheer','yell',flip=1),P('boy',430,'cheer','happy',flip=1,dz=80),['confetti',{}]],[['crowd',0,.8]],hit='famous'),
 sh('and',PN,mv(c(0,930,0,620,18,1),c(0,960,0,420,6,0),1.1),[P('now',0,'cross','smug')],[['cc0:reverse-cymbal-2s',0,.5]]),
 sh("it's",PN,mv([-420,200,1500,-60,620,0,1250,-6],[60,170,1320,0,640,0,1250,0],1.6),[P('j1',-340,'hips','smug'),P('now',0,'cross','smug',dz=30),P('j2',340,'hips','smug',flip=1),['confetti',{'at':'juventus'}]],[['boom','juventus',.9],['crowd','juventus',.9]],hit='juventus'),
])
o=json.load(open(R+F['st-juve-s2']+'1.json')); cast=o['cast']; f1=cast['f1']; st={k:v for k,v in cast['j1'].items()}
cast.update({'p3':{**cast['p1'],'stache':0,'hairc':3,'skin':0},'s1':{'base':'man','c1':'#6A7A9A','hat':'flat','hairc':0},'s2':{'base':'man','c1':'#A9764A','hairc':1},'s3':{'base':'man','c1':'#5A7A5A','hat':'flat','hairc':3},'mum':{'base':'woman','c1':'#7A5A8A','hat':'bun','hairc':5},
 'fb1':{**f1,'stache':1,'hairc':0},'fb2':{**cast['f2'],'stache':1},'w1':{**f1,'marks':'plaster','c1':'#C9B9A8'},'w2':{**cast['f2'],'marks':'stitches','c1':'#C9B9A8'},'w3':{**f1,'stache':0,'hairc':3,'marks':'nose','c1':'#C9B9A8'},'w1b':{**cast['f2'],'hairc':2,'marks':'plaster','c1':'#C9B9A8'},'j1b':{**st,'hairc':3,'stache':0},
 'boy':{'base':'kid','c1':'#F4F6FB','vstripes':['#26232F',44,.5],'skin':1,'hairc':1},'girl':{'base':'kid','c1':'#F4F6FB','vstripes':['#26232F',44,.5],'skin':3,'hairc':1,'long':2,'hv':0},'j3':{'base':'man','c1':'#F4F6FB','vstripes':['#26232F',44,.5],'skin':4,'hairc':1},'j4':{'base':'woman','c1':'#F4F6FB','vstripes':['#26232F',44,.5],'skin':2,'hairc':1,'long':2,'hv':0}})

for k,h in (('p1',2),('f1',2),('fb1',2),('j1',2),('now',3),('w1',2),('p2',0),('f2',0),('fb2',0),('j2',0),('s2',0),('w1b',0),('p3',4),('sav',4),('j1b',4),('w2',3)): cast[k]['hv']=h
th=o['thumbnail']; th={**th,'words':[['PINK TEAM','white'],['WITH A TIE?!','yellow']]}
D={'mood':'bright','cast':cast,'draw':{'nohook':1},'thumbnail':th}
if __name__=='__main__': print(save('st-juve-s2',S,**D),sum(map(len,S)),'shots')
