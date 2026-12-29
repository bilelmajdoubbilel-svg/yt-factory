from common import *
RES={'place':'room','wall':'#7A2F2F','floor':'#4A2A1A','window':-380,'time':'day'}; HOT={'place':'room','wall':'#5A6E8E','floor':'#3A3040','window':-380,'time':'day'}; SW={'place':'street','time':'dusk'}
JE=lambda x,y,s=1,**k:['jeans',{'x':x,'y':y,'s':s,**k}]
TB=lambda w=560,**k:['table',{'x':0,'y':0,'w':w,'h':270,'dz':40,**k}]
PCS=[['chessman',{'x':x,'y':-270,'s':.42,'kind':kd,'col':cl,'dz':60}] for x,kd,cl in ((-170,'k','#F4E8D0'),(-70,'p','#F4E8D0'),(60,'p','#3A3E4E'),(170,'q','#3A3E4E'))]
ROPE=lambda y=-330:[['stage',{'x':x,'y':0,'w':44,'h':420,'col':'#E8B93A','dz':70}] for x in (-40,400)]+[['stage',{'x':180,'y':-330,'w':400,'h':46,'col':'#C2322B','dz':74}]]
S=[]
S.append([
 sh(None,HA,mv([-340,420,1400,0,560,0,1250,-5],[-60,420,1150,0,580,0,1250,2],2),[P('mc',-240,[[0,'walk'],["isn't",'omg']],[[0,'smug'],["isn't",'shock']]),P('of',230,[[0,'stand'],["isn't",'push']],'angry',flip=1,dz=30),TX('#1','best',260,'cap',to="isn't")],[['cc0:bell-ding','best',.5],['cc0:error-buzz-soft',"isn't",.8]],hit="isn't"),
 sh('because',HA,mv([0,560,900,0,520,0,1250,0],[0,230,640,0,215,0,1250,-2],1.1,'expo' if 0 else None),[P('mc',0,'stand','worry')],[['cc0:whoosh-short',.1,.7],['boom','pants',.8]],hit='pants'),
])
S.append([
 sh(None,ST,mv([360,260,1700,0,620,0,1250,4],[40,260,1350,0,660,0,1250,-2],1.8),[['sign',{'x':-220,'y':-20,'s':'NEW YORK','px':100,'post':330}],['trophy',{'x':240,'y':0,'s':1.7}]],[['cc0:stinger-intro-bells',.1,.6]],hit='york'),
 sh('magnus',RES,mv([-380,420,1300,0,560,0,1250,-4],[60,420,1100,0,580,0,1250,2],2),[['mc',{'x':[[0,-60],['hurry',-60],['hurry+.5',420]],'s':1,'pose':[[0,'wave'],['meeting','stand'],['hurry','run']],'face':[[0,'happy'],['hurry','worry']],'dz':-60,'fx':[[0,None],['hurry','sweat']]}],TB(720),['pizza',{'x':-190,'y':-330,'s':.32,'dz':60}],['clock',{'x':250,'y':-1010,'s':.85,'dz':-120}]],[['cc0:pop-1','lunch',.5],['cc0:clock-tick','hurry',.9]],hit='hurry'),
 sh('shirt',DK,mv(c(0,300,0,1150,0,2,1450,8),c(0,300,0,850,0,0,1450,-2),.6),[RAY,['shirt',{'x':0,'y':-60,'s':1.2,'col':'#F4F6FB'}],['check',{'x':210,'y':-160,'size':90,'at':'shirt+.15','pop':1,'dz':60}]],[['cc0:whoosh-short',.02,.8]],hit='shirt'),
 sh('jacket',DK,mv(c(0,300,0,1150,0,2,1450,-8),c(0,300,0,850,0,0,1450,2),.6),[RAY,['shirt',{'x':0,'y':-60,'s':1.25,'col':'#26232F'}],['check',{'x':210,'y':-160,'size':90,'at':'jacket+.15','pop':1,'dz':60}]],[['cc0:whoosh-short',.02,.8]],hit='jacket'),
 sh('he#2',DK,mv(c(0,170,0,1250,0,4,1450,6),c(0,170,0,900,0,0,1450,-2),1.2),[RAY,['sneaker',{'x':0,'y':-60,'s':.95,'col':'#3A2A20','col2':'#5A4030'}],['check',{'x':230,'y':-300,'size':100,'at':'shoes','pop':1,'dz':60}]],[['cc0:check-mark','shoes',.9]],hit='shoes'),
 sh('but',HOT,mv(c(20,930,0,760,10,0),c(0,960,0,480,0,0),1.7),[P('mc',0,[[0,'up'],['forgets','stand']],[[0,'smug'],['one','flat']])],[['cc0:question','forgets',.8]],hit='thing'),
])
S.append([
 sh(None,HA,mv(c(0,620,0,900,0,0),c(0,235,0,560,0,0),.6),[P('mc',0,'stand','flat')],[['cc0:stinger-hit-short',.05,.9]],hit='jeans'),
 sh('and',HA,mv([-300,560,1300,0,600,0,1250,-4],[0,600,1050,0,600,0,1250,1],1.2),[['board',{'x':0,'y':-620,'w':640,'h':760,'v':'DRESS CODE','px':84} if 0 else {'x':0,'y':-1010,'w':760,'h':220,'v':'DRESS CODE'}],JE(0,-280,1.35),['cross',{'x':0,'y':-560,'size':230,'at':'not','dz':80}]],[['cc0:stamp-thud','not',.9]],hit='not'),
 sh('two',HA,mv(c(-30,900,0,860,-12,2),c(0,940,0,560,0,0),1.2),[P('of',0,[[0,'hold'],['please','hips']],[[0,'flat'],['please','smug']]),N([[0,0],['hundred',200]],'$#',260,'bad')],[['cc0:cash-register-cha-ching','dollars',.8]],hit='please'),
 sh('and#2',HA,mv([360,300,1200,0,640,0,1250,4],[40,300,980,0,660,0,1250,-2],1.8),[P('mc',0,[[0,'stand'],['okay','shrug'],["i'll",'wave']],[[0,'flat'],["i'll",'smug']]),B('TOMORROW!',250,-1230,at='tomorrow',pop=1)],[['cc0:pop-1','okay',.6]],hit='tomorrow'),
 sh('and#3',HA,mv(c(-20,940,0,640,-8,0),c(0,960,0,340,0,0),1.4),[P('of',0,[[0,'cross'],['now','yell']],[[0,'angry'],['now','scream']],fx=[[0,None],['now','steam']]),TX('NOW!','now',330,'bad',y=380)],[['cc0:error-buzz-soft','no',.6],['boom','now',.8]],hit='now'),
])
S.append([
 sh(None,HA,mv([-340,300,1250,0,620,0,1250,-4],[0,300,1000,0,640,0,1250,2],2),[P('mc',-220,[[0,'stand'],['not','cross']],[[0,'flat'],['not','angry']]),P('of',220,[[0,'stand'],['not','cross']],'angry',flip=1)],[['cc0:stinger-serious-low','not',.6]],hit='not'),
 sh("it's#2",DK,mv(c(0,380,0,1500,0,6,1450,8),c(0,420,0,950,0,0,1450,-3),1.8),[RAY,['fist',{'x':0,'y':[[0,200],['principle',-380]],'s':1.35,'arm':900,'sleeve':'#26232F'}]],[['boom','principle',.9]],hit='principle'),
 sh('so',HA,mv([420,420,1500,0,520,0,1250,4],[-40,420,1300,0,540,0,1250,-2],1.4),[P('p1',-290,'eyes','focus'),['chair',{'x':290,'y':0,'s':1,'dz':-30}],TB(480)]+PCS,[['cc0:bell-ding','round',.7]],hit='starts'),
 sh('without',DK,mv(c(0,330,0,1450,-18,5),c(0,470,0,1230,2,0),1.9),[RAY,['chair',{'x':0,'y':0,'s':1.35}],['sign',{'x':0,'y':-880,'s':'#1','px':190,'post':0,'dz':-20}],COB('without')],[['cc0:downlifter-2s','without',.5]],hit='one'),
])
S.append([
 sh(None,SW,mv([400,260,1500,60,560,0,1250,4],[-40,260,1250,0,580,0,1250,-2],1.4),[['snow',{}],['mc',{'x':[[0,-260],[1.6,300]],'s':1,'pose':'walk','face':'smug','hold':['suitcase',{'s':.45},'F']}]],[['cc0:whoosh-soft',.1,.7]],hit='leaves'),
 sh('he#2',SEA,mv([-380,300,1400,0,560,0,1250,-4],[40,300,1000,0,640,0,1250,2],2.6),[P('mc',0,[[0,'think'],['nicer','cheer']],[[0,'flat'],['nicer','happy']]),['suitcase',{'x':-290,'y':0,'s':1}],['palm',{'x':150,'y':0,'s':1.35,'w':640,'dz':-140}]],[['cc0:stinger-steel-drums-short','weather',.8]],hit='nicer'),
])
S.append([
 sh(None,DK,mv(c(0,640,0,1300,0,0,1450,-9),c(0,640,0,950,0,0,1450,2),.9),[RAY,['calendar',{'x':0,'y':-640,'s':1.6,'big':2,'top':'DAYS'}]],[['cc0:page-turn',.05,.8]],hit='later'),
 sh('the',HO,mv([360,360,1300,0,640,0,1250,4],[40,360,1080,0,660,0,1250,-2],1.6),[['board',{'x':0,'y':-1010,'w':820,'h':260,'v':'NO JEANS','dz':-120}],['cross',{'x':0,'y':-1010,'size':150,'at':'change','dz':-60}],P('of',-250,[[0,'stand'],['change','up']],[[0,'worry'],['change','flat']]),P('o2',250,[[0,'think'],['change','up']],'worry',flip=1)],[['cc0:pencil-write','change',.9]],hit='change'),
 sh('small',DK,mv(c(0,640,0,1300,-12,2),c(0,640,0,1000,2,0),1.6),[RAY,JE(0,-190,1.7),['check',{'x':150,'y':-560,'size':190,'at':'okay','pop':1,'dz':80}]],[['cc0:success-bell','okay',.8]],hit='okay'),
 sh('and',HOT,mv(c(-40,930,0,900,-14,2),c(0,955,0,470,0,0),2.8),[P('mc',0,[[0,'read'],['definitely','up']],[[0,'smug'],['definitely','happy']],hold=['smart',{'s':.3},'F'])],[['cc0:keyboard-typing-1s','writes',.7],['cc0:send-whoosh-up','tomorrow',.8]],hit='jeans'),
])
S.append([
 sh(None,CA,mv([420,240,1500,40,560,0,1250,4],[-40,240,1200,0,600,0,1250,-2],1.5),[['mc',{'x':[[0,-300],[1.7,120]],'s':1,'pose':'walk','face':'smug'}],['trophy',{'x':350,'y':0,'s':1.4,'dz':-60}]],[['crowd','final',.7]],hit='final'),
 sh("it's",HA,mv([-420,420,1300,0,560,0,1250,-4],[40,420,1150,0,580,0,1250,2],1),[P('mc',-300,'eyes','focus'),P('ne',300,'eyes','focus',flip=1),TB(),TX('TIE!','tie',330,'cap')]+PCS,[['cc0:tick-soft','tie',.9]],hit='tie'),
 sh('so',HA,mv([340,360,1200,0,620,0,1250,4],[20,360,980,0,650,0,1250,-2],1.9),[P('mc',-210,[[0,'think'],['share','wave']],[[0,'smug'],['share','happy']]),P('ne',220,[[0,'cross'],['share','omg']],[[0,'focus'],['share','shock']],flip=1)],[['cc0:pop-1','share',.7]],hit='share'),
 sh('for',CA,mv([0,900,1600,0,560,0,1250,-4],[0,420,1250,0,640,0,1250,2],2.3),[P('mc',-220,[[0,'stand'],['champions','lift']],[[0,'happy'],['champions','yell']]),P('ne',220,[[0,'stand'],['champions','cheer']],[[0,'happy'],['champions','yell']],flip=1),['trophy',{'x':0,'y':0,'s':1.1,'dz':60}],['confetti',{'at':'two'}],TX('1ST TIME EVER','first',130,'cap',to='two')],[['cc0:stinger-fanfare-short','two',.8],['crowd','champions',.8]],hit='champions'),
 sh('and#2',CA,mv(c(0,640,0,1050,0,0),c(-200,215,0,560,-6,0),1.3),[P('mc',-200,'stand','smug'),P('ne',220,'stand','happy',flip=1)],[['cc0:whoosh-short','one',.6],['cc0:stinger-sax-short','jeans',.7]],hit='jeans'),
])
S.append([
 sh(None,DK,mv(c(0,300,0,1450,-26,7),c(0,320,0,1000,6,0),1),[RAY,JE(0,-60,1.75)],[['cc0:question','pants',.7]],hit='pants'),
 sh('he',HO,mv([0,1100,1500,0,520,0,1250,4],[0,620,1300,0,580,0,1250,-2],1.6),[['crowd',{'x':0,'y':0,'dz':120,'n':7,'pose':'up','face':'yell','size':.62}] if 0 else ['stage',{'x':0,'y':0,'w':820,'h':230,'col':'#6B3E20','dz':-40}],P('mc',-220,'point','smug',y=-230,dz=-40),JE(170,-250,1.25,dz=-20),['heart' if 0 else 'gavel',{'x':-40,'y':-240,'s':.7,'hit':'sells','dz':40}]],[['cc0:impact-wood-light','sells',.9]],hit='charity'),
 sh('for#2',DK,mv(c(0,400,0,1500,16,6),c(0,400,0,1050,-2,0),2.4),[RAY,JE(0,-60,1.5)]+[['moneybag',{'x':x,'y':0,'s':.85,'at':f'thousand+{i*.15:.2f}','drop':1,'dz':70}] for i,x in enumerate((-330,330,-200,200))]+[N([[0,0],['thousand',36000],['dollars',36100]],'$#',200,'good')],[['cc0:cash-register-cha-ching','thousand',.8],['cc0:coins-clink-sequence','hundred',.6]],hit='dollars'),
 sh('plus',ST,mv([-380,300,1350,0,560,0,1250,-4],[20,300,1100,0,600,0,1250,2],1.9),[['store',{'x':140,'y':0,'s':.9,'dz':-300,'label':'POST','col':'#3A6FB0'}],P('mc',-150,[[0,'hold'],['shipping','shrug']],[[0,'flat'],['shipping','smug']],hold=['parcel',{'s':.75,'to':'shipping' if 0 else None} if 0 else {'s':.75},'both']),N(74,'+$#',250,'cap')],[['cc0:coin-drop','seventy-four',.9],['cc0:stinger-sax-short','shipping',.6]],hit='shipping'),
])
cast=castof('mr-jeans-s2')
cast.update({'mc':{'base':'suit','c1':'#26232F','tie':'#F4F6FB','leg':'#3F74C4','skin':0,'hairc':3,'hv':5,'s':1},'of':{**cast['of'],'s':1,'hv':3},'p1':{**cast['p1'],'hv':4,'glasses':1},'o2':{'base':'suit','c1':'#5A3A5E','tie':'#FFD23A','hairc':3,'skin':1,'hv':1,'glasses':1},'ne':{'base':'suit','c1':'#3A5F4A','tie':'#26232F','hairc':1,'skin':0,'hv':6}})
done('mr-jeans-s2',S,cast,'bright')
