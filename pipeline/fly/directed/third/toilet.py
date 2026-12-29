from lib import *
HA={'place':'chesshall'}; DK={'place':'dark'}; OF={'place':'office'}; OFN={'place':'office','time':'night'}; BA={'place':'room','wall':'#7FC4C9','floor':'#E9EEF2','window':-420,'time':'day'}; RM={'place':'room','wall':'#8A6B4A','floor':'#4A3020','window':-300,'time':'day'}
P=lambda n,x,pose,face,**k:[n,{'x':x,'s':1,'pose':pose,'face':face,**k}]
B=lambda s,x,y,**k:['bubble',{'s':s,'x':x,'y':y,'px':92,**k}]
N=lambda v,fmt='#',px=170,c='bad',y=300,**k:['num',{'v':v,'fmt':fmt,'ui':1,'x':540,'y':y,'px':px,'col':c,**k}]
DOOR=lambda x=0,s=1.2,lock=1,**k:[['door',{'x':x,'y':0,'s':s,'col':'#3E7FA8','dz':-60,**k}],['sign',{'x':x,'y':-620*s,'s':'WC','px':110,'post':0,'dz':-40}]]+([['sign',{'x':x,'y':-360*s,'s':'LOCKED','px':84,'post':0,'dz':-30,**({'at':lock} if isinstance(lock,str) else {})}]] if lock else [])
TB=lambda w=520,**k:['table',{'x':0,'y':0,'w':w,'h':270,'dz':40,**k}]
PCS=[['chessman',{'x':x,'y':-270,'s':.42,'kind':kd,'col':cl,'dz':60}] for x,kd,cl in ((-170,'k','#F4E8D0'),(-70,'p','#F4E8D0'),(60,'p','#3A3E4E'),(170,'q','#3A3E4E'))]
CAM=lambda x,y,**k:['camera',{'x':x,'y':y,'s':.55,**k}]
S=[]
S.append([
 sh(None,HA,mv([-340,560,1500,0,560,0,1250,-6],[40,560,1150,0,560,0,1250,2],1.8),DOOR(-40)+[P('kr',-330,'sit','angry',y=60,s=.95) if 0 else P('kr',330,[[0,'cross'],['stopped','hips']],'angry',flip=1),['trophy',{'x':-380,'y':0,'s':1.2,'dz':-40}]],[['cc0:stinger-serious-low',.03,.8],['cc0:error-buzz-soft','stopped',.6]],hit='stopped'),
 sh('because',HA,mv([0,700,1100,-40,700,0,1250,0],[-40,460,620,-40,440,0,1250,-2],1.6),DOOR(-40),[['cc0:impact-wood-light','locked',1]],hit='toilet'),
])
S.append([
 sh(None,HA,mv([-420,420,1350,-120,580,0,1250,-4],[260,420,1300,60,580,0,1250,2],2.2),[P('kr',-300,[[0,'cross'],['kramnik','wave']],'smug'),P('to',300,[[0,'cross'],['veselintopalov+.4','wave']],'focus',flip=1),TB()]+PCS,[['cc0:bell-ding','kramnik',.5],['cc0:bell-ding','veselintopalov+.4',.5]],hit='veselintopalov'),
 sh('kramnik#2',HA,mv(c(-40,930,0,900,-16,2),c(0,960,0,560,-3,0),1.4),[P('kr',0,[[0,'stand'],['winning','arms']],[[0,'happy'],['winning','yell']]),['text',{'s':'3 : 1','ui':1,'x':540,'y':330,'px':300,'col':'good','pop':1,'at':'three'}]],[['cc0:success-1','winning',.6],['crowd','one',.4]],hit='one'),
 sh('and',OFN,mv([-460,300,1250,-60,640,0,1250,-5],[60,300,1050,0,660,0,1250,2],1.4),[P('da',-250,'eyes','focus'),P('d2',20,'eyes','focus'),P('to',290,'eyes','focus',flip=0)],[['cc0:clock-tick',.2,.6],['cc0:clock-tick',.7,.6]],hit='watching'),
 sh('very',OFN,mv(c(-10,900,0,560,-6,0),c(0,960,0,330,0,0),1),[P('da',0,'eyes','angry')],[['boom','closely',.6]],hit='closely'),
])
S.append([
 sh(None,RM,mv([360,260,1500,40,760,0,1250,4],[60,260,1200,0,800,0,1250,-2],1.4),[['kr',{'x':[[0,-260],[1.6,200]],'s':1,'pose':'walk','face':'flat'}]]+[CAM(x,y,at=f'cameras+{i*.14:.2f}' if i else 'cameras',pop=1,dz=-60) for i,(x,y) in enumerate(((-380,-1050),(0,-1180),(380,-1050),(-420,-620),(420,-620)))],[['cc0:pop-1','cameras',.6],['cc0:pop-2','cameras+.28',.6],['cc0:pop-1','cameras+.56',.6]],hit='everywhere'),
 sh('except',BA,mv(c(10,430,0,1450,-14,4),c(0,430,0,1150,-2,0),1.2),[['toilet',{'x':180,'y':0,'s':1.2}],P('kr',-220,'shrug','shy')],[['cc0:pop-2','bathroom',.8]],hit='bathroom'),
 sh('and',OFN,mv([-300,320,1200,0,640,0,1250,-4],[-60,320,1000,0,660,0,1250,2],1.7),[P('da',-120,'read','focus'),['paper',{'x':230,'y':-560,'w':360,'h':460,'head':'WC','px':120,'rows':6,'dz':40}]],[['cc0:pencil-write','starts',.9]],hit='count'),
 sh('he',DK,mv(c(0,330,0,1450,-24,6),c(0,330,0,850,8,-2),1.6),[['rays',{}],['toilet',{'x':0,'y':0,'s':1.6}],N([[0,0],['fifty',50]],'#×',300)],[['cc0:data' if 0 else 'cc0:calculator-keys',.1,.7],['cc0:stamp-thud','fifty',.8]],hit='fifty'),
 sh('in#2',OFN,mv(c(30,930,0,760,12,0),c(0,960,0,400,0,0),.9),[P('da',0,'omg','scream')],[['boom','game',.7]],hit='game'),
])
S.append([
 sh(None,OF,mv([300,300,1250,0,660,0,1250,4],[60,300,960,0,700,0,1250,-1],2.4),[P('da',0,[[0,'think'],['strange','cross'],['suspicious','point']],[[0,'focus'],['suspicious','angry']])],[['cc0:question','strange',.6],['cc0:stinger-hit-short','suspicious',.7]],hit='suspicious'),
 sh('and',OF,mv(c(40,930,0,840,14,0),c(0,950,0,620,2,0),1.6),[P('mg',0,[[0,'stand'],['explains','shrug']],[[0,'flat'],['explains','shy']])],[['cc0:pop-1','explains',.5]]),
 sh('his',{'place':'room','wall':'#8A6B4A','floor':'#4A3020'},mv(c(0,560,0,900,0,0),c(0,560,0,1500,0,3),1.1),[['wall2',{}] if 0 else ['sofa',{'x':-250,'y':0,'s':.9,'dz':-120}],P('kr',60,[[0,'stand'],['small','push']],'worry'),['chair',{'x':330,'y':0,'s':.9,'dz':-120}]],[['cc0:panel-collapse','small',.7]],hit='small'),
 sh('he#2',RM,mv([-460,420,1250,-160,620,0,1250,-3],[460,420,1250,160,620,0,1250,3],1.6),[['kr',{'x':[[0,-380],[1.6,380]],'s':1,'pose':'walk','face':'happy'}]],[['cc0:'+W,.05,.6]],hit='walk'),
 sh('so',BA,mv([460,420,1250,60,560,0,1250,3],[-200,420,1250,0,560,0,1250,-3],1.2),[['toilet',{'x':0,'y':0,'s':1.15,'dz':-60}],['kr',{'x':[[0,360],[1.3,-360]],'s':1,'flip':1,'pose':'walk','face':'happy','dz':50}]],[['cc0:'+W,.05,.6]],hit='too'),
 sh('and#2',RM,mv(c(-30,930,0,860,-12,0),c(0,960,0,520,0,0),1.4),[P('kr',0,[[0,'stand'],['drinks','cheer'],['water','stand']],[[0,'happy'],['water','shy']],hold=['bottle',{'s':.42,'col':'#7CCBEA'},'F'],act=1),['bottle',{'x':-300,'y':0,'s':1,'col':'#7CCBEA','dz':-60}],['bottle',{'x':300,'y':0,'s':1,'col':'#7CCBEA','dz':-60}]],[['cc0:pop-1','water',.7]],hit='water'),
])
S.append([
 sh(None,{'place':'hall'},mv([-360,320,1250,0,640,0,1250,-4],[-40,320,1000,0,660,0,1250,2],2),[P('ju',-160,[[0,'read'],['exaggerated','shrug']],[[0,'flat'],['exaggerated','smug']]),P('j2',210,'cross','flat',flip=1)],[['cc0:paper-shuffle',.1,.7]],hit='exaggerated'),
 sh('but',HA,mv([300,420,1300,0,560,0,1250,4],[-40,420,1000,0,580,0,1250,-2],1.5),DOOR(0,lock='lock')+[P('ju',-290,[[0,'walk'],['door','point']],'flat',dz=30)],[['cc0:impact-wood-light','lock',1]],hit='door'),
 sh('next',HA,mv([-200,560,1500,0,520,0,1250,-3],[-60,500,1100,20,500,0,1250,1],2),DOOR(170)+[['chair',{'x':-190,'y':0,'s':1.05,'dz':-40}],P('kr',-190,'sit','angry',s=.95)],[['cc0:tick-soft','sits',.6]],hit='sits'),
 sh('and',HA,mv(c(-190,520,0,900,-10,2),c(-190,500,0,560,0,0),1.2),DOOR(170)+[['chair',{'x':-190,'y':0,'s':1.05,'dz':-40}],P('kr',-190,'sit',[[0,'angry'],['waits','flat']],s=.95)],[['cc0:clock-tick','waits',.8],['cc0:clock-tick','waits+.4',.8]],hit='waits'),
])
S.append([
 sh(None,HA,mv(c(0,760,0,1250,0,0,1450,8),c(0,800,0,820,0,0,1450,-3),1.3),[['clock',{'x':0,'y':-800,'s':1.9}]],[['cc0:clock-tick',.1,.8],['cc0:clock-tick',.6,.8]],hit='running'),
 sh('thirty',HA,mv([0,420,1500,0,560,0,1250,3],[0,460,1000,0,560,0,1250,-1],2.6),[P('to',-280,'cross','worry',s=.95),['chair',{'x':300,'y':0,'s':1.05,'dz':-30}],TB(420),['cobweb',{'x':1080,'y':0,'s':1.4,'ui':1,'at':'forty'}],['num',{'v':[[0,0],['thirty',30],['forty',40],['one',60]],'hold':1,'fmt':'# MIN','ui':1,'x':480,'y':470,'px':190,'col':'cap'}]]+PCS[1:3],[['cc0:clock-tick','thirty',.8],['cc0:clock-tick','forty',.8],['cc0:bell-ding','hour',.8]],hit='hour'),
 sh('and',HA,mv(c(40,930,0,860,14,0),c(0,960,0,480,2,0),1.2),[P('kr',0,[[0,'cross'],['loses','omg']],[[0,'flat'],['loses','scream']])],[['cc0:error-buzz-soft','loses',.8]],hit='loses'),
 sh('without',DK,mv(c(0,560,0,1350,0,16,1450,6),c(0,520,0,950,0,8,1450,-2),1.5),[['rays',{}],['chessboard',{'x':0,'y':-620,'w':860,'pos':{**{f:'P' for f in ('a2','b2','c2','d2','e2','f2','g2','h2')},**{f:'p' for f in ('a7','b7','c7','d7','e7','f7','g7','h7')},'a1':'R','b1':'N','c1':'B','d1':'Q','e1':'K','f1':'B','g1':'N','h1':'R','a8':'r','b8':'n','c8':'b','d8':'q','e8':'k','f8':'b','g8':'n','h8':'r'}}]],[['cc0:swell-soft-3s',.05,.5]],hit='move'),
])
S.append([
 sh(None,HA,mv([0,1300,1500,0,460,0,1250,-5],[0,700,1250,0,600,0,1250,3],1.3),[['crowd',{'x':0,'y':0,'dz':-160,'n':9,'pose':'arms','face':'angry'}],P('kr',-250,'point','angry',fx='steam',dz=50),P('da',250,'point','angry',flip=1,dz=50)],[['crowd',.1,.9],['boom','furious',.6]],hit='furious'),
 sh('the',{'place':'hall'},mv([-300,300,1250,-60,640,0,1250,-3],[200,300,1250,60,640,0,1250,2],1.3),[['ju',{'x':[[0,-60],['quit',60],['and','620'] if 0 else ['quit+.7',560]],'s':1,'pose':[[0,'stand'],['quit','walk']],'face':'angry'}],['j2',{'x':[[0,-300],['quit',-260],['quit+.7',240]],'s':1,'pose':[[0,'stand'],['quit','walk']],'face':'angry'}],['paper',{'x':-60,'y':-40,'w':300,'h':200,'head':'RULES','px':80,'rows':2,'dz':80,'at':'quit','drop':1}]],[['cc0:paper-rip','quit',.9]],hit='quit'),
 sh('and',HA,mv(c(0,520,0,1200,-14,4),c(0,520,0,900,4,0),1.6),DOOR(0,lock=0,open='open')+[['toilet',{'x':0,'y':0,'s':.95,'at':'open','dz':-58}]],[['cc0:impact-wood-light','open',.9],['cc0:success-bell','again',.5]],hit='open'),
])
S.append([
 sh(None,HA,mv([360,420,1350,0,580,0,1250,4],[-60,420,1200,0,600,0,1250,-2],1.4),[P('kr',-300,'cross','focus'),P('to',300,'cross','focus',flip=1),TB(),['text',{'s':'6 : 6','ui':1,'x':540,'y':330,'px':300,'col':'cap','pop':1,'at':'six'}]]+PCS,[['cc0:tick-soft','six',.8],['cc0:tick-soft','six#2',.8]],hit='six#2'),
 sh('and',HA,mv([-300,300,1350,0,640,0,1250,-4],[0,300,1080,0,680,0,1250,1],1.6),[P('kr',0,[[0,'stand'],['wins','lift']],[[0,'focus'],['wins','yell']]),['trophy',{'x':20,'y':-860,'s':.75,'at':'wins'}],['confetti',{'at':'wins'}]],[['crowd','wins',.8],['cc0:stinger-win-brass','wins',.6]],hit='wins'),
 sh('was',OFN,mv(c(30,930,0,820,12,0),c(0,960,0,520,0,0),2),[P('da',0,[[0,'think'],['nobody','shrug']],[[0,'angry'],['nobody','sad']])],[['cc0:question','cheating',.7]],hit='proved'),
 sh('so',{'place':'carpet','time':'day'},mv([-260,300,1350,0,680,0,1250,-4],[0,300,1050,0,720,0,1250,2],1.4),[P('kr',0,'arms','happy'),['trophy',{'x':-330,'y':0,'s':1.5}],['confetti',{'at':'champion'}]],[['cc0:stinger-fanfare-short','champion',.7]],hit='world'),
 sh('with',BA,mv([-260,420,1300,0,560,0,1250,-4],[0,420,1000,0,580,0,1250,1],1.7),[['toilet',{'x':210,'y':0,'s':1.3}],P('kr',-190,[[0,'cross'],['own','up']],'smug'),['trophy',{'x':170,'y':-690,'s':.6,'dz':-10}]],[['cc0:stinger-sax-short','bathroom',.8]],hit='bathroom'),
])
o=json.load(open(R+F['mr-toilet-s2']+'1.json')); cast=o['cast']
cast.update({'kr':{**cast['kr'],'s':1.0,'hv':4},'to':{**cast['to'],'s':1.0,'hv':5,'hairc':1},'da':{**cast['da'],'s':1.0,'hv':1,'hairc':5},'ju':{**cast['ju'],'hv':4},'j2':{'base':'suit','c1':'#5B4A7A','tie':'#F4F6FB','hairc':3,'skin':0,'hv':3,'glasses':1},'d2':{'base':'suit','c1':'#7A3A2A','tie':'#FFD23A','hairc':0,'skin':0,'hv':6},'mg':{'base':'suit','c1':'#2E7F6B','tie':'#F4F6FB','hairc':6,'skin':0,'hv':3}})
D={'mood':'tension','cast':cast,'draw':{'nohook':1}}
if __name__=='__main__': print(save('mr-toilet-s2',S,**D),sum(map(len,S)),'shots')
