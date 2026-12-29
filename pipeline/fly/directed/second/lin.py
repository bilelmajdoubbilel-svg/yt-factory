from lib import *
BRO={'place':'room','wall':'#5A6B8A','floor':'#3A2E26','window':-300,'time':'night'}; BRD={'place':'room','wall':'#7F93B5','floor':'#5A4638','window':-300,'time':'morning'}; MAT={'place':'room','wall':'#A9683A','floor':'#5A3826','time':'night'}; AR={'place':'arena','time':'night'}; SN={'place':'street','time':'night'}; OFF={'place':'office','time':'night'}; DK={'place':'dark'}; COR={'place':'hall'}
P=lambda n,x,pose,face,**k:[n,{'x':x,'s':1,'pose':pose,'face':face,**k}]
HB=lambda **k:['ball',{'kind':'hoops','size':54,**k}]
SOFA=lambda col='#8A5A34',x=0,**k:['sofa',{'x':x,'y':-20,'s':1.15,'col':col,**k}]
LIE=lambda n='lin',x=-40,face='sleep',**k:[n,{'x':x,'y':-190,'s':.86,'pose':'lie','face':face,'dz':20,**k}]
_z=lambda at,d:(f'{at}+{d}' if isinstance(at,str) else at+d)
Z=lambda at=0:[['text',{'s':'Z','x':x,'y':y,'px':px,'col':'cream','pop':1,'at':_z(at,d) if d else at,'dz':30}] for x,y,px,d in ((-420,-560,110,0),(-330,-690,150,.25),(-200,-850,200,.5))]
S=[]
S.append([
 sh(None,BRO,mv([-300,900,1400,-60,340,0,1250,-7],[60,620,1250,-20,360,0,1250,2],2.2),[SOFA(),LIE(),HB(x=330,y=-40,dz=60)]+Z(),[['cc0:stinger-pizzicato-short',.05,.6],['cc0:question','nba',.4]],hit='nba'),
 sh('on',BRO,mv(c(-330,330,0,900,-20,16),c(-360,330,0,620,-6,12),1.2),[SOFA(),LIE()],[['cc0:pop-1','couch',.5]],hit='couch'),
 sh("it's",BRO,mv([200,760,1500,60,520,0,1250,5],[40,720,1350,40,520,0,1250,-2],1.6),[SOFA(x=-60),LIE(x=-100),P('bro',390,'cross','flat',flip=1,dz=60)],[['cc0:bell-ding','his',.5]],hit='his'),
])
S.append([
 sh(None,{'place':'hall'},mv([-420,300,1300,0,600,0,1250,5],[-100,300,1050,0,640,0,1250,-2],1.6),[P('grad',0,[[0,'read'],['harvard','up']],[[0,'focus'],['harvard','happy']]),['book',{'x':-300,'y':-20,'s':1,'dz':-40}]],[['cc0:page-turn',.1,.6],['cc0:success-1','harvard',.4]],hit='harvard'),
 sh('nobody',{'place':'hall'},mv([0,1500,1500,0,480,0,1250,-6],[0,1900,1700,0,420,0,1250,3],1.2),[P('lp',0,'sit','sad')]+[['chair',{'x':x,'y':0,'dz':z,'s':.9}] for x,z in ((-560,-60),(-300,-60),(300,-60),(560,-60),(-430,-360),(-150,-360),(150,-360),(430,-360))],[['cc0:error-4','nobody',.6]],hit='nobody'),
 sh('in',OFF,mv(c(0,640,0,1250,18,4),c(0,680,0,980,6,2),1.5),[P('b1',-220,[[0,'cross'],['go','point']],[[0,'flat'],['go','angry']]),['lp',{'x':[[0,190],['go',190],['him',560]],'s':1,'flip':1,'pose':[[0,'stand'],['go','omg']],'face':[[0,'happy'],['go','shock']]}]],[['cc0:impact-soft-3','go',.7]],hit='go'),
 sh('then',OFF,mv(c(0,640,0,1250,-18,4),c(0,680,0,980,-6,2),1),[P('b2',230,[[0,'cross'],[.3,'point']],'angry',flip=1),['lp',{'x':[[0,-190],[.35,-190],[.9,-600]],'s':1,'pose':[[0,'stand'],[.3,'omg']],'face':'shock'}]],[['cc0:impact-soft-3',.3,.8]],hit='one#2'),
 sh('on',SN,mv([0,1300,1500,0,420,0,1250,4],[0,900,1200,0,480,0,1250,-2],1.6),[P('lp',0,[[0,'stand'],['eve','shiver']],'sad'),['tree',{'x':-380,'y':0,'s':1.5,'dz':-80,'col':'#2F6A4A'}],['star',{'x':-380,'y':-720,'s':.5,'dz':-60}],['suitcase',{'x':250,'y':0,'s':.9}],['snow',{}]],[['cc0:stinger-intro-bells',.05,.7]],hit='christmas'),
])
S.append([
 sh(None,AR,mv(c(0,640,0,1500,24,5),c(0,760,0,1050,8,3),1.1),[P('lin',0,[[0,'wave'],['him','hips']],'happy')],[['cc0:success-1','takes',.5],['crowd','him',.4]]),
 sh('but',AR,mv([-700,420,900,-260,480,0,1250,-4],[420,420,900,180,500,0,1250,3],2),[['stage',{'x':0,'y':0,'w':1300,'h':150,'col':'#5A3A8A'}],P('mate',-480,'sit','focus',y=-110),P('kn2',-200,'sit','focus',y=-110),P('lin',160,'sit','tired',y=-110),P('kn3',480,'sit','focus',y=-110,flip=1)],[['cc0:clock-tick',.2,.6],['cc0:clock-tick',.7,.6],['cc0:clock-tick',1.2,.6]],hit='never'),
 sh('security',COR,mv([260,300,1200,0,640,0,1250,4],[80,300,1000,0,660,0,1250,-2],1.6),[P('sec',220,[[0,'cross'],['asking','up']],'angry',flip=1),P('lp',-210,'stand','happy')],[['cc0:stinger-serious-low',.03,.5]]),
 sh('are',COR,mv(c(-40,930,0,760,-16,0),c(-20,960,0,430,-3,0),1.8),[P('lp',0,[[0,'eyes'],['trainers','shrug']],[[0,'worry'],['trainers','sad']],fx=[[0,0],['trainers',None]])],[['cc0:question','trainers',.7]],hit='trainers'),
])
S.append([
 sh(None,BRO,mv([-260,700,1400,-20,420,0,1250,5],[-60,620,1250,-20,420,0,1250,-2],1.4),[SOFA(),LIE(face='happy')]+Z('sleeps'),[['cc0:bell-ding','place',.4]]),
 sh('then',BRD,mv([240,420,1300,60,600,0,1250,-4],[60,420,1100,60,620,0,1250,3],2),[SOFA(x=-80,dz=-40),['lin',{'x':-120,'y':-150,'s':.95,'pose':'sit','face':[[0,'sleep'],['sorry','shock']],'dz':10}],P('bro',330,[[0,'stand'],['sorry','shrug']],[[0,'flat'],['sorry','shy']],flip=1,dz=60)],[['cc0:stinger-hit-short','sorry',.6]],hit='sorry'),
 sh('friends',BRD,mv([-120,620,1700,0,520,0,1250,-3],[0,560,1450,0,540,0,1250,2],1.3),[['door',{'x':0,'y':0,'dz':-60,'open':.05,'in':'#FFF3C4'}],P('fr1',-190,'arms','yell'),P('fr2',30,'cheer','yell',dz=50),P('fr3',240,'arms','yell',flip=1)],[['cc0:impact-wood-light',.05,.8],['crowd','coming',.5]],hit='coming'),
 sh('now',SN,mv([0,1700,1300,0,300,0,1250,6],[0,1300,1200,0,380,0,1250,-3],1.6),[P('lp',0,[[0,'stand'],['another','cover']],'sad'),['suitcase',{'x':240,'y':0,'s':.9}],HB(x=-250,y=-40),['snow',{}]],[['cc0:downlifter-2s',.05,.5]],hit='another'),
 sh('a',MAT,mv([300,560,1400,30,480,0,1250,4],[60,560,1250,10,480,0,1250,-2],1.4),[SOFA('#2F6FD0',x=-60),LIE(x=-100,face='happy'),P('matep',390,'up','happy',flip=1,dz=60)],[['cc0:success-2','one',.6]],hit='one'),
])
S.append([
 sh(None,AR,mv(c(0,930,0,960,-20,-3),c(0,960,0,470,-5,-1),2),[P('co',0,[[0,'think'],['somebody','omg']],[[0,'worry'],['somebody','shock']],fx=[[0,0],['somebody','sweat']])],[['whistle',.05,.4],['cc0:error-buzz-soft','need',.5]],hit='somebody'),
 sh('so',AR,mv([-800,520,900,-420,520,0,1250,0],[560,520,900,300,520,0,1250,0],1.7),[['stage',{'x':0,'y':0,'w':1300,'h':150,'col':'#5A3A8A'}],P('mate',-480,'sit','tired',y=-110),P('kn2',-200,'sit','sleep',y=-110),P('kn3',90,'sit','tired',y=-110),P('lin',430,'sit',[[0,'flat'],['bench','shock']],y=-110,flip=1)],[['cc0:tick-soft',.1,.7],['cc0:tick-soft',.6,.7],['cc0:pop-2','bench',.7]]),
 sh('lin',AR,mv([700,130,1200,120,640,0,1250,5],[260,110,900,0,680,0,1250,-3],1),[P('lin',0,'run','focus',hold=['ball',{'kind':'hoops','size':54},'F'])],[['cc0:'+W,.05,.8],['crowd','in',.4]],hit='in'),
 sh('twenty-five',AR,mv([-420,130,1500,260,900,0,1250,-6],[-260,150,1350,300,940,0,1250,2],1.4),[['hoop',{'x':620}],['lin',{'x':[[0,60],['points',260]],'y':[[0,0],['points',-420],['points+.4',-60]],'s':.95,'pose':'arms','face':'yell'}],HB(trail=1,fly=[.15,'points',[260,-900],[610,-1050],220]),['num',{'v':[[0,0],['points',25]],'fmt':'# POINTS','ui':1,'x':540,'y':330,'px':150,'col':'good'}]],[['swish','points',.8],['crowd','points',.8]],hit='points'),
 sh('then',AR,mv([420,500,1100,0,900,0,1250,8],[260,420,950,0,900,0,1250,-2],1),[['lin',{'x':0,'y':[[0,0],['twenty-eight',-260],['twenty-eight+.4',0]],'s':1,'pose':'shoot','face':'yell'}],HB(trail=1,spin=6,fly=['twenty-eight','twenty-eight+.6',[60,-1150],[900,-1900],100],at='twenty-eight'),['num',{'v':28,'fmt':'#','ui':1,'x':540,'y':330,'px':230,'col':'good'}]],[['swish','twenty-eight',.7],['crowd','twenty-eight',.7]],hit='twenty-eight'),
 sh('then#2',AR,mv(c(0,900,0,900,-14,-6),c(0,940,0,560,-3,-3),1.1),[P('lin',0,'cheer','yell'),['num',{'v':23,'fmt':'#','ui':1,'x':540,'y':330,'px':230,'col':'good'}],['confetti',{}]],[['swish','twenty-three',.7],['crowd','twenty-three',.9]],hit='twenty-three'),
])
S.append([
 sh(None,OFF,mv(c(0,760,0,1250,20,3),c(0,860,0,880,6,1),2),[P('b2',0,[[0,'phone'],['kept','cover']],[[0,'worry'],['kept','sad']],fx=[[0,0],['kept','gloom']])],[['cc0:keyboard-typing-1s',.1,.6],['cc0:error-4','kept',.6]],hit='kept'),
 sh('then',AR,mv([-60,80,1700,0,760,0,1250,-5],[0,70,900,0,860,0,1250,2],1.7),[P('kobe',0,[[0,'walk'],['town','cross']],'smug'),['smoke',{'x':-300,'y':0,'dz':-160,'h':500,'w':300,'col':'#B7A6E8'}],['smoke',{'x':300,'y':0,'dz':-160,'h':500,'w':300,'col':'#B7A6E8'}]],[['boom','kobe',.8],['crowd','town',.6]],hit='kobe'),
 sh('they',COR,mv([-500,500,1200,60,700,0,1250,4],[-260,520,1050,60,720,0,1250,-2],1.3),[P('kobe',120,'stand','flat',flip=1),P('rep',-260,'point','yell',dz=60),['mic',{'x':-60,'y':-700,'s':.7,'dz':70,'r':40}],['camera',{'x':-520,'y':-520,'s':.9,'dz':80}]],[['cc0:click-mouse',.1,.6],['cc0:click-mouse',.4,.6]]),
 sh('and',COR,mv(c(0,930,0,860,-14,0),c(0,960,0,520,-4,0),1.6),[P('kobe',0,[[0,'think'],['idea','shrug']],[[0,'flat'],['idea','smug']])],[['cc0:question','idea',.6]],hit='idea'),
 sh('what',BRO,mv([-260,760,1300,-40,360,0,1250,4],[-120,620,1050,-120,360,0,1250,-2],1.5),[SOFA(),LIE()]+Z(),[['cc0:stinger-pizzicato-short',.05,.6]]),
])
S.append([
 sh(None,AR,mv([-500,200,1300,0,660,0,1250,-6],[-160,200,1050,0,700,0,1250,3],1.1),[P('kobe',210,'cross','smug',flip=1),P('lin',-210,'hips','focus')],[['boom',.05,.8],['cc0:riser-short-2s',.1,.5]],hit='friday'),
 sh('kobe',AR,mv([460,300,1000,0,900,0,1250,6],[260,260,900,0,940,0,1250,-3],1.4),[['kobe',{'x':0,'y':[[0,0],['scores',-280],['thirty-four',0]],'s':1,'pose':'shoot','face':'focus'}],HB(trail=1,spin=6,fly=['scores','thirty-four',[60,-1150],[900,-1900],100],at='scores'),['num',{'v':[[0,0],['thirty-four',34]],'fmt':'#','ui':1,'x':540,'y':330,'px':230,'col':'#FFC42E'}]],[['swish','thirty-four',.7]],hit='thirty-four'),
 sh('and',BRO,mv([-300,560,1100,-160,360,0,1250,-3],[-300,460,820,-260,340,0,1250,2],1.1),[SOFA(),LIE(face=[[0,'sleep'],['couch','smug']])],[['cc0:swell-soft-3s',0,.6]]),
 sh('thirty-eight',AR,mv([-420,130,1500,260,900,0,1250,8],[-200,160,1250,330,960,0,1250,-3],1),[['hoop',{'x':620}],['lin',{'x':[[0,200],[.5,330]],'y':[[0,-300],[.5,-460],[1,-120]],'s':1,'pose':'shoot','face':'yell'}],HB(trail=1,fly=[0,.45,[360,-1250],[610,-1050],160]),['num',{'v':38,'fmt':'#','ui':1,'x':540,'y':330,'px':270,'col':'good'}]],[['swish',.4,.9],['boom',.05,.8],['crowd',.4,1]],hit='thirty-eight'),
 sh('new',AR,mv([0,1700,1700,0,560,0,1250,-5],[0,900,1300,0,640,0,1250,3],2),[P('lin',0,'lift','yell',y=0),P('mate',-280,'cheer','yell',dz=40),P('kn2',280,'cheer','yell',flip=1,dz=40),P('kn3',-520,'arms','yell',dz=-80),P('co',520,'arms','yell',flip=1,dz=-80),['confetti',{}]],[['crowd',.02,1],['cc0:stinger-win-brass',.05,.6]],hit='crazy'),
])
S.append([
 sh(None,{'place':'street','time':'day'},mv([-900,520,1200,-400,640,0,1250,-3],[600,520,1200,260,640,0,1250,3],1.7),[P('fr1',-480,'cheer','yell'),P('fr2',-170,'arms','yell',dz=50),P('fr3',150,'cheer','yell',flip=1),P('fan',450,'arms','yell',flip=1,dz=50),P('sec',760,'arms','happy',flip=1),['confetti',{}]],[['crowd',.02,.9]],hit='name'),
 sh('and',SN,mv([0,320,1900,0,560,0,1250,3],[0,320,1300,0,600,0,1250,0],2.6),[['lp',{'x':[[0,-260],['home',120]],'s':1,'pose':'walk','face':'happy'}],['snow',{}]],[['cc0:stinger-calm-pad',.05,.6]],hit='star'),
 sh('to',BRO,mv([-60,560,900,-100,360,0,1250,0],[-20,680,1500,-20,420,0,1250,0],2),[SOFA(),LIE('lin',face='happy'),['trophy',{'x':0,'y':0,'s':.01}]][:2]+Z('couch')+[P('bro',400,'cross','smug',flip=1,dz=60)],[['cc0:stinger-sax-short','couch',.7]],hit='couch'),
])
o=json.load(open(R+F['hb-lin-s2']+'1.json')); cast=o['cast']
cast.update({'lin':{**cast['lin'],'hv':3},'lp':{**cast['lp'],'hv':3},'grad':{**cast['lp'],'hv':3,'glasses':1,'c1':'#A51C30'},'bro':{**cast['bro'],'hv':0,'glasses':1},'matep':{**cast['mate'],'hv':1},'mate':{'base':'bk-blue','num':'6','skin':4,'hairc':1,'hv':1},'kn2':{'base':'bk-blue','num':'8','skin':0,'hairc':3,'hv':4},'kn3':{'base':'bk-blue','num':'33','skin':3,'hairc':0,'hat':'bald'},
 'kobe':{**cast['kobe'],'hv':0},'b1':{'base':'suit','c1':'#2F4FA0','hairc':2,'hv':0},'b2':{'base':'suit','c1':'#B8242E','hairc':0,'hv':4,'glasses':1},'sec':{'base':'guard','skin':3},'co':{'base':'suit','c1':'#26232F','hairc':5,'hv':0,'stache':1},'rep':{'base':'man','c1':'#6A8A5A','hairc':3,'skin':0},
 'fr1':{'base':'man','c1':'#F08A24','skin':0,'hairc':2,'hv':2},'fr2':{'base':'woman','c1':'#2F6FD0','skin':3},'fr3':{'base':'man','c1':'#3E8E5E','skin':1,'hairc':1,'hv':4}})
D={'mood':'bright','cast':cast,'draw':{'nohook':1}}
if __name__=='__main__': print(save('hb-lin-s2',S,**D),sum(map(len,S)),'shots')
