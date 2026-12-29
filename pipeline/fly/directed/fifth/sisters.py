from common import *
LV={'place':'room','wall':'#5A7E9A','floor':'#5A4632','window':-390,'time':'day'}; LN={**LV,'time':'night','wall':'#3E4E6E'}; CL={'place':'room','wall':'#6B4A3A','floor':'#3A2A20','window':0,'time':'dusk'}; BA={'place':'room','wall':'#8FC9D6','floor':'#DDE4EE','time':'night'}
CM=lambda x,y,s=.42,kd='p',col='#F4E8D0',**k:['chessman',{'x':x,'y':y,'s':s,'kind':kd,'col':col,**k}]
KS=(('k','#F4E8D0'),('p','#3A3E4E'),('q','#3A3E4E'),('n','#F4E8D0'),('b','#3A3E4E'),('r','#F4E8D0'),('p','#F4E8D0'))
TB=lambda w=560,x=0,**k:['table',{'x':x,'y':0,'w':w,'h':250,'dz':40,**k}]
def men(x=0,y=-272,s=.36,g=78,n=5,dz=70): return [CM(x+(i-(n-1)/2)*g,y,s,*KS[i],dz=dz) for i in range(n)]
S=[]
S.append([
 sh(None,LN,mv([-340,420,1300,20,520,0,1250,-4],[20,420,1020,20,560,0,1250,2],1.3),[P('la',-60,[[0,'think'],['woman','read']],'happy'),TB(620,30),['envelope',{'x':200,'y':-330,'s':.7,'dz':80,'r':-6}],['envelope',{'x':40,'y':-320,'s':.6,'dz':90,'r':8,'at':'letters','pop':1}]],[['cc0:paper-handle-1','letters',.8]],hit='letters'),
 sh('but',DK,mv(c(0,420,0,1200,0,3,1450,6),c(0,420,0,900,0,0,1450,-2),.9),[RAY,['paper',{'x':0,'y':-420,'w':620,'h':460,'head':'LOVE','px':190,'rows':2}],['cross',{'x':0,'y':-420,'size':300,'at':'love','dz':80}]],[['cc0:error-buzz-soft','love',.8]],hit='love'),
 sh('about#2',DK,mv(c(0,420,0,1200,0,3,1450,-6),c(0,420,0,900,0,0,1450,2),1),[RAY,['paper',{'x':0,'y':-420,'w':720,'h':500,'head':'EXPERIMENT','px':100,'rows':3}]],[['cc0:stamp-thud','experiment',.9]],hit='experiment'),
 sh("let's",LV,mv(c(30,930,0,780,14,0),c(0,955,0,430,0,0),1.1),[P('kl',0,[[0,'read'],['kids','omg']],[[0,'happy'],['kids','shock']])],[['cc0:question','kids',.8]],hit='kids'),
 sh('and',DK,mv(c(0,420,0,1500,-12,4),c(0,380,0,1080,0,0),1.5),[RAY,P('s1',-280,[[0,'stand'],['geniuses','cheer']],'happy',s=.72),P('s2',0,[[0,'stand'],['geniuses','cheer']],'happy',s=.66,dz=50),P('jk',280,[[0,'stand'],['geniuses','cheer']],'happy',s=.58),TX('GENIUSES','geniuses',165,'cap')],[['cc0:success-1','geniuses',.7]],hit='geniuses'),
])
S.append([
 sh(None,LV,mv(c(-30,930,0,760,-14,0),c(0,955,0,400,0,0),.8),[P('kl',0,'cheer','yell'),TX('YES!','yes',320,'good')],[['cc0:success-bell','yes',.8]],hit='yes'),
 sh('lászló',LN,mv([340,420,1450,0,520,0,1250,4],[0,420,1080,0,560,0,1250,-2],2.2),[P('la',0,'read','focus',hold=['book',{'s':.5,'rows':5},'both'])]+[['pcards' if 0 else 'brick' if 0 else 'patch',{'x':0,'y':-2,'w':1,'h':1}]]+[['stage',{'x':x,'y':-h0,'w':190+i%2*24,'h':46,'col':col,'dz':60}] for x in (-330,330) for i,(h0,col) in enumerate(((0,'#C2322B'),(46,'#3A8FE0'),(92,'#E0A92E'),(138,'#3FA05A'),(184,'#7A4FA0'),(230,'#C2322B')))],[['cc0:page-turn','hundreds',.8]],hit='geniuses'),
 sh('and#2',LV,mv([-300,420,1200,0,480,0,1250,-4],[0,420,950,0,500,0,1250,2],1.5),[P('la',-210,[[0,'cross'],['not','point']],'smug'),['baby',{'x':200,'y':-120,'s':1.2}],['cross',{'x':200,'y':-240,'size':230,'at':'not','dz':80}]],[['cc0:error-1','not',.7]],hit='born'),
 sh('you',DK,mv(c(0,360,0,1500,14,2),c(0,360,0,1150,0,0),1.2),[RAY,['baby',{'x':-290,'y':-160,'s':1.1}],['arrow',{'a':[-130,-280],'b':[110,-280],'at':'can','dz':30}],['trophy',{'x':270,'y':0,'s':1.45,'at':'make','pop':1}]],[['cc0:whoosh-short','can',.6],['cc0:success-1','make',.8]],hit='make'),
])
S.append([
 sh(None,LV,mv([320,360,1250,0,420,0,1250,4],[0,360,950,0,430,0,1250,-1],1),[['s1',{'x':[[0,520],['susan',0]],'s':.85,'pose':[[0,'run'],['susan','arms']],'face':'happy','flip':1}]],[['cc0:whoosh-short',.05,.7]],hit='susan'),
 sh('she',LV,mv([-320,420,1250,0,400,0,1250,-4],[0,420,980,0,420,0,1250,2],1.2),[['drawers',{'x':-120,'y':0,'s':1.05,'open':'opens'}],P('s1',240,[[0,'eyes'],['drawer','omg']],[[0,'focus'],['drawer','happy']],s=.85,flip=1,dz=60)],[['cc0:switch-1','opens',.8]],hit='drawer'),
 sh('finds',LV,mv(c(0,520,0,700,10,8),c(0,500,0,430,0,4),1),[['drawers',{'x':0,'y':0,'s':1.15,'open':0}],['glow',{'x':0,'y':-520,'s':.9,'dz':-20}]],[['cc0:bell-ding','chess',.8]],hit='chess'),
 sh('and',LV,mv([200,560,900,0,560,0,1250,3],[0,560,620,0,560,0,1250,-1],1),[P('s1',0,'cheer','yell',s=.85),CM(180,-620,.5,'q','#3A3E4E',dz=60,r=12,at="let's",pop=1)],[['cc0:pop-2',"let's",.8]],hit='play'),
 sh('and#2',LV,mv([-320,420,1300,0,540,0,1250,-4],[0,420,1000,0,570,0,1250,2],1.8),[P('la',60,[[0,'think'],["isn't",'shrug']],[[0,'worry'],["isn't",'shy']],dz=-60,fx=[[0,None],["isn't",'sweat']]),TB(600)]+men(0),[['cc0:stinger-pizzicato-short',"isn't",.7]],hit='good'),
])
S.append([
 sh(None,LV,mv(c(0,560,0,700,-10,0),c(0,560,0,420,0,0),.7),[P('s1',0,'hips','smug',s=.85)],[['cc0:bell-ding','she',.8]],hit='is'),
 sh('at',CL,mv([-200,160,900,60,520,0,1250,-4],[0,200,1000,0,560,0,1250,1],2),[P('s1',0,'walk','happy',s=.6,dz=260),P('cl',-270,'cross','flat'),P('o2',20,'think','shock',dz=-80),P('o3',290,'hips','flat',flip=1),['sign',{'x':0,'y':-1180,'s':'CHESS CLUB','px':96,'post':0,'dz':-160}]],[['cc0:stinger-serious-low','full',.6]],hit='men'),
 sh('she#3',CL,mv([300,420,1300,0,400,0,1250,4],[0,420,1000,0,420,0,1250,-2],1.6),[['chair',{'x':-190,'y':0,'s':1}],['pillow',{'x':-190,'y':[[0,-900],['pillow',-190]],'s':.8,'dz':20}],['s1',{'x':-190,'y':[[0,-120],['pillow',-150]],'s':.8,'pose':'sit','face':[[0,'focus'],['pillow','happy']],'dz':40}],TB(520,170)]+men(170),[['cc0:pop-1','pillow',.9]],hit='pillow'),
 sh('and#2' if 0 else 'and',CL,mv([-340,420,1350,20,500,0,1250,-4],[20,420,1050,20,520,0,1250,2],1.6),[P('s1',-280,[[0,'think'],['beats','arms']],[[0,'smug'],['beats','yell']],s=.85,dz=20),P('cl',270,[[0,'think'],['beats','omg']],[[0,'focus'],['beats','scream']],flip=1),TB(420,0),TX('WIN!','beats',260,'good')]+men(0,g=70),[['cc0:success-1','beats',.8]],hit='beats'),
])
S.append([
 sh(None,CL,mv([320,420,1350,0,560,0,1250,4],[0,420,1100,0,600,0,1250,-2],.8),[P('cl',-290,'cross','flat'),P('o2',0,'cross','angry'),P('o3',290,'cross','flat',flip=1)],[['cc0:question','men',.7]],hit='men'),
 sh('i',CL,mv(c(-30,930,0,720,-12,0),c(0,955,0,420,0,0),.9),[P('cl',0,[[0,'stand'],['headache','omg']],[[0,'worry'],['headache','hurt']])],[['cc0:error-buzz-soft','headache',.7]],hit='headache'),
 sh('i#2',CL,mv([260,360,1050,0,620,0,1250,3],[0,360,800,0,640,0,1250,-1],1),[P('o2',0,[[0,'stand'],['stomach','hold']],[[0,'worry'],['stomach','hurt']],fx='sweat')],[['cc0:error-buzz-soft','stomach',.7]],hit='stomach'),
 sh('susan',CL,mv([-360,420,1500,0,540,0,1250,-4],[0,420,1150,0,580,0,1250,2],2.6),[P('su',-190,[[0,'stand'],['healthy','shrug']],[[0,'smug'],['healthy','happy']],dz=60),['stretcher',{'x':[[0,900],['won',300]],'y':-120,'s':.85,'dz':-60}],['cl',{'x':[[0,900],['won',300]],'y':-180,'s':.62,'pose':'lie','face':'hurt','dz':-50}]],[['cc0:whoosh-medium-1s','never',.6],['cc0:stinger-sax-short','healthy',.7]],hit='healthy'),
])
S.append([
 sh(None,LV,mv([300,360,1300,0,420,0,1250,4],[0,360,1050,0,430,0,1250,-2],1.2),[P('s1',-300,'arms','happy',s=.9),['s2',{'x':[[0,600],['little',20]],'s':.72,'pose':[[0,'walk'],['sisters','wave']],'face':'happy','flip':1,'dz':30}],['jk',{'x':[[0,900],['little',300]],'s':.6,'pose':[[0,'walk'],['sisters','cheer']],'face':'happy','flip':1,'dz':50}]],[['cc0:pop-1','two',.7],['cc0:pop-2','little',.7]],hit='sisters'),
 sh('one',LN,mv([-300,420,1350,0,540,0,1250,-4],[0,420,1100,0,560,0,1250,2],1.3),[['door',{'x':150,'y':0,'s':1.1,'open':'finds','dz':-60}],P('la',-190,[[0,'walk'],['finds','eyes']],[[0,'tired'],['finds','shock']])],[['cc0:clock-tick','night',.8],['cc0:switch-1','finds',.8]],hit='finds'),
 sh('sofia',BA,mv([340,460,1450,0,420,0,1250,4],[0,460,1050,0,380,0,1250,-2],2),[['tub',{'x':60,'y':0,'s':1.05,'dz':-80}],P('s2',-230,'sit',[[0,'focus'],['pieces','happy']],s=.8,y=-20,dz=60)]+[CM(-60+i*92,-10,.44,*KS[i],dz=90+i%2*40) for i in range(5)]+[CM(-60+i*110,-286,.4,*KS[(i+3)%7],dz=-20,bob=1) for i in range(3)],[['cc0:stinger-pizzicato-short','bathroom',.7]],hit='bathroom'),
 sh('leave',BA,mv(c(-30,930,0,760,-12,0),c(0,955,0,420,0,0),.8),[P('la',0,'point','yell')],[['boom','leave',.5]],hit='leave'),
 sh('and',BA,mv([-240,420,1000,0,380,0,1250,-3],[0,420,700,0,400,0,1250,1],2.8),[P('s2',0,[[0,'sit'],['they','shrug']],[[0,'shy'],['they','happy']],s=.85)]+[CM([[0,x*2.4],['alone',x]],-6,.52,*KS[i],dz=70+(i%2)*50,sway=1) for i,x in enumerate((-330,-215,215,330))],[['cc0:clock-tick','they',.7],['cc0:clock-tick',"won't",.7],['cc0:clock-tick','leave',.7]],hit="won't"),
])
S.append([
 sh(None,{'place':'carpet'},mv([340,300,1500,0,620,0,1250,4],[0,300,1080,0,680,0,1250,-2],1.8),[P('ju',0,[[0,'stand'],['grandmaster','arms']],[[0,'smug'],['grandmaster','yell']]),['trophy',{'x':-330,'y':0,'s':1.4}],TX('15 YEARS OLD','fifteen',112,'cap')],[['cc0:stinger-fanfare-short','grandmaster',.8]],hit='fifteen'),
 sh('a#2',{'place':'carpet'},mv(c(-30,930,0,720,-10,0),c(0,955,0,430,0,0),.8),[P('ju',0,'cheer','yell'),['confetti',{}],TX('RECORD!','record',185,'good')],[['crowd','world',.8],['cc0:success-1','record',.7]],hit='record'),
 sh('but',HA,mv([0,200,1500,0,700,0,1250,-4],[0,220,1080,0,760,0,1250,1],1.5),[P('ka',0,[[0,'stand'],['kasparov','cross']],'smug')],[['cc0:stinger-serious-low','garry',.8]],hit='kasparov'),
 sh('women',HA,mv(c(30,930,0,700,12,0),c(0,955,0,400,0,0),1.2),[P('ka',0,'shrug','smug')],[['cc0:error-buzz-soft','not',.6]],hit='not'),
 sh('exceptional',HA,mv(c(-20,930,0,600,-10,0),c(0,955,0,330,0,0),1),[P('ju',0,'cross','angry',fx='steam')],[['boom','players',.6]],hit='players'),
])
S.append([
 sh(None,HA,mv([-380,420,1500,0,520,0,1250,-4],[0,420,1150,0,560,0,1250,2],2),[P('ka',-290,'think','smug'),P('ju',290,'think','focus',flip=1),TB(420)]+men(0,g=70)+[TX('2002','2002',250,'cap')],[['cc0:page-turn',.05,.7]],hit='judit'),
 sh('and',HA,mv(c(-30,930,0,640,-12,0),c(0,955,0,350,0,0),.9),[P('ka',0,[[0,'think'],['loses','omg']],[[0,'worry'],['loses','scream']]),TX('LOST!','loses',260,'bad')],[['boom','loses',.9]],hit='loses'),
 sh('nobody',HA,mv([300,420,1250,0,600,0,1250,4],[0,420,950,0,660,0,1250,-1],1.8),[P('ju',150,[[0,'cross'],['headache','shrug']],[[0,'smug'],['headache','happy']],dz=60),P('ka',-220,'cover','hurt',dz=-60,s=.95)],[['cc0:stinger-sax-short','headache',.8]],hit='headache'),
])
cast=castof('mr-sisters-s2')
cast.update({'la':{**cast['la'],'s':1,'hv':3},'kl':{**cast['kl'],'hv':0},'s1':{**cast['s1'],'hv':0},'s2':{**cast['s2'],'long':2,'hv':0,'hairc':1},'jk':{'base':'woman','c1':'#E0A92E','skin':0,'hairc':3,'long':2,'hv':0},'ju':{**cast['ju'],'hv':0,'s':1},'su':{'base':'woman','c1':'#D8262E','skin':0,'hairc':0,'long':2,'hv':0},'ka':{**cast['ka'],'hv':4,'s':1},'cl':{**cast['cl'],'hv':2,'stache':1},'o2':{'base':'suit','c1':'#5A4632','tie':'#E8B93A','hairc':5,'skin':0,'hv':5,'beard':1},'o3':{'base':'suit','c1':'#2F5E4A','tie':'#F4F6FB','hairc':5,'skin':0,'hv':6,'glasses':1}})
done('mr-sisters-s2',S,cast,'bright')
