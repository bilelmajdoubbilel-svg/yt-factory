from lib import *
RM={'place':'room','wall':'#3B4A6E','floor':'#2A2E48','time':'night'}; FARM={'place':'farm','time':'morning'}; OFF={'place':'office','time':'day'}; FD={'place':'gridiron','time':'day'}; FN={'place':'gridiron','time':'night'}; SN={'place':'gridiron','time':'grey'}; DK={'place':'dark'}; KIT={'place':'room','wall':'#9A7A52','floor':'#6B4A34'}
SZ={'big':1.2,'dad':.98,'al':1.2,'wy':1.16}
P=lambda n,x,pose,face,**k:[n,{'x':x,'s':SZ.get(n,1),'pose':pose,'face':face,**k}]
FB=lambda **k:['ball',{'kind':'football','size':50,**k}]
EN=lambda x,y,s=.7,**k:['envelope',{'x':x,'y':y,'s':s,**k}]
import random; rnd=random.Random(7)
pile=[EN(rnd.randint(-640,640),-40-rnd.randint(0,1)*70-rnd.randint(0,30),.62,r=rnd.randint(-40,40),dz=rnd.randint(-260,-60)) for _ in range(26)]
rain=lambda n=16,t0=0:[EN(rnd.randint(-560,560),[[0,-1900-rnd.randint(0,700)],[round(1.0+rnd.random()*.9,2),-60]],.6,r=[[0,rnd.randint(-90,90)],[1.6,rnd.randint(-30,30)]],dz=rnd.randint(-260,120)) for _ in range(n)]
DESK=lambda x=0,dz=30:[['table',{'x':x,'y':20,'w':560,'h':300,'dz':dz}],['laptop',{'x':x,'y':-290,'s':.8,'dz':dz+4,'s2':0}]]
S=[]
S.append([
 sh(None,RM,mv([-420,900,1500,-20,560,0,1250,-6],[40,640,1300,0,560,0,1250,2],1.9),pile+[P('big',-40,'hold','focus',s=1.05,dz=-40)]+DESK(60)+rain(12),[['cc0:keyboard-typing-fast-4s',.02,.8],['cc0:paper-shuffle','thousand',.8]],hit='thousand'),
 sh('and',RM,mv(c(0,930,0,900,20,-2),c(0,960,0,480,6,0),2),[P('big',0,[[0,'eyes'],['be','point']],[[0,'focus'],['be','yell']],s=1.05,fx=0),EN(-300,-980,.6,r=-12,at='same',pop=1,dz=40),EN(310,-1010,.6,r=14,at='thing',pop=1,dz=40)],[['cc0:pop-1','same',.5],['cc0:pop-2','thing',.5],['cc0:stinger-hit-short','quarterback',.5]],hit='quarterback'),
])
S.append([
 sh(None,FARM,mv([-700,260,1500,-100,560,0,1250,5],[-260,300,1250,0,560,0,1250,-3],1.7),[['tractor',{'x':300,'y':0,'s':1.1,'dz':-120}],P('kid',-160,[[0,'lift'],['farm','up']],'happy',hold=['ball',{'kind':'football','size':50},'F']),['cow',{'x':-520,'y':0,'s':.8,'dz':-200}]],[['cc0:bell-ding',.05,.4]]),
 sh("he's",FARM,mv([0,120,900,0,820,0,1200,-4],[0,110,800,0,860,0,1200,2],1.7),[['kid',{'x':0,'s':[[0,.95],['tall',1.1]],'pose':[[0,'stand'],['thin','shrug']],'face':[[0,'happy'],['thin','shy']]}]],[['cc0:whoosh-reverse-1s','tall',.5],['cc0:zip',0,0]][:1]+[['cc0:pop-1','thin',.6]],hit='thin'),
 sh('and',KIT,mv([300,1500,800,60,560,0,1250,8],[180,1150,800,40,600,0,1250,-2],2.2),[P('kid',-190,'eyes','happy',s=1.05),['table',{'x':190,'y':20,'w':420,'h':300,'dz':20}],['phone',{'x':190,'y':-290,'s':.8,'dz':22}]],[['cc0:swell-soft-3s',0,.5]]),
 sh('nothing',KIT,mv(c(190,420,0,640,8,2),c(190,400,0,420,2,0),1),[['table',{'x':190,'y':20,'w':420,'h':300}],['phone',{'x':190,'y':-290,'s':.8,'dz':22}],['cobweb',{'x':1080,'y':0,'s':1.5,'ui':1}]],[['cc0:error-4',.05,.6]],hit='nothing'),
])
S.append([
 sh(None,OFF,mv([-240,240,1160,0,640,0,1250,-4],[-100,260,1150,0,660,0,1250,2],1.9),[P('dad',-220,[[0,'wave'],['asks','point']],'happy'),P('co',220,'cross','flat',flip=1,dz=-20)],[['cc0:bell-ding','asks',.5]]),
 sh('and',OFF,mv(c(0,930,0,900,-18,-3),c(0,960,0,430,-4,-1),2),[P('co',0,[[0,'think'],['not','shrug']],[[0,'focus'],['not','flat']],fx=0)],[['cc0:tick-soft',.2,.6]]),
 sh('right',DK,mv(c(0,700,0,1400,0,0,1450,9),c(0,700,0,950,0,0,1450,-3),1),[['rays',{}],P('kid',0,'sad','sad',s=1.05,fx='gloom'),['cross',{'x':0,'y':-560,'s':1.3,'dz':60,'at':'fit','pop':1}]],[['cc0:error-buzz-soft','fit',.8]],hit='fit'),
])
S.append([
 sh(None,FD,mv([600,800,1700,0,480,0,1250,5],[260,560,1400,0,540,0,1250,-2],1.5),[P('kid',0,'walk','worry',s=.95),['stage',{'x':330,'y':0,'w':300,'h':150,'col':'#7A5230','s':'TINY','px':80,'dz':-120}]],[['cc0:pop-1','tiny',.6]],hit='tiny'),
 sh('and',FD,mv([0,160,1000,0,640,0,1200,-5],[0,90,1050,0,820,0,1200,4],1.6),[['big',{'x':0,'s':[[0,.82],['grows',1.02],['grows+.3',1.0]],'pose':'stand','face':[[0,'flat'],['grows','shock']],'shake':['grows',8,.5]}]],[['cc0:whoosh-reverse-1s','grows',.7]],hit='grows'),
 sh('two',FD,mv([0,90,1050,0,820,0,1200,4],[0,70,1000,0,900,0,1200,-3],1.2),[['big',{'x':0,'s':[[0,1.0],['inches',1.14],['inches+.3',1.1]],'pose':[[0,'stand'],['inches','eyes']],'face':'happy'}],['num',{'v':[[0,0],['inches',2]],'fmt':'+# INCHES','y':-1240,'px':150,'col':'good'}]],[['cc0:pop-2','inches',.7]],hit='inches'),
 sh('fifty-eight',FD,mv([0,70,1000,0,900,0,1200,-3],[0,50,900,0,980,0,1200,3],1.7),[['big',{'x':0,'s':[[0,1.1],['pounds',1.3],['pounds+.3',1.24]],'pose':[[0,'stand'],['pounds','arms']],'face':[[0,'focus'],['pounds','yell']],'shake':['pounds',12,.4]}],['num',{'v':[[0,0],['pounds',58]],'fmt':'+# POUNDS','y':-1330,'px':150,'col':'good'}]],[['cc0:calculator-keys',.05,.5],['boom','pounds',.8]],hit='pounds'),
 sh('and#2',KIT,mv([420,1300,800,120,440,0,1250,-6],[300,1000,800,140,480,0,1250,2],2),[P('big',-200,[[0,'eyes'],['silent','sit']],[[0,'worry'],['silent','sad']],s=1.05),['table',{'x':210,'y':20,'w':420,'h':300,'dz':20}],['phone',{'x':210,'y':-290,'s':.8,'dz':22}]],[['cc0:clock-tick','phone',.6],['cc0:clock-tick','still',.6],['cc0:clock-tick','silent',.6]],hit='silent'),
])
S.append([
 sh(None,RM,mv(c(0,640,0,1500,24,8),c(20,700,0,1100,8,4),1.3),[P('big',-40,[[0,'think'],['laptop','hold']],[[0,'angry'],['laptop','focus']],s=1.05,dz=-40)]+DESK(60),[['cc0:book-open','opens',.6]],hit='laptop'),
 sh('every',DK,mv([-900,700,1400,-420,640,0,1250,0],[800,700,1400,340,640,0,1250,0],1.5),[['rays',{}]]+[P(n,x,'cross','flat',dz=z) for n,x,z in (('co',-760,0),('co2',-440,40),('co3',-110,0),('co4',220,40),('co5',540,0),('co6',860,40))],[['cc0:tick-soft',.1,.7],['cc0:tick-soft',.45,.7],['cc0:tick-soft',.8,.7]]),
 sh('every#2',DK,mv([900,700,1600,420,640,0,1250,0],[-900,760,1800,-340,640,0,1250,0],1.1),[['rays',{}]]+[P(n,x,'cross','flat',dz=z,flip=1) for n,x,z in (('co4',-900,0),('co5',-600,40),('co6',-300,0),('co',0,40),('co2',300,0),('co3',600,40),('as1',-750,-300),('as2',-450,-300),('as1',-150,-300),('as2',150,-300),('as1',450,-300))],[['cc0:tick-soft',.1,.7],['cc0:tick-soft',.35,.7],['cc0:tick-soft',.6,.7]]),
 sh('one',RM,mv([0,300,900,0,900,0,1250,-8],[0,560,1700,0,760,0,1250,2],1.4),[P('big',-40,'arms','yell',s=1.05,dz=-40)]+DESK(60)+[EN([[0,rnd.randint(-120,160)],[1.3,rnd.randint(-1100,1100)]],[[0,-420],[1.3,rnd.randint(-1700,-700)]],.6,r=[[0,0],[1.3,rnd.randint(-200,200)]],dz=[[0,20],[1.3,rnd.randint(-200,300)]]) for _ in range(20)],[['cc0:paper-shuffle',.02,.9],['cc0:whoosh-long-2s',.05,.6]],hit='thousand'),
 sh('only',RM,mv(c(60,820,0,1100,-14,6),c(60,820,0,860,-4,3),1.6),[P('big',-140,[[0,'eyes'],['write','read']],[[0,'worry'],['write','sad']],s=1.05,dz=-40)]+DESK(60)+[EN(230+70*i,-420-46*i,.5,r=-14+12*i,dz=50,at=a,pop=1) for i,a in enumerate(('handful','write','back'))],[['cc0:notification-1','handful',.6],['cc0:notification-1','write',.5],['cc0:notification-1','back',.5]],hit='handful'),
])
S.append([
 sh(None,OFF,mv([240,360,1160,0,600,0,1250,4],[80,320,1150,0,620,0,1250,-3],2.1),[P('co',-230,[[0,'hips'],['took','up']],'happy'),P('riv',200,[[0,'stand'],['quarterback','wave']],'happy',flip=1,at='took',pop=1,s=.86)],[['cc0:pop-1','took',.6]],hit='quarterback'),
 sh('a',OFF,mv([-60,120,1000,40,620,0,1200,-5],[40,120,900,40,640,0,1200,3],1.1),[P('riv',200,'hips','smug',flip=1,s=.8),P('big',-210,[[0,'stand'],['smaller','omg']],[[0,'flat'],['smaller','shock']])],[['cc0:question','smaller',.6]],hit='smaller'),
 sh('josh',RM,mv(c(-40,880,0,880,-16,2),c(-40,920,0,560,-4,0),1.9),[P('big',-60,'hold','angry',s=1.05,dz=-40,fx='steam')]+DESK(60),[['cc0:keyboard-typing-1s',.1,.8],['cc0:question','seventy',.6]],hit='seventy'),
 sh('and#2',OFF,mv(c(0,900,0,1050,18,2),c(0,940,0,620,6,0),1.7),[P('co',0,[[0,'phone'],['got','hips']],[[0,'flat'],['guy','smug']])],[['cc0:notification-2',.1,.6]]),
 sh('good',OFF,mv(c(0,950,0,520,-8,0),c(0,970,0,360,0,0),1.1),[P('co',0,'wave','smug')],[['cc0:stinger-sax-short','luck',.6]],hit='luck'),
])
S.append([
 sh(None,RM,mv(c(0,760,0,1300,20,5),c(0,800,0,950,6,2),1.4),[P('big',-60,[[0,'eyes'],['yes','arms']],[[0,'worry'],['yes','yell']],s=1.05),EN(-300,-900,.8,seal='#3FA84E',at='two',pop=1,dz=40),EN(320,-900,.8,seal='#F5B921',at='schools',pop=1,dz=40)],[['cc0:success-1','yes',.7]],hit='yes'),
 sh('he',{'place':'road','time':'day'},mv([-600,260,1500,0,420,0,1250,4],[300,260,1500,0,420,0,1250,-2],1),[['car',{'x':[[0,-420],[1,420]],'y':0,'s':1.1}],['smoke',{'x':[[0,-640],[1,180]],'y':0,'h':160,'w':200,'size':40,'col':'#C9B48E'}]],[['cc0:whoosh-medium-1s',.02,.7]]),
 sh('so',RM,mv([-200,700,1300,-60,800,0,1250,-3],[-160,820,900,-60,860,0,1250,3],1.7),[P('big',-60,[[0,'happy'],['takes','grab']][:0] or [[0,'stand'],['takes','omg']],[[0,'happy'],['takes','shock']],s=1.05),EN(320,-900,.8,seal='#F5B921',dz=40),['envelope',{'x':[[0,-300],['takes',-300],['back',-1500]],'y':[[0,-900],['takes',-900],['back',-1500]],'s':.8,'seal':'#3FA84E','dz':40,'r':[[0,0],['takes',0],['back',-160]]}]],[['cc0:whoosh-reverse-1s','takes',.9],['cc0:disappear','back',.6]],hit='back'),
 sh('one#3',RM,mv([0,1900,900,0,200,0,1250,8],[0,1500,900,0,240,0,1250,-2],1.1),pile+[P('big',0,'down','tired',s=1.05,dz=-40)],[['cc0:paper-crumple',.05,.7]]),
 sh('one#4',DK,mv(c(0,640,0,1300,0,0,1450,-5),c(0,640,0,700,0,0,1450,2),.9),[['rays',{}],EN(0,-640,2.2,seal='#F5B921')],[['cc0:success-bell','yes#2',.7]],hit='yes#2'),
 sh('wyoming',SN,mv([-420,120,1200,0,640,0,1250,5],[-120,100,900,0,760,0,1250,-3],1),[P('wy',0,[[0,'hips'],[.4,'throw']],'smug',hold=['ball',{'kind':'football','size':50},'F']),['snow',{}]],[['cc0:stinger-energetic-hit',.02,.7]],hit='wyoming'),
])
S.append([
 sh(None,{'place':'hall'},mv(c(0,620,0,1500,-26,5),c(0,760,0,1050,-10,3),1.5),[P('al',0,[[0,'wave'],['seventh','arms']],'happy'),['confetti',{'at':'picks'}],['camera',{'x':420,'y':-420,'z':.8,'dz':120,'flip':1}]],[['cc0:success-1','picks',.5],['crowd','seventh',.5]],hit='seventh'),
 sh('and',FN,mv([600,160,1000,60,640,0,1200,6],[300,120,820,40,720,0,1200,-4],1.4),[P('al',-60,[[0,'run'],['twenty-four' if 0 else '2024','throw']],'yell',hold=['ball',{'kind':'football','size':50,'to':'2024'},'F']),FB(trail=1,spin=9,fly=['2024','he',[120,-900],[1100,-1700],140],at='2024')],[['cc0:'+W,'2024',.8]]),
 sh('he',FN,mv([-600,100,1300,0,700,0,1250,-6],[0,90,950,0,820,0,1250,3],2.6),[P('al',0,[[0,'stand'],['most','lift']],[[0,'smug'],['valuable','yell']]),['trophy',{'x':14,'y':-900,'s':.62,'dz':10,'at':'most'}],['confetti',{'at':'valuable'}],P('fan',-420,'cheer','happy',dz=-120,at='valuable',pop=1),P('fan2',420,'cheer','happy',flip=1,dz=-120,at='player',pop=1)],[['cc0:riser-short-2s',0,.5],['cc0:stinger-fanfare-short','valuable',.8],['crowd','valuable',.9]],hit='valuable'),
 sh('so',OFF,mv(c(0,820,0,1200,-20,2),c(0,900,0,760,-6,0),1.7),[P('co',0,[[0,'eyes'],['guy','cover']],[[0,'shock'],['guy','shy']],fx=[[0,0],['guy','sweat']]),['tv',{'x':-420,'y':-240,'s':.6,'dz':-120}]],[['cc0:downlifter-2s',.05,.5]],hit='guy'),
 sh('good',FN,mv(c(0,1080,0,760,-12,-2),c(0,1130,0,420,-2,0),1.2),[P('al',0,[[0,'stand'],['luck','wave']],'smug')],[['cc0:stinger-sax-short','luck',.7],['boom','luck',.5]],hit='luck'),
])
o=json.load(open(R+F['fs-allen-s2']+'1.json')); cast=o['cast']
cast.update({'kid':{**cast['kid'],'hv':0},'big':{**cast['kid'],'hv':0},'riv':{'base':'fb-red','c1':'#C2322B','num':'9','skin':0,'hat':'','hairc':1,'hv':3},'co':{**cast['co'],'hat':'cap','hatc':'#C2322B','stache':1},
 'co3':{'base':'coach','c1':'#2456B8','hairc':1,'skin':0},'co4':{'base':'suit','c1':'#6A3A6E','hairc':5,'skin':3},'co5':{'base':'coach','c1':'#C9691F','hairc':3,'skin':1},'co6':{'base':'suit-brown','hairc':0,'glasses':1,'skin':0},
 'as1':{'base':'coach','c1':'#3E8E5E','hat':'headset','skin':4,'hairc':0},'as2':{'base':'coach','c1':'#B83A3A','hat':'headset','skin':0,'hairc':2},'fan':{'base':'man','c1':'#2456B8','skin':3,'hairc':0},'fan2':{'base':'woman','c1':'#C2322B','hairc':3}})
D={'mood':'drive','cast':cast,'draw':{'nohook':1}}
if __name__=='__main__': print(save('fs-allen-s2',S,**D),sum(map(len,S)),'shots')
