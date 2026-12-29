from common import *
LAB={'place':'room','wall':'#3E5A6E','floor':'#26323E'}; RM={'place':'room','wall':'#6B3A3A','floor':'#3A2420','window':-380,'time':'night'}; SNO={'place':'street','time':'dusk'}
TB=lambda w=520,**k:['table',{'x':0,'y':0,'w':w,'h':270,'dz':40,**k}]
PCS=[['chessman',{'x':x,'y':-270,'s':.42,'kind':kd,'col':cl,'dz':60}] for x,kd,cl in ((-170,'k','#F4E8D0'),(-70,'p','#F4E8D0'),(60,'p','#3A3E4E'),(170,'q','#3A3E4E'))]
GC=lambda x=0,s=1.1,**k:['gchair',{'x':x,'y':0,'s':s,'col':'#26232F',**k}]
JU=lambda x,y,s=1,**k:['juicepack',{'x':x,'y':y,'s':s,'col':'#FF9A2E',**k}]
XR=lambda x=0,y=-640,s=1,**k:['xray',{'x':x,'y':y,'s':s,**k}]
S=[]
S.append([
 sh(None,LAB,mv([-320,640,1500,0,640,0,1250,-6],[30,660,1150,0,640,0,1250,2],1.4),[XR(0,-680,1.12,dz=-120),P('ch',-350,'eyes','focus',dz=60),P('po',350,'think','worry',flip=1,dz=60)],[['cc0:sweep-long',.03,.7]],hit='chair'),
 sh('because',HA,mv([340,360,1300,0,580,0,1250,4],[40,360,1050,0,600,0,1250,-2],1.8),[P('sp',0,[[0,'think'],['losing','cover']],[[0,'worry'],['losing','scream']],dz=-90,fx=[[0,None],['losing','sweat']]),TB(700)]+PCS,[['cc0:stinger-serious-low','losing',.6]],hit='losing'),
 sh('and',HA,mv([-420,420,1300,60,480,0,1250,-4],[60,440,1050,60,480,0,1250,2],2.2),[P('he',-230,[[0,'think'],['something','point']],[[0,'focus'],['something','shock']]),GC(200,1.15),['arrow',{'a':[430,-1050],'b':[240,-700],'at':'something','dz':50}]],[['cc0:question','something',.8]],hit='something'),
])
S.append([
 sh(None,{'place':'plain','cols':['#7A1F1F','#D8553A']},mv([-300,300,1350,0,640,0,1250,-4],[-20,300,1050,0,680,0,1250,2],2),[['flag',{'x':-300,'y':0,'s':.95,'kind':'su','dz':-120}],P('sp',60,[[0,'stand'],['spassky','cross']],'smug'),TX('1972','1972',240,'cap',to='boris')],[['cc0:page-turn',.05,.6],['cc0:bell-ding','spassky',.6]],hit='spassky'),
 sh('against',{'place':'plain','cols':['#22407A','#6FA3E0']},mv([300,300,1350,0,640,0,1250,4],[20,300,1050,0,680,0,1250,-2],1.6),[['flag',{'x':-300,'y':0,'s':.95,'kind':'us','dz':-120}],P('bf',60,[[0,'stand'],['fischer','hips']],[[0,'flat'],['fischer','angry']])],[['cc0:bell-ding','fischer',.6]],hit='fischer'),
 sh('the#2',HA,mv([0,980,1700,0,480,0,1250,5],[0,560,1350,0,540,0,1250,-1],2),[['snow',{}],P('sp',-300,'cross','angry'),P('bf',300,'cross','angry',flip=1),TB(560)]+PCS,[['cc0:swell-soft-3s','cold',.6],['boom','chessboard',.4]],hit='chessboard'),
])
S.append([
 sh(None,HA,mv(c(-40,930,0,840,-14,0),c(0,960,0,460,0,0),1),[P('bf',0,[[0,'cross'],['everything','yell']],'angry',fx=[[0,None],['hates','steam']])],[['boom','hates',.6]],hit='everything'),
 sh('the',DK,mv(c(0,360,0,1200,0,2,1450,6),c(0,360,0,950,0,0,1450,-2),.7),[RAY,['moneybag',{'x':0,'y':0,'s':1.7}],['cross',{'x':0,'y':-330,'size':230,'at':'money','dz':80}]],[['cc0:stamp-thud','money',.8]],hit='money'),
 sh('the#2',HA,mv([-200,560,1100,0,540,0,1250,-6],[0,560,820,0,540,0,1250,2],.7),[['camera',{'x':0,'y':-420,'s':1.7}],['cross',{'x':0,'y':-580,'size':210,'at':'cameras','dz':80}]],[['cc0:stamp-thud','cameras',.8]],hit='cameras'),
 sh('the#3',HA,mv([200,560,1500,0,900,0,1250,5],[0,560,1300,0,900,0,1250,-2],.7),[['hlamp',{'x':0,'y':-900,'s':.95}],['cross',{'x':0,'y':-900,'size':210,'at':'lights','dz':80}]],[['cc0:stamp-thud','lights',.8]],hit='lights'),
 sh('even',HA,mv([360,420,1400,0,440,0,1250,4],[0,420,1150,0,440,0,1250,-2],.9),[GC(-170,1.05),GC(190,1.05),['cross',{'x':10,'y':-420,'size':250,'at':'chairs','dz':80}]],[['cc0:stamp-thud','chairs',.9]],hit='chairs'),
 sh('he',HA,mv(c(40,920,0,840,14,2),c(0,960,0,520,2,0),1.1),[P('bf',0,[[0,'think'],['one','cover']],[[0,'focus'],['one','scream']]),TX('1 : 0','one',240,'bad')],[['cc0:error-buzz-soft','one',.7]],hit='one'),
 sh('and',HA,mv([-420,420,1500,0,520,0,1250,-4],[60,420,1250,0,540,0,1250,2],2.2),[P('sp',-280,[[0,'cross'],['up','shrug']],'flat'),TB(420),GC(290,1.0,dz=-30),COB('show')]+PCS[1:3],[['cc0:clock-tick','two',.8],['cc0:clock-tick',"doesn't",.8]],hit='up'),
])
S.append([
 sh(None,HA,mv(c(-40,920,0,900,-16,2),c(0,950,0,560,-2,0),1.6),[P('sp',0,[[0,'stand'],['champion','arms']],[[0,'smug'],['champion','yell']]),TX('2 : 0','two',300,'good')],[['cc0:success-1','two',.6],['crowd','champion',.5]],hit='champion'),
 sh('and',HA,mv([300,420,1300,0,600,0,1250,4],[0,420,1050,0,640,0,1250,-2],1.1),[P('bf',0,[[0,'think'],['wins','up']],[[0,'focus'],['wins','yell']]),TX('WIN!','wins',260,'cap')],[['cc0:impact-wood-light','wins',1]],hit='wins'),
 sh('and#2',HA,mv(c(-30,930,0,820,-14,0),c(0,950,0,560,0,0),.7),[P('bf',0,'arms','yell'),TX('WIN!',.02,340,'cap'),['confetti',{}]],[['cc0:impact-wood-light','wins#2',1]],hit='wins#2'),
 sh('and#3',HA,mv(c(30,950,0,620,12,0),c(0,960,0,350,0,0),.9),[P('bf',0,'yell','scream'),TX('WIN!',.02,430,'cap',y=380),['confetti',{}]],[['boom','wins#3',.8],['crowd','wins#3',.7]],hit='wins#3'),
])
S.append([
 sh(None,RM,mv([-360,300,1250,0,640,0,1250,-4],[0,300,1020,0,660,0,1250,2],1.6),[P('he',-190,[[0,'cross'],['normal','shrug']],'angry'),P('ag',210,'think','focus',flip=1)],[['cc0:stinger-serious-low',.1,.6]],hit='normal'),
 sh('is',DK,mv(c(0,330,0,1300,-16,6),c(0,330,0,820,2,0),1.2),[RAY,JU(0,0,1.9),TX('?','juice',330,'cap')],[['cc0:question','juice',.8]],hit='juice'),
 sh('they',{'place':'plain','cols':['#3FA0E8','#CDEBFA']},mv([-300,640,1500,0,620,0,1250,-5],[120,640,1300,0,620,0,1250,3],1.6),[['plane',{'x':[[0,-700],['way',0],['moscow',520]],'y':[[0,-520],['moscow',-820]],'s':1.15,'col':'#D8262E'}],JU([[0,-660],['way',40],['moscow',560]],[[0,-590],['moscow',-890]],.5,dz=20),['sign',{'x':300,'y':0,'s':'MOSCOW','px':110,'at':'moscow','pop':1,'dz':60}]],[['cc0:whoosh-long-2s',.05,.9]],hit='moscow'),
 sh('the#3',LAB,mv([360,420,1200,0,560,0,1250,4],[40,440,950,0,580,0,1250,-2],1.3),[P('ag',-230,'eyes','focus'),P('ch',230,'read','focus',flip=1),['table',{'x':0,'y':0,'w':420,'h':330,'dz':50}],JU(0,-330,.75,dz=60)],[['cc0:beep-short','tests',.8],['cc0:beep-short','tests+.25',.8]],hit='tests'),
 sh('nothing',LAB,mv(c(0,930,0,640,8,0),c(0,955,0,420,0,0),.8),[P('ag',0,[[0,'shrug']],'flat'),COB()],[['cc0:error-1','nothing',.6]],hit='nothing'),
])
S.append([
 sh(None,HA,mv([0,300,1700,0,420,0,1250,-5],[0,360,1050,0,430,0,1250,1],1.1),[GC(0,1.25),['glow',{'x':0,'y':-420,'s':1.2,'dz':-60}]],[['cc0:stinger-serious-low','chair',.8]],hit='chair'),
 sh('it',LAB,mv([-200,680,1400,0,680,0,1250,-4],[0,700,1000,0,690,0,1250,1],3.2),[XR(0,-700,1.15,loop='something')],[['cc0:beep-short',"x-ray" if 0 else 'under',.7],['cc0:alert-soft','something',.8]],hit='something'),
 sh('a',LAB,mv(c(20,820,0,560,0,0),c(36,820,0,330,0,0),1),[XR(0,-700,1.15,loop=0)],[['cc0:alert-soft',.05,.8]],hit='loop'),
 sh('they',LAB,mv([320,420,1250,0,640,0,1250,4],[40,420,1000,0,660,0,1250,-2],1),[P('ch',-190,'push','focus'),P('ag',200,[[0,'eyes']],'shock',flip=1)],[['cc0:switch-1','again',.9]],hit='again'),
 sh('and#2',LAB,mv(c(20,760,0,900,0,0),c(36,800,0,480,0,0),1.4),[XR(0,-700,1.15,loop=0,gone='gone')],[['cc0:disappear','gone',.9],['boom','gone+.1',.6]],hit='gone'),
])
S.append([
 sh(None,HA,mv([-420,300,1700,0,640,0,1250,-5],[0,500,1450,0,860,0,1250,2],2.4),[['stage',{'x':-80,'y':[[0,-10],['climbs',-10],['lamps',-10]],'w':420,'h':[[0,120]] and 420,'col':'#8A6B4A','dz':-20}],['en',{'x':-110,'y':[[0,0],['engineer',0],['climbs+.5',-430]],'s':.8,'pose':[[0,'walk'],['climbs','up'],['lamps','point']],'face':'focus'}],['hlamp',{'x':190,'y':-1180,'s':.72}]],[['cc0:select-1','climbs',.7],['cc0:select-2','climbs+.25',.7]],hit='lamps'),
 sh('he',HA,mv([-160,900,1100,60,900,0,1250,-3],[0,920,900,40,900,0,1250,1],1),[['hlamp',{'x':90,'y':-920,'s':.95}],P('en',-250,'eyes',[[0,'focus'],['opens','worry']],y=-250,s=.9,dz=70)],[['cc0:switch-1','opens',.9]],hit='opens'),
 sh('and',HA,mv(c(0,860,0,950,0,-6),c(0,800,0,520,0,-4),2),[['hlamp',{'x':0,'y':-920,'s':1.15,'flies':'two'}]],[['cc0:swell-soft-3s',.05,.5],['cc0:pop-1','two',.8],['cc0:pop-2','flies',.8]],hit='flies'),
 sh('both',HA,mv(c(0,780,0,420,0,-3),c(0,770,0,300,0,-2),1),[['hlamp',{'x':0,'y':-920,'s':1.15,'flies':0}]],[['cc0:stinger-sax-short','dead',.8]],hit='dead'),
])
S.append([
 sh(None,CA,mv([-360,300,1500,0,660,0,1250,-4],[0,300,1080,0,700,0,1250,2],1.7),[P('bf',0,[[0,'stand'],['champion','arms']],[[0,'happy'],['champion','yell']]),['trophy',{'x':-330,'y':0,'s':1.5}],['flag',{'x':300,'y':0,'s':.8,'kind':'us','dz':-120}],['confetti',{'at':'champion'}]],[['crowd','champion',.8],['cc0:stinger-fanfare-short','champion',.7]],hit='champion'),
 sh('it',DK,mv(c(0,330,0,1200,0,2,1450,6),c(0,330,0,900,0,0,1450,-2),.9),[RAY,JU(0,0,1.8),['cross',{'x':0,'y':-300,'size':230,'at':'juice','dz':80}]],[['cc0:stamp-thud','juice',.9]],hit='juice'),
 sh('it#2',DK,mv(c(0,820,0,1300,0,-2,1450,-6),c(0,820,0,1050,0,-2,1450,2),.9),[['hlamp',{'x':0,'y':-820,'s':.95,'flies':0}],['cross',{'x':0,'y':-820,'size':230,'at':'lamp','dz':80}]],[['cc0:stamp-thud','lamp',.9]],hit='lamp'),
 sh('and',DK,mv(c(0,430,0,1400,0,2,1450,6),c(0,430,0,1100,0,0,1450,-2),1),[RAY,GC(0,1.3),['cross',{'x':0,'y':-470,'size':250,'at':'chair','dz':80}]],[['cc0:stamp-thud','chair',.9]],hit='chair'),
 sh('it#4',HA,mv([0,520,1500,0,480,0,1250,-3],[0,700,800,0,640,0,1250,1],1.8),[GC(0,1.2,dz=-50),P('bf',0,'sit',[[0,'flat'],['sitting','smug']],y=-75)],[['cc0:stinger-win-brass','sitting',.7]],hit='sitting'),
])
cast=castof('mr-chair-s2')
cast.update({'bf':{**cast['bf'],'s':1,'hv':4},'sp':{**cast['sp'],'s':1,'hv':5},'he':{**cast['he'],'s':1,'hv':3},'ch':{**cast['ch'],'hv':1,'c1':'#E8EEF7'},'ag':{'base':'suit','c1':'#4A4E5A','tie':'#26232F','hairc':0,'skin':0,'hat':'fedora','hatc':'#3A3E4E'},'en':{'base':'man','c1':'#E0A92E','leg':'#3A5FA8','skin':0,'hairc':6,'hv':2}})
done('mr-chair-s2',S,cast,'tension')
