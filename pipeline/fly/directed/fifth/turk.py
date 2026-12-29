from common import *
HL={'place':'hall'}; YR={'place':'room','wall':'#7A3B2E','floor':'#3A2420','window':-380,'time':'night'}; HOT={'place':'street','time':'day'}
AU=lambda x=0,s=1,**k:['automaton',{'x':x,'y':0,'s':s,**k}]
CM=lambda x,y,s=.42,kd='p',col='#F4E8D0',**k:['chessman',{'x':x,'y':y,'s':s,'kind':kd,'col':col,**k}]
KS=(('k','#F4E8D0'),('p','#3A3E4E'),('q','#3A3E4E'),('n','#F4E8D0'),('b','#3A3E4E'),('r','#F4E8D0'),('p','#F4E8D0'))
def fly(at,x0=0,y0=-366,s=.4,dz=60): return [CM([[0,x0-120+i*42],[f'{at}+.2',x0-120+i*42],[f'{at}+.75',x0-420+i*140]],[[0,y0],[f'{at}+.2',y0],[f'{at}+.45',y0-260-(i%3)*70],[f'{at}+.8',-20]],s,kd,cl,dz=dz+i*8,r=[[0,0],[f'{at}+.2',0],[f'{at}+.8',(i%2*2-1)*110]]) for i,(kd,cl) in enumerate(KS)]
def lying(n=9,y=0,s=.62): return [CM(-470+i*118,y-26,s,*KS[i%7],r=(i%2*2-1)*(82+i%3*9),dz=(i%3)*90-90) for i in range(n)]
S=[]
S.append([
 sh(None,HL,mv([-380,420,1500,20,540,0,1250,-5],[20,440,1150,20,560,0,1250,2],1.4),[AU(-190,1),P('na',250,'think','focus',flip=1,dz=40)],[['cc0:stinger-serious-low',.03,.6]],hit='robot'),
 sh('and',HL,mv(c(30,930,0,760,14,0),c(0,955,0,430,0,0),1.2),[P('na',0,'cover',[[0,'eyes'],['cheating','smug']][1:] and [[0,'shy'],['cheating','smug']]),CM(190,-560,.5,'q','#3A3E4E',dz=60,r=-14)],[['cc0:question','cheating',.7]],hit='cheating'),
 sh('so',HL,mv([260,420,1500,0,440,0,1250,4],[-20,420,1250,0,420,0,1250,-2],2),[AU(-60,1.05,arm='throws',shake=['throws',16,3]),P('na',330,[[0,'think'],['throws','omg']],[[0,'smug'],['throws','shock']],flip=1,dz=-60)]+fly('throws',-60,-384),[['cc0:whoosh-short','throws',.9],['cc0:impact-wood-light','everything',.9],['cc0:coins-handful-2','floor',.4]],hit='floor'),
])
S.append([
 sh(None,YR,mv([-360,520,1500,-60,520,0,1250,-4],[20,520,1200,0,560,0,1250,2],1.5),[P('g1',20,'eyes','focus',dz=-60),['candle',{'x':-260,'y':0,'s':1.6}],['candle',{'x':270,'y':0,'s':1.2,'seed':3}],TX('1809','1809',290,'cap',y=420)],[['cc0:page-turn',.05,.7],['cc0:stinger-intro-bells','1809',.4]],hit='1809'),
 sh('no',DK,mv(c(0,300,0,1200,0,2,1450,5),c(0,300,0,980,0,0,1450,-2),.9),[RAY,['bolt',{'x':0,'y':-40,'s':1.7}],['cross',{'x':0,'y':-300,'size':260,'at':'electricity','dz':80}]],[['cc0:stamp-thud','electricity',.8]],hit='electricity'),
 sh('no#2',DK,mv(c(0,260,0,1200,0,2,1450,-5),c(0,260,0,980,0,0,1450,2),.9),[RAY,['monitor',{'x':0,'y':0,'s':1.35,'show':'code'}],['cross',{'x':0,'y':-300,'size':260,'at':'computers','dz':80}]],[['cc0:stamp-thud','computers',.8]],hit='computers'),
 sh('just',HL,mv(c(0,720,0,620,0,0),c(0,480,0,1300,0,2),1.7),[AU(0,1.1)],[['cc0:swell-soft-3s',.05,.5]],hit='gears'),
 sh('you',DK,mv(c(0,700,0,1200,14,0,1450,-6),c(0,700,0,900,0,0,1450,2),1.1),[RAY,['gear',{'x':-140,'y':-780,'size':230,'spin':2.2,'col':'#E8B93A'}],['gear',{'x':190,'y':-560,'size':150,'spin':-3.3,'col':'#C9A06A'}]],[['cc0:select-1','wind',.7],['cc0:select-2','up',.7]],hit='wind'),
 sh('and',HL,mv([340,420,1250,0,540,0,1250,4],[0,420,1050,0,560,0,1250,-2],1.3),[AU(0,1.1,arm='plays'),CM([[0,90],['plays',90],['plays+.4',-150]],-400,.42,'n','#F4E8D0',dz=60)],[['cc0:impact-wood-light','plays',.9]],hit='chess'),
])
S.append([
 sh(None,HL,mv([-340,420,1350,20,560,0,1250,-4],[20,420,1080,20,580,0,1250,2],1.6),[AU(-200,.95),P('fr',240,[[0,'think'],['benjamin','omg']],[[0,'focus'],['benjamin','shock']],flip=1,dz=40),['stamp',{'x':200,'y':-360,'s':'LOST','px':150,'at':'franklin','dz':110,'r':-8}]],[['cc0:stamp-thud','franklin',.9]],hit='franklin'),
 sh('now',CA,mv([0,300,1700,0,520,0,1250,4],[0,300,980,0,700,0,1250,-1],1.3),[P('na',0,[[0,'walk'],['turn','hips']],'smug',y=0),['flag',{'x':-330,'y':0,'s':.8,'kind':'fr','dz':-160}]],[['cc0:stinger-win-brass',.05,.6]],hit='turn'),
 sh('the',HL,mv([-320,760,1000,0,380,0,1250,-5],[0,720,820,0,360,0,1250,2],2),[['table',{'x':0,'y':0,'w':700,'h':270}],CM(-230,-290,.6,'k','#3A3E4E',dz=20),CM([[0,-60],['move',-60],['move+.3',110]],[[0,-290],['move',-290],['move+.15',-430],['move+.3',-290]],.6,'q','#F4E8D0',dz=60),['cross',{'x':120,'y':-400,'size':160,'at':"isn't",'dz':110}]],[['cc0:impact-wood-light','move',.8],['cc0:error-buzz-soft',"isn't",.8]],hit='allowed'),
 sh('the#2',HL,mv([320,440,1200,0,560,0,1250,4],[0,440,980,0,560,0,1250,-2],1.3),[AU(0,1.1,arm='puts'),CM([[0,150],['puts',150],['puts+.45',-130]],[[0,-402],['puts',-402],['puts+.2',-560],['puts+.45',-402]],.44,'q','#F4E8D0',dz=60)],[['cc0:impact-wood-light','back',.9]],hit='back'),
])
S.append([
 sh(None,HL,mv(c(-30,930,0,740,-14,0),c(0,955,0,430,0,0),.8),[P('na',0,'cover',[[0,'shy'],['again','smug']])],[['cc0:question','again',.6]],hit='again'),
 sh('the',HL,mv([-320,440,1200,0,620,0,1250,-4],[0,440,1000,0,660,0,1250,2],1.4),[AU(0,1.1,arm='takes'),CM([[0,120],['takes+.2',120],['away',-90]],[[0,-402],['takes+.2',-402],['away',-1500]],.46,'q','#F4E8D0',dz=60,r=[[0,0],['takes+.2',0],['away',200]])],[['cc0:whoosh-short','away',.9]],hit='away'),
 sh('a',HL,mv(c(30,930,0,700,12,0),c(0,955,0,400,0,0),1),[P('na',0,'cross',[[0,'smug'],['time','shy']],fx='sweat')],[['cc0:stinger-serious-low','third',.6]],hit='third'),
 sh('swoosh',HL,mv([0,420,1300,0,520,0,1250,-3],[0,420,1080,0,480,0,1250,2],.9),[AU(0,1.1,arm=0,shake=[.1,24,3])]+fly('swoosh',0,-402),[['cc0:whoosh-long-2s',.03,1],['cc0:impact-wood-light','swoosh+.5',1]],hit='swoosh'),
 sh('everything',HL,mv([-360,180,900,0,60,0,1250,-6],[60,220,760,0,50,0,1250,2],1.2),lying(),[['cc0:dry-thud','floor',.8],['cc0:impact-wood-light','everything',.8]],hit='floor'),
 sh('napoleon',HL,mv([300,300,1200,0,660,0,1250,4],[0,300,980,0,680,0,1250,-2],1),[P('na',0,'hold','happy'),AU(-380,.8,dz=-160)]+lying(5,s=.45),[['cc0:pop-1','laughs',.5]],hit='laughs'),
 sh('then',HL,mv([-340,420,1350,20,540,0,1250,-4],[20,420,1050,20,560,0,1250,2],2),[AU(-200,1,arm='loses'),P('na',250,[[0,'think'],['loses','omg']],[[0,'focus'],['loses','scream']],flip=1,dz=40),TX('LOST!','loses',260,'bad')],[['boom','loses',.8]],hit='loses'),
])
S.append([
 sh(None,HL,mv(c(-30,740,0,900,-14,0),c(0,760,0,520,0,0),1.2),[AU(0,1.1),TX('?','think',420,'cap')],[['cc0:question','think',.8]],hit='think'),
 sh('before',HL,mv([360,520,1700,0,440,0,1250,4],[0,520,1350,0,480,0,1250,-2],1.8),[AU(60,1.05,dz=-60),P('g1',-300,[[0,'wave'],['open','point']],'smug',dz=-20),['crowd',{'x':0,'y':-20,'n':7,'dz':330,'pose':'eyes','face':'shock','s':.55}]],[['cc0:switch-1','open',.8]],hit='doors'),
 sh('look',DK,mv(c(0,640,0,1250,-12,0,1450,6),c(0,640,0,900,0,0,1450,-2),1.1),[RAY,['gear',{'x':-190,'y':-760,'size':190,'spin':1.6,'col':'#E8B93A'}],['gear',{'x':130,'y':-620,'size':150,'spin':-2.1,'col':'#C9A06A'}],['gear',{'x':-90,'y':-460,'size':110,'spin':2.8,'col':'#E8B93A'}]],[['cc0:select-1','look',.6],['cc0:select-2','gears',.7]],hit='gears'),
 sh('but',HL,mv(c(0,640,0,1150,0,2),c(0,190,0,520,0,0),1.1),[AU(0,1.15,open=1),['op',{'x':0,'y':-50,'s':.36,'pose':'crouch','face':[[0,'eyes'],['guy','shy']][1:] and [[0,'worry'],['guy','shy']],'dz':8}]],[['boom','guy',.7]],hit='guy'),
 sh('you',HL,mv(c(-20,210,0,760,-8,0),c(10,200,0,600,4,0),2),[AU(0,1.15,open=1),['gear',{'x':[[0,150],['slides',150],['right',-130]],'y':-180,'size':74,'spin':2,'col':'#E8B93A','dz':4}],['op',{'x':[[0,-120],['slides',-120],['right',125]],'y':-50,'s':.34,'pose':'crouch','face':[[0,'shy'],['right','smug']],'dz':8}]],[['cc0:switch-1','open',.8],['cc0:whoosh-short','slides',.8]],hit='slides'),
])
S.append([
 sh(None,DK,mv([-260,420,1000,0,480,0,1250,-4],[0,420,760,0,480,0,1250,1],1.5),[P('op',-110,'crouch',[[0,'focus'],['candle','tired']],s=.95),['candle',{'x':230,'y':0,'s':1.5,'lit':'candle'}]],[['cc0:swell-soft-3s','dark',.5]],hit='candle'),
 sh('the#2',HL,mv(c(0,560,0,900,8,0),c(0,860,0,1250,0,0),1.6),[AU(0,1.1),['smoke',{'x':0,'y':-930,'n':14,'h':560,'col':'#D5DAE4','v':[[0,0],['smoke',1]]}]],[['cc0:disappear','smoke',.6]],hit='smoke'),
 sh('until',HOT,mv([340,420,1450,0,600,0,1250,4],[0,420,1150,0,640,0,1250,-2],1.9),[AU(-90,1.05,open=1),['op',{'x':[[0,-60],['climb',-60],['out',260]],'y':[[0,-60],['climb',-60],['climb+.3',-240],['out',0]],'s':[[0,.4],['climb',.4],['out',.95]],'pose':[[0,'crouch'],['out','omg']],'face':'tired','fx':'sweat','dz':60}]],[['cc0:pop-1','climb',.8],['cc0:pop-2','out',.8]],hit='climb'),
 sh('and',HOT,mv([-420,760,1700,0,720,0,1250,-4],[0,900,1250,0,860,0,1250,2],1.6),[['house',{'x':0,'y':0,'s':1.7,'col':'#C9784E'}],['b1',{'x':-190,'y':-590,'s':.62,'pose':[[0,'eyes'],['see','point']],'face':'shock','dz':30}],['b2',{'x':170,'y':-600,'s':.62,'pose':[[0,'eyes'],['see','omg']],'face':'yell','flip':1,'dz':30}]],[['cc0:bell-ding','see',.8]],hit='see'),
])
S.append([
 sh(None,DK,mv(c(0,640,0,1500,-16,4,1450,-8),c(0,640,0,1030,0,0,1450,2),1.1),[RAY,['paper',{'x':0,'y':-640,'w':780,'h':620,'top':'THE NEWS','head':'MAN IN ROBOT!','px':96,'rows':4}]],[['cc0:paper-handle-1',.05,.9]],hit='newspaper'),
 sh('and',HOT,mv([340,300,1400,0,620,0,1250,4],[0,300,1080,0,660,0,1250,-2],1.4),[P('g1',-240,[[0,'read'],['believes','shrug']],'happy'),P('g2',230,[[0,'eyes'],['believes','cover']],'happy',flip=1),['stamp',{'x':0,'y':-400,'s':'NONSENSE','px':110,'at':'believes','dz':120,'r':-6}]],[['cc0:stamp-thud','believes',.8]],hit='nobody'),
])
S.append([
 sh(None,HL,mv([-380,420,1600,0,560,0,1250,-4],[0,420,1250,0,580,0,1250,2],1.8),[AU(0,1.05),['fire',{'x':-40,'y':0,'w':760,'h':520,'v':[[0,0],['burns',0],['burns+.5',1]],'dz':60}],['fire',{'x':60,'y':0,'w':900,'h':420,'v':[[0,0],['burns',0],['burns+.7',1]],'dz':-80}]],[['cc0:sweep-long','burns',.8]],hit='burns'),
 sh('and',YR,mv(c(-30,930,0,820,-12,0),c(0,955,0,460,0,0),1.4),[P('mi',0,'hold',[[0,'worry'],['swears','shock']])],[['cc0:stinger-serious-low','swears',.7]],hit='swears'),
 sh('he',DK,mv(c(0,700,0,900,10,0),c(0,800,0,520,0,0),2),[['fire',{'x':0,'y':-100,'w':1300,'h':900,'dz':-160}],AU(0,1.1),['fire',{'x':0,'y':-60,'w':1000,'h':420,'dz':90}]],[['cc0:swell-soft-3s',.05,.6]],hit='voice'),
 sh('check',DK,mv(c(0,800,0,620,-8,0),c(0,820,0,470,0,0),.5),[['fire',{'x':0,'y':-100,'w':1300,'h':900,'dz':-160}],AU(0,1.1),TX('CHECK!','check',205,'cap',y=360)],[['boom','check',.7]],hit='check'),
 sh('check#2',DK,mv(c(0,830,0,420,8,0),c(0,840,0,300,0,0),.6),[['fire',{'x':0,'y':-100,'w':1300,'h':900,'dz':-160}],AU(0,1.1),TX('CHECK!','check#2',225,'bad',y=380)],[['boom','check#2',.9]],hit='check#2'),
])
cast=castof('mr-turk-s2')
cast.update({'g1':{**cast['g1'],'hv':3},'op':{**cast['op'],'hv':2},'b1':{'base':'kid','c1':'#3A8FE0','skin':0,'hairc':2,'hv':4},'b2':{'base':'kid','c1':'#D8262E','skin':0,'hairc':3,'hv':1},'mi':{'base':'suit','c1':'#3E5A4A','tie':'#E8B93A','hairc':5,'skin':0,'hv':3,'beard':1}})
done('mr-turk-s2',S,cast,'tension')
