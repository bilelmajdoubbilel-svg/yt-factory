from common import *
ES={'place':'esport'}; RN={'place':'room','wall':'#3A3E6E','floor':'#1E2236','window':-380,'time':'night'}; RM={'place':'room','wall':'#C98E4A','floor':'#6B3A24','window':-300,'time':'day'}; HT={'place':'room','wall':'#A9D9DE','floor':'#E4ECF0','window':-420,'time':'night'}
desk=lambda x,show,s=1.05,dz=-60,**k:[['table',{'x':x,'y':0,'w':420,'h':330,'dz':dz-10}],['monitor',{'x':x,'y':-330,'s':s,'show':show,'dz':dz,**k}]]
S=[]
S.append([
 sh(None,ES,mv([-420,480,1300,0,540,0,1250,-5],[-20,520,980,20,560,0,1250,2],1.6),desk(230,'code',1.2)+[P('bu',-150,[[0,'hold'],['computers','up']],[[0,'focus'],['computers','happy']],hold=['keyboard',{'s':.42},'both'])],[['cc0:keyboard-typing-1s','test',.8]],hit='computers'),
 sh('and',ES,mv(c(0,900,0,1000,-12,2),c(0,955,0,430,0,0),1.1),[P('bu',0,[[0,'hold'],['against','omg']],[[0,'focus'],['against','scream']]),P('p1',-330,'cross','angry',dz=-160),P('p2',330,'cross','angry',dz=-160,flip=1)],[['cc0:riser-short-2s','suddenly',.5],['boom','against',.6]],hit='against'),
 sh('for',DK,mv(c(0,330,0,1450,0,7),c(0,340,0,1130,0,0),1.4),[RAY]+[['moneybag',{'x':x,'y':0,'s':.95,'at':f'half+{i*.12:.2f}','drop':1,'dz':z}] for i,(x,z) in enumerate(((0,60),(-330,0),(330,0),(-170,-120),(170,-120)))]+[N(500000,'$#',165,'cap')],[['cc0:cash-register-cha-ching','half',.9]],hit='million'),
])
S.append([
 sh(None,HO,mv([380,460,1700,0,560,0,1250,4],[0,460,1350,0,600,0,1250,-1],2),[['table',{'x':-60,'y':0,'w':980,'h':300,'dz':-140}]]+[['monitor',{'x':x,'y':-300,'s':.8,'show':'off','dz':-130}] for x in (-380,-60,260)]+[P('ep',340,[[0,'think'],['need','point']],[[0,'worry'],['need','yell']],flip=1,dz=40),TX('2019','2019',240,'cap')],[['cc0:page-turn',.05,.6],['cc0:pop-1','few',.6]],hit='people'),
 sh('one',HO,mv([-360,480,1150,0,640,0,1250,-4],[0,520,900,0,680,0,1250,1],1.4),[P('bu',0,[[0,'stand'],['butter','wave']],[[0,'shy'],['butter','happy']]),P('w1',-330,'read','flat',dz=-120),P('m1',330,'phone','flat',dz=-120,flip=1)],[['cc0:pop-2','butter',.8]],hit='butter'),
 sh('yes',HO,mv(c(0,955,0,620,0,0),c(0,955,0,400,0,0),1.0),[P('bu',0,[[0,'shrug'],['butter#2','hips']],[[0,'flat'],['butter#2','smug']]),TX('BUTTER!','butter#2',235,'cap')],[['cc0:stinger-pizzicato-short','butter#2',.8]],hit='butter#2'),
 sh("he's",RM,mv([-320,380,1350,0,560,0,1250,-4],[40,380,1100,0,580,0,1250,2],2.2),[['sofa',{'x':-20,'y':-20,'s':1.15,'col':'#5B3FB0'}],['bu',{'x':-60,'s':.98,'pose':'sit','face':[[0,'focus'],['months','yell']],'y':-165,'dz':20,'hold':['gamepad',{'s':.4,'buzz':1},'both']}],['calendar',{'x':300,'y':-930,'s':.62,'big':3,'top':'MONTHS','dz':-160,'at':9}] if 0 else ['clock',{'x':300,'y':-1000,'s':.7,'dz':-160}]],[['cc0:keyboard-typing-1s','played',.6]],hit='months'),
])
S.append([
 sh(None,ES,mv([420,360,1500,0,560,0,1250,5],[0,380,1150,0,620,0,1250,-1],1.5),[P('bu',0,[[0,'stand'],['pro','cross']],[[0,'happy'],['pro','smug']]),['shades',{'x':52,'y':-752,'s':1.7,'at':'pro','drop':1,'dz':12}],P('p2',-340,'stand','worry',dz=-120),P('p3',340,'stand','worry',dz=-120,flip=1)],[['cc0:stinger-sax-short','pro',.7]],hit='pro'),
 sh('free',HO,mv([-380,520,1200,0,600,0,1250,-4],[20,540,950,0,640,0,1250,1],1),[['table',{'x':0,'y':0,'w':1000,'h':300,'dz':90}],['pizza',{'x':-280,'y':-330,'s':.55,'dz':110}],['plates',{'x':300,'y':-290,'n':5,'s':.7,'dz':110}],P('bu',0,'cheer','yell',dz=-20)],[['cc0:pop-1','food',.8]],hit='food'),
 sh('a#2',HT,mv([360,560,1300,0,480,0,1250,4],[0,560,1050,0,500,0,1250,-1],1.2),[['bed',{'x':60,'y':0,'s':1.25,'dz':-60}],P('bu',-250,[[0,'arms'],['hotel','cheer']],'happy',dz=60)],[['cc0:pop-2','hotel',.8]],hit='hotel'),
 sh('and',ES,mv([-400,520,1300,0,560,0,1250,-4],[0,540,1000,-20,600,0,1250,1],2.6),desk(-220,'aim',1.0,-90)+[P('p1',-330,'yell','yell',dz=-160),P('bu',60,[[0,'hold'],['pretends','cover'],['fall','sit']] if 0 else [[0,'hold'],['fall','sad']],[[0,'focus'],['pretends','smug'],['fall','sleep']],dz=40),B('Zzz',250,-1080,px=130,at='asleep',pop=1)],[['cc0:keyboard-typing-1s','match',.7],['cc0:downlifter-2s','fall',.5]],hit='asleep'),
])
S.append([
 sh(None,ES,mv([380,420,1500,0,520,0,1250,4],[0,420,1050,0,500,0,1250,0],2.6),[['gchair',{'x':0,'y':0,'s':1.2,'col':'#C2322B'}],P('p4',[[0,40],["can't",40],['play',1300]],[[0,'stand'],["can't",'walk']],[[0,'flat'],["can't",'sad']],dz=80),COB('empty'),TX('EMPTY','empty',250,'bad')],[['cc0:whoosh-medium-1s',"can't",.7],['cc0:stinger-serious-low','empty',.7]],hit='empty'),
 sh('and',HO,mv([-380,500,1350,0,620,0,1250,-4],[0,520,1050,0,680,0,1250,1],1.7),[P('ep',-210,'think','worry'),P('m1',210,[[0,'think'],['guy','up']],[[0,'focus'],['guy','yell']],flip=1),['thought',{'x':20,'y':-1230,'w':430,'h':260,'at':'guy','pop':1}],['bu',{'x':20,'y':-1110,'s':.27,'pose':'sad','face':'sleep','at':'guy','dz':30}]],[['cc0:question','remembers',.6]],hit='guy'),
 sh('what',HO,mv(c(0,930,0,900,12,1),c(0,955,0,480,0,0),1.5),[P('ep',0,[[0,'think'],['butter','up']],[[0,'worry'],['butter','yell']]),TX('BUTTER!','butter',235,'cap')],[['cc0:bell-ding','butter',.9]],hit='butter'),
])
S.append([
 sh(None,SN,mv([-400,700,1500,0,720,0,1250,-5],[60,700,1200,0,720,0,1250,2],1.4),[['envelope',{'x':[[0,-900],['write',-300],['email',160]],'y':[[0,-900],['write',-640],['email',-760]],'s':1.5,'r':-8}]],[['cc0:send-whoosh-up','email',.9]],hit='email'),
 sh('and',HT,mv([380,560,1400,0,480,0,1250,4],[0,580,1100,-20,500,0,1250,-1],1.7),[['bed',{'x':60,'y':0,'s':1.25,'dz':-60}],['bu',{'x':90,'y':-215,'s':.8,'r':-82,'pose':'stand','face':'sleep','dz':0}] if 0 else P('bu',-240,[[0,'phone'],["doesn't",'shrug']],[[0,'flat'],["doesn't",'smug']],dz=60),COB("doesn't")],[['cc0:error-buzz-soft','read',.7]],hit='read'),
 sh('not',HT,mv(c(0,900,0,950,-14,2),c(0,955,0,430,0,0),1.7),[P('bu',0,[[0,'read'],['night','omg']],[[0,'tired'],['night','scream']],hold=['smart',{'s':.3,'to':'night'},'F']),['clock',{'x':-330,'y':-1020,'s':.7,'dz':-220}]],[['cc0:clock-tick','middle',.9],['boom','night',.7]],hit='night'),
])
S.append([
 sh(None,DK,mv(c(0,300,0,1300,14,6),c(0,320,0,900,0,0),1.6),[RAY,['smart',{'x':0,'y':-320,'s':1.5,'z':1.5,'shake':['rings',22,4]}],['text',{'s':'CALL','x':0,'y':-430,'px':130,'col':'good','pop':1,'at':'rings','dz':40}],['text',{'s':'11:00','x':0,'y':-590,'px':130,'col':'cap','pop':1,'at':'eleven','dz':40}]],[['ring','rings',.9]],hit='rings'),
 sh('do',HO,mv([360,520,1200,0,640,0,1250,4],[0,520,950,0,680,0,1250,-1],1.1),[P('ep',0,[[0,'phone'],['play','point']],[[0,'worry'],['play','yell']])],[['cc0:pop-1','play',.6]],hit='play'),
 sh('what',RM,mv([0,300,1500,0,700,0,1250,3],[0,300,1150,0,760,0,1250,-1],1.2),[P('bu',0,'jump' if 0 else 'cheer','yell',y=[[0,0],['question',-150],['question+.35',0]]),['confetti',{'at':'question'}]],[['cc0:stinger-energetic-hit','question',.8]],hit='question'),
])
S.append([
 sh(None,ES,mv([-440,420,1500,0,560,0,1250,-4],[0,440,1200,0,600,0,1250,1],1.6),[['table',{'x':0,'y':0,'w':1150,'h':300,'dz':110}],P('p1',-330,'cross','smug'),P('bu',0,'shy' if 0 else 'hold','shy'),P('p2',330,'cross','smug',flip=1)],[['crowd','stars',.6]],hit='stars'),
 sh('one',SR if 0 else ST,mv([360,300,1600,0,420,0,1250,4],[0,300,1300,0,440,0,1250,-1],2),[['sportscar',{'x':[[0,-1300],['lamborghini',-110]],'y':0,'s':1.12,'col':'#F2C230','go':1}],P('p3',340,'arms','smug',at='lamborghini',pop=1,dz=60)],[['cc0:whoosh-long-2s','came',.8]],hit='lamborghini'),
 sh('and',ES,mv([-300,560,1200,0,600,0,1250,-4],[60,560,900,60,640,0,1250,2],1.9),desk(260,'aim',1.15,-60)+[P('bu',-140,[[0,'hold'],['takes','push']],[[0,'focus'],['takes','yell']])],[['cc0:keyboard-typing-1s','first',.8]],hit='takes'),
 sh('takes',ES,mv(c(0,930,0,800,10,0),c(0,955,0,420,0,0),1),[P('p1',0,[[0,'stand'],['real','omg']],[[0,'smug'],['real','scream']]),TX('OUT!','out',290,'bad')],[['crack','out',.8],['crowd','pro',.7]],hit='real'),
])
S.append([
 sh(None,ES,mv([380,380,1500,0,560,0,1250,4],[0,400,1150,0,640,0,1250,-1],2.2),[P('bu',0,[[0,'stand'],['one','up']],[[0,'worry'],['one','yell']]),TX('1 POINT','one',235,'good'),['crowd',{'x':0,'y':0,'n':11,'dz':-320}]],[['cc0:success-bell','one',.8],['cc0:success-bell','one#2',.6]],hit='one#2'),
 sh("that's",DK,mv(c(0,500,0,1350,-12,4),c(0,520,0,1000,0,0),1.4),[RAY,['stage',{'x':0,'y':-620,'w':620,'h':90,'col':'#5B3FB0','s':'TOP 10'}],P('bu',0,'shrug','shy',s=.7),TX('#46','forty-six',300,'cap')],[['cc0:downlifter-2s','place',.5]],hit='forty-six'),
 sh('but',ES,mv([-420,420,1600,0,560,0,1250,-4],[0,440,1300,0,620,0,1250,1],2),[P(n,x,[[0,'cross'],['zero','cover']],[[0,'smug'],['zero','sad']],dz=z) for n,x,z in (('p1',-340,0),('p2',-115,0),('p3',115,0),('p4',340,0))]+[TX('0','zero',330,'bad')],[['cc0:error-buzz-soft','zero',.9]],hit='zero'),
 sh('the#2',ES,mv([300,500,1300,0,620,0,1250,4],[0,540,820,0,740,0,1250,0],2.4),[P('bu',0,[[0,'hold'],['beat','hips']],[[0,'happy'],['beat','smug']]),P('p1',-350,'sad','sad',dz=-150),P('p2',350,'sad','angry',dz=-150,flip=1),['confetti',{'at':'beat'}]],[['cc0:stinger-win-brass','beat',.8],['crowd','beat',.8]],hit='beat'),
])
cast={'bu':{'base':'man','c1':'#F2C230','skin':0,'hairc':2,'hv':2,'top':'hoodie','s':1},'ep':{'base':'suit','c1':'#5B3FB0','tie':'#FFD23A','hairc':0,'hv':3,'s':1},
'p1':{'base':'man','c1':'#D8262E','leg':'#26232F','hat':'headset','skin':0,'hairc':1,'hv':1},'p2':{'base':'man','c1':'#2F6FD0','leg':'#26232F','hat':'headset','skin':3,'hairc':0,'hv':4},'p3':{'base':'man','c1':'#2F9E6B','leg':'#26232F','hat':'headset','skin':1,'hairc':0,'hv':5},'p4':{'base':'man','c1':'#FF8A3A','leg':'#26232F','hat':'headset','skin':0,'hairc':3,'hv':6},
'm1':{'base':'man','c1':'#3FC1A5','skin':2,'hairc':0,'hv':1},'w1':{'base':'woman','c1':'#E86AA6','skin':0,'hairc':2,'long':2,'hv':0}}
done('sc-butter-s1',S,cast,'drive')
