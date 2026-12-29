from lib import *
RK={'place':'rink','time':'night'}; TVR={'place':'room','wall':'#23305E','floor':'#141D3A'}; OFF={'place':'office','time':'night'}; DK={'place':'dark'}
SZ={'fan':.9,'fan2':.9}
P=lambda n,x,pose,face,**k:[n,{'x':x,'s':SZ.get(n,1),'pose':pose,'face':face,**k}]
PK=lambda **k:['ball',{'kind':'puck','size':34,**k}]
NET=lambda x=230,dz=-60,**k:['goal',{'x':x,'y':-30,'w':560,'h':440,'dz':dz,**k}]
S=[]
S.append([
 sh(None,RK,mv([-320,200,1300,0,560,0,1250,-8],[160,240,1100,0,620,0,1250,3],1.8),[P('kane',0,'cheer','yell'),['cup',{'x':300,'y':0,'s':.75,'dz':-120}],['confetti',{'to':'cup'}]],[['crowd',.02,.7],['cc0:stinger-win-brass',.05,.5]],hit='won'),
 sh('and',RK,mv([0,700,900,0,620,0,1200,0],[0,1250,2300,0,520,0,1200,3],2.2),[P('kane',0,[[0,'cheer'],['only','arms']],[[0,'yell'],['knows','happy']]),P('mate',-420,'shrug','worry',dz=-420),P('mate2',-150,'think','worry',dz=-520,fx=0),P('pfl',170,'stand','flat',flip=1,dz=-520),P('ref',430,'think','flat',flip=1,dz=-420)],[['cc0:disappear',.03,.6],['cc0:question','knows',.6]],hit='only'),
])
S.append([
 sh(None,RK,mv([-420,300,1100,0,600,0,1250,5],[-200,260,1000,0,640,0,1250,-3],1.9),[P('mate2',-190,'skate','angry',hold=['stick',{},'both']),P('pfl',200,'skate','angry',flip=1,hold=['stick',{},'both'])],[['skate',.05,.7],['cc0:impact-soft-3','philadelphia',.6]],hit='philadelphia'),
 sh('overtime',RK,mv([0,2400,1100,0,120,-60,1250,-8],[0,1700,1000,0,220,-60,1250,4],1),[P('mate',-260,'crouch','focus',hold=['stick',{},'both']),P('pfl',260,'crouch','focus',flip=1,hold=['stick',{},'both']),PK(x=0,y=-20)],[['cc0:clock-tick',.05,.7],['cc0:clock-tick',.5,.7]],hit='overtime'),
 sh('the',RK,mv(c(0,700,0,1400,-22,3),c(0,780,0,950,-6,2),1.5),[NET(0,-160),P('phg',0,'goalie','focus')],[['cc0:swell-soft-3s',0,.5],['boom','everything',.6]],hit='everything'),
 sh('and',RK,mv([500,620,900,-120,620,0,1250,3],[260,700,900,40,640,0,1250,-2],2),[P('fan',-200,'sit','tired',dz=0),P('fan2',210,[[0,'think'],['forty-nine','cover']],[[0,'sad'],['forty-nine','sad']],flip=1),['num',{'v':[[0,1],['forty-nine',49]],'fmt':'# YEARS','y':-1130,'px':190,'col':'bad'}]],[['cc0:calculator-keys','waited',.5],['cc0:error-4','forty-nine',.5]],hit='forty-nine'),
])
S.append([
 sh(None,RK,mv([-700,160,1000,-160,600,0,1250,-7],[300,160,1050,120,600,0,1250,4],1.8),[['goal',{'x':0,'y':-30,'w':560,'h':440,'dz':-260}],['kane',{'x':[[0,-620],['net',180]],'s':1,'pose':'skate','face':'focus','hold':['stick',{},'both']}],PK(x=[[0,-420],['net',380]],y=-24)],[['skate',.05,.8],['skate',.7,.6]]),
 sh('there',RK,mv([420,1150,760,40,300,-60,1250,9],[300,950,760,60,340,-60,1250,3],1.1),[NET(300,0),P('phg',210,'goalie','smug',flip=1),P('kane',-250,'stand','worry',hold=['stick',{},'both']),['arrow',{'a':[-120,-60],'b':[120,-60]}],['text',{'s':'0°','x':0,'y':-1130,'px':230,'col':'bad','pop':1,'at':'no'}]],[['cc0:error-buzz-soft','no',.6]],hit='angle'),
 sh('he',RK,mv([-460,140,700,-60,560,0,1200,-6],[-260,130,640,-40,620,0,1200,5],1),[P('kane',-120,[[0,'windup'],['shoots','slap']],[[0,'focus'],['shoots','yell']],hold=['stick',{},'both']),PK(trail=1,fly=['shoots','anyway',[60,-30],[900,-160],20])],[['puck','shoots',1]],hit='shoots'),
 sh('and',RK,mv([80,300,1000,210,360,0,1250,0],[200,340,760,230,380,0,1250,0],1.9),[NET(230,-40),P('phg',210,[[0,'goalie'],['gone','eyes']],[[0,'focus'],['gone','shock']],flip=1,fx=[[0,0],['gone',None]]),PK(trail=1,fly=[.02,.2,[-520,-60],[120,-70],10],to='puck')],[['cc0:whoosh-reverse-1s',.05,.7],['cc0:disappear','gone',.8]],hit='gone'),
])
S.append([
 sh(None,RK,mv(c(0,1100,0,900,10,-14),c(0,1000,0,700,4,-10),.8),[P('ref',0,'cross','flat')],[['cc0:switch-1',.1,.6]]),
 sh('no#2',RK,mv(c(0,930,0,620,-14,0),c(0,950,0,440,-4,0),1.3),[P('ref',0,[[0,'stand'],['nothing','shrug']],[[0,'flat'],['nothing','worry']])],[['cc0:tick-soft',.1,.6],['cc0:question','nothing',.6]],hit='nothing'),
 sh('but',RK,mv([-200,90,900,0,640,0,1200,-6],[-60,80,760,0,760,0,1200,5],1.5),[P('kane',0,[[0,'stand'],['throws','arms']],'yell'),['boxglove',{'x':[[0,-160],['off',-640]],'y':[[0,-640],['throws',-700],['off',-1350]],'s':.6,'r':[[0,0],['gloves',400]],'at':'throws'}],['boxglove',{'x':[[0,160],['off',620]],'y':[[0,-640],['throws',-700],['off',-1300]],'s':.6,'r':[[0,0],['gloves',-420]],'at':'throws'}]],[['cc0:'+W,'throws',.8],['cc0:success-1','gloves',.5]],hit='throws'),
 sh('all',RK,mv([-900,420,1300,-500,560,0,1250,-5],[1000,420,1300,620,560,0,1250,5],1.7),[['kane',{'x':[[0,-520],['ice',700]],'s':1,'pose':'run','face':'yell'}],P('mate',-700,'stand','shock',dz=-420),P('pfl',0,'stand','flat',flip=1,dz=-420),P('mate2',720,'shrug','worry',flip=1,dz=-420)],[['skate',.05,.8],['skate',.6,.8],['skate',1.1,.7]]),
 sh('alone',RK,mv([200,2700,1500,0,60,0,1250,6],[0,3100,1300,0,60,0,1250,-6],1.1),[P('kane',0,'arms','yell')],[['cc0:stinger-pizzicato-short',.02,.7]],hit='alone'),
])
S.append([
 sh(None,RK,mv([-620,900,900,-260,760,0,1250,0],[520,900,900,240,760,0,1250,0],1.6),[P('mate',-420,'stand','shock'),P('mate2',-20,'shrug','worry',dz=-40,fx=0),P('mate3',400,'think','shock',flip=1)],[['cc0:tick-soft',.1,.7],['cc0:tick-soft',.6,.7],['cc0:tick-soft',1.1,.7]]),
 sh('one',RK,mv(c(0,900,0,860,18,2),c(-40,950,0,540,6,0),2.6),[P('mate2',0,[[0,'think'],['this','yell']],[[0,'worry'],['this','yell']],fx=[[0,None],['this','steam']])],[['cc0:question','doing',.5],['cc0:stinger-hit-short','over',.5]],hit='over'),
 sh('another',RK,mv([-240,260,1000,-60,600,0,1250,-4],[-60,240,900,0,640,0,1250,3],1.6),[P('mate3',0,[[0,'eyes'],['celebrate','arms']],[[0,'happy'],['celebrate','yell']])],[['cc0:success-2','celebrate',.5]],hit='celebrate'),
 sh('and',RK,mv([420,300,1100,0,600,0,1250,5],[-200,300,1200,-140,600,0,1250,-3],1.7),[['mate3',{'x':[[0,40],['goes',40],['defend',-460]],'s':1,'flip':1,'pose':[[0,'arms'],['then','stand'],['goes','skate']],'face':[[0,'happy'],['then','shy'],['goes','focus']]}]],[['cc0:downlifter-2s',0,.4],['skate','goes',.8]],hit='defend'),
])
S.append([
 sh(None,RK,mv([-520,200,1200,0,560,0,1250,-7],[-120,220,900,60,640,0,1250,3],1.5),[P('gk',160,[[0,'goalie'],['own','omg']],[[0,'focus'],['own','shock']],flip=1,fx=0),['kane',{'x':[[0,-760],['own',-60]],'y':[[0,0],['jumps',-120],['own',-60]],'s':1,'pose':'arms','face':'yell','dz':40}]],[['skate',.05,.7],['cc0:impact-soft-2','own',.9]],hit='own'),
 sh('and',RK,mv(c(120,930,0,900,-18,0),c(120,960,0,480,-4,0),2.6),[P('gk',150,[[0,'stand'],['is','shrug'],['in#2','omg']],'worry',flip=1,fx=[[0,0],['is',None],['is#2','sweat']])],[['cc0:pop-1','in',.6],['cc0:pop-2','in#2',.7]],hit='in#2'),
])
SCR=lambda b,**k:['board',{'x':0,'y':-760,'w':860,'h':540,'label':'VIDEO REPLAY','v':b,**k}]
S.append([
 sh(None,TVR,mv([-260,700,1500,0,720,0,1250,3],[-60,720,1250,0,740,0,1250,-2],1.4),[['tv',{'x':0,'y':-430,'s':1.1,'dz':-60,'view':{'bg':{'place':'rink'},'cam':[0,-330,0.8],'items':[['goal',{'x':0,'y':-20,'w':760,'h':480}],['arrow',{'a':[330,-620],'b':[120,-120],'at':.5}]]}}],P('ref',-330,'eyes','focus',dz=60),P('mate',330,'eyes','worry',flip=1,dz=60,fx=0)],[['cc0:switch-1',.1,.6]]),
 sh('it',TVR,mv([0,760,1250,0,700,0,1250,0],[0,760,1050,0,700,0,1250,0],1.3),[['clock',{'x':0,'y':-1010,'s':1.1,'dz':-80,'v':[[0,1],['forever',8]]}],P('ref',-250,'sit','sleep'),P('mate',250,'sit','sleep',flip=1)],[['cc0:clock-tick',.05,.7],['cc0:clock-tick',.4,.7],['cc0:clock-tick',.75,.7]],hit='forever'),
 sh('and',RK,mv([300,520,820,240,200,-60,1250,-6],[260,300,430,250,150,-80,1250,2],3),[NET(230,-60),PK(x=250,y=-60,dz=-70,size=52),['patch',{'x':230,'y':-34,'w':250,'h':16,'col':'#F4F6FB','dz':-40}],['arrow',{'a':[60,-420],'b':[210,-130],'at':'there'}]],[['cc0:success-bell','there',.8],['cc0:pop-1','hidden',.5]],hit='there'),
 sh('he',RK,mv(c(0,900,0,760,-14,1),c(0,950,0,430,-3,0),1),[P('kane',0,'cross','smug')],[['cc0:stinger-sax-short',.05,.6]],hit='right'),
 sh('chicago',RK,mv([-500,130,1300,0,700,0,1250,-6],[200,130,1150,0,760,0,1250,4],1.9),[P('kane',0,'lift','yell'),['cup',{'x':14,'y':-770,'s':.62,'dz':10}],P('mate',-330,'cheer','yell',dz=-60),P('mate2',330,'cheer','yell',flip=1,dz=-60),P('mate3',-580,'arms','yell',dz=-160),P('gk',580,'arms','happy',flip=1,dz=-160),['confetti',{}]],[['crowd',.02,1],['cc0:stinger-fanfare-short','champions',.7]],hit='champions'),
])
S.append([
 sh(None,RK,mv([-420,700,1150,-60,700,0,1250,4],[60,720,1000,0,720,0,1250,-2],1.5),[P('kane',0,'hips','smug'),P('mate',-330,'shrug','shy',dz=-60),P('mate2',330,'point','happy',flip=1,dz=-60)],[['cc0:success-1','believes',.5]]),
 sh('just',RK,mv([0,420,900,230,320,0,1250,-4],[160,360,640,240,300,0,1250,2],2.3),[NET(230,-60),P('mate3',-200,[[0,'stand'],['where','shrug']],[[0,'flat'],['where','shock']],dz=-40,fx=0),['text',{'s':'?','x':240,'y':-250,'px':260,'col':'cap','pop':1,'at':'where'}]],[['cc0:error-1','problem',.5],['cc0:question','where',.7]],hit='puck'),
 sh('somebody',{'place':'street','time':'night'},mv([-300,760,1300,-60,720,0,1250,5],[40,760,1150,0,740,0,1250,-2],2),[P('boss',-230,[[0,'stand'],['fifty','point']],'happy'),['sign',{'x':230,'y':-620,'s':'$50,000','px':120,'post':1,'at':'offers','pop':1}],['moneybag',{'x':-470,'y':0,'s':.8,'dz':40,'at':'fifty','pop':1}]],[['cc0:cash-register-cha-ching','fifty',.8]],hit='fifty'),
 sh('even',OFF,mv(c(0,860,0,1050,-20,2),c(0,900,0,760,-6,1),1.7),[P('fbi',-190,[[0,'cross'],['help','up']],'focus'),P('fbi2',200,[[0,'phone'],['help','think']],'focus',flip=1,dz=-30)],[['cc0:stinger-serious-low',.02,.7]],hit='fbi'),
 sh('and',DK,mv(c(0,640,0,1300,0,0,1450,-6),c(0,640,0,820,0,0,1450,2),1.1),[['rays',{}],PK(x=0,y=-620,size=230,to='gone')],[['cc0:reverse-cymbal-2s',0,.5],['cc0:disappear','gone',.9]],hit='gone'),
 sh('again',RK,mv(c(0,930,0,560,10,1),c(0,960,0,360,2,0),1.2),[P('kane',0,'omg','scream',fx='shockline')],[['boom',.02,.8]],hit='again'),
])
o=json.load(open(R+F['ti-kane-s2']+'1.json')); cast=o['cast']
cast.update({'mate3':{**cast['mate'],'num':'50','skin':1},'pfl':{'base':'hk-white','c1':'#F08A3A','band':'#26232F','num':'19','leg':'#26232F','hat':'hockey','hatc':'#26232F','skin':1},
 'fan':{'base':'man2','c1':'#C8262E','hairc':5,'hv':0},'fan2':{'base':'woman','c1':'#C8262E','hairc':3},'boss':{'base':'suit-brown','hairc':0,'stache':1},'fbi':{'base':'suit','c1':'#1C2233','hairc':1,'glasses':1,'hv':0},'fbi2':{'base':'suit','c1':'#1C2233','hairc':2,'skin':3,'glasses':1,'hv':0}})
D={'mood':'cold','cast':cast,'draw':{'nohook':1}}
if __name__=='__main__': print(save('ti-kane-s2',S,**D),sum(map(len,S)),'shots')
