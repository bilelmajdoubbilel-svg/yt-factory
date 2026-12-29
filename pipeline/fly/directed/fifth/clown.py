from common import *
TR={'place':'track','time':'day'}; TN={'place':'track','time':'night'}; TG={'place':'track','time':'morning'}; RB={'place':'room','wall':'#22305E','floor':'#1C2238','window':-390,'time':'night'}; RM={**RB,'time':'morning'}
CAR=lambda x,y=0,s=1,col='#1C2F6B',**k:['racer',{'x':x,'y':y,'s':s,'col':col,**k}]
import re
def pl(at,d):
    m=re.match(r'(.*?)(?:\+([\d.]+))?$',at); return f'{m[1]}+{float(m[2] or 0)+d:.2f}'
PUFF=lambda x,at,y=-60,**k:['smoke',{'x':x,'y':y,'n':10,'h':360,'col':'#E6EEF8','v':[[0,0],[at,0],[pl(at,.1),1],[pl(at,.9),0]],**k}]
GONE=lambda at:[[0,1],[at,1],[pl(at,.12),0]]
RIG=lambda x=200,show='race',**k:[['table',{'x':x,'y':0,'w':440,'h':260}],['monitor',{'x':x,'y':-280,'s':1.05,'show':show,'dz':20,**k}]]
WH=lambda x,y,s=.75,**k:['wheel',{'x':x,'y':y,'s':s,'hub':'#1C2F6B',**k}]
S=[]
S.append([
 sh(None,TR,mv([-480,220,1300,-20,160,0,1250,-6],[120,220,1150,20,160,0,1250,3],1.7),[CAR(0,0,1.15),CAR(-560,0,.8,'#3FA05A',dz=-160),CAR(-760,0,.7,'#E0A92E',dz=-260),TX('1ST','leading',300,'cap')],[['cc0:whoosh-long-2s',.02,1]],hit='leading'),
 sh('and',TR,mv([200,240,1100,0,160,0,1250,4],[0,240,980,0,160,0,1250,-2],1.3),[CAR(0,0,1.15,a=GONE('gone')),PUFF(0,'gone')],[['cc0:disappear','gone',1]],hit='gone'),
 sh('not',TR,mv(c(0,150,0,1150,0,3,1450,6),c(0,150,0,900,0,2,1450,-2),.8),[CAR(0,0,1.1),['smoke',{'x':120,'y':-120,'n':9,'h':420}],['cross',{'x':0,'y':-170,'size':165,'at':'broken','dz':80}]],[['cc0:stamp-thud','broken',.8]],hit='broken'),
 sh('not#2',TR,mv(c(0,150,0,1150,0,3,1450,-6),c(0,150,0,900,0,2,1450,2),.8),[CAR(0,-30,1.1,r=172),['cross',{'x':0,'y':-100,'size':165,'at':'crashed','dz':80}]],[['cc0:stamp-thud','crashed',.8]],hit='crashed'),
 sh('just',TR,mv([0,200,900,0,170,0,1250,-2],[0,220,1200,0,200,0,1250,1],1.2),[['weeds',{'x':0,'y':0,'s':.8}],COB()],[['cc0:clock-tick','just',.8],['cc0:clock-tick','gone#2',.8]],hit='gone#2'),
])
S.append([
 sh(None,TN,mv([-420,420,1600,0,420,0,1250,-4],[0,420,1300,0,440,0,1250,2],1.9),[CAR([[0,-900],['hours',0],['mans',900]],0,.95,dz=40),['clock',{'x':0,'y':-900,'size':230,'hour':[[0,0],['mans',24]]}] if 0 else ['clock',{'x':0,'y':-690,'size':190}],TX('24 HOURS','hours',210,'cap')],[['cc0:clock-tick',.3,.8],['cc0:clock-tick',.6,.8],['cc0:clock-tick',.9,.8]],hit='hours'),
 sh('but',RB,mv(c(200,430,0,420,0,0),c(60,520,0,1200,-6,1),1.2),RIG(200)+[P('mv',-190,'sit','focus',y=-60),['gchair',{'x':-190,'y':0,'s':1,'dz':-40,'col':'#1C2F6B'}],WH(-60,-470,.45,dz=70)],[['cc0:whoosh-short',.05,.8]],hit='computer'),
 sh('max',{'place':'carpet'},mv([340,240,1500,0,620,0,1250,4],[0,240,1050,0,700,0,1250,-2],1.6),[P('mv',0,[[0,'stand'],['champion','arms']],[[0,'smug'],['champion','yell']]),['trophy',{'x':-320,'y':0,'s':1.6}],['trophy',{'x':320,'y':0,'s':1.3}],['confetti',{'at':'champion'}]],[['crowd','champion',.8],['cc0:stinger-fanfare-short','champion',.7]],hit='champion'),
 sh('and',RB,mv([-300,420,1200,20,520,0,1250,-4],[20,420,980,20,540,0,1250,2],1.4),RIG(230)+[P('mv',-160,'sit',[[0,'focus'],['months','tired']],y=-60),['gchair',{'x':-160,'y':0,'s':1,'dz':-40,'col':'#1C2F6B'}],WH(-30,-470,.45,dz=70),COB('months')],[['cc0:clock-tick','training',.7],['cc0:clock-tick','months',.7]],hit='months'),
 sh('for#2',RB,mv(c(20,930,0,700,10,0),c(0,955,0,400,0,0),.9),[P('mv',0,'stand',[[0,'focus'],['game','smug']])],[['cc0:stinger-pizzicato-short','game',.7]],hit='game'),
])
XS=((-250,-460,.72,'#3FA05A'),(260,-400,.72,'#E0A92E'),(-230,-190,.72,'#D8262E'),(270,-130,.72,'#7A4FA0'),(-250,90,.72,'#F4F6FB'),(250,150,.72,'#3A8FE0'),(-20,380,.72,'#F07A24'))
S.append([
 sh(None,DK,mv(c(0,640,0,1400,-12,0,1450,-6),c(0,640,0,960,0,0,1450,2),1.4),[RAY,['clock',{'x':0,'y':-640,'size':330,'hour':5.5,'min':.5}]],[['cc0:clock-tick','half',.8],['cc0:clock-tick','five',.8]],hit='five'),
 sh('suddenly',TG,mv([-240,900,1500,0,160,0,1250,-4],[0,960,1350,0,120,0,1250,2],2.3),[CAR(x,0,s,col,dz=z,a=GONE(f'disappear+{i*.09:.2f}')) for i,(x,z,s,col) in enumerate(XS)]+[PUFF(x,f'disappear+{i*.09:.2f}',-30,dz=z+10) for i,(x,z,s,col) in enumerate(XS)]+[TX('7 CARS','seven',240,'bad')],[['cc0:disappear','disappear',1],['cc0:pop-1','disappear+.2',.8],['cc0:pop-2','disappear+.4',.8]],hit='disappear'),
 sh('but',TG,mv([240,960,1450,0,160,0,1250,4],[0,900,1300,0,120,0,1250,-2],1.4),[CAR(x,0,s,col,dz=z,at=f'get+{i*.09:.2f}',pop=1) for i,(x,z,s,col) in enumerate(XS)]+[TX('LAPS BACK','back',190,'good')],[['cc0:success-1','back',.8]],hit='back'),
 sh('okay',RM,mv(c(-20,930,0,740,-10,0),c(0,955,0,430,0,0),1),[P('tm',0,[[0,'hold'],['lucky','up']],[[0,'worry'],['lucky','happy']],fx='sweat')],[['cc0:bell-ding','lucky',.7]],hit='lucky'),
])
S.append([
 sh(None,RM,mv([320,420,1200,20,520,0,1250,4],[20,420,980,20,540,0,1250,-2],1.4),RIG(230,[[0,'race'],['max','off']])+[P('mv',-160,'sit',[[0,'focus'],['max','shock']],y=-60),['gchair',{'x':-160,'y':0,'s':1,'dz':-40,'col':'#1C2F6B'}],WH(-30,-470,.45,dz=70)],[['cc0:glitch-soft-1','max',.9]],hit='max'),
 sh('in',TG,mv([-320,240,1150,0,160,0,1250,-5],[0,240,960,0,160,0,1250,2],.9),[CAR(0,0,1.15,a=GONE('lead')),PUFF(0,'lead'),TX('1ST',.02,300,'cap')],[['cc0:disappear','lead',1]],hit='lead'),
 sh('and',OFF,mv(c(30,930,0,860,14,0),c(0,955,0,480,0,0),1.2),[P('of',0,[[0,'stand'],['sorry','shrug']],[[0,'flat'],['sorry','smug']])],[['cc0:error-buzz-soft','sorry',.7]],hit='sorry'),
 sh('you',DK,mv(c(0,640,0,1500,-14,4,1450,-6),c(0,640,0,1000,0,0,1450,2),1.8),[RAY,['paper',{'x':0,'y':-640,'w':760,'h':640,'top':'THE RULE','head':'4 CARS|OR MORE','px':130,'rows':1}]],[['cc0:paper-handle-1',.05,.8],['cc0:stamp-thud','four',.8]],hit='four'),
 sh('you#2',TG,mv([260,420,1300,0,170,0,1250,4],[0,420,1050,0,170,0,1250,-2],1),[CAR(-230,0,.62,dz=20),CAR(230,0,.62,'#3FA05A',dz=20),TX('ONLY 2','two',260,'bad')],[['cc0:error-1','two',.8]],hit='two'),
])
S.append([
 sh(None,TG,mv([-420,260,1500,0,200,0,1250,-4],[60,260,1300,0,200,0,1250,2],2.2),[CAR([[0,260],['drops',260],['fourteenth',-520]],0,1,dz=60)]+[CAR([[0,-1200-i*300],['drops',-1200-i*300],['fourteenth',900-i*330]],0,.7,col,dz=-140) for i,col in enumerate(('#3FA05A','#E0A92E','#D8262E','#F4F6FB'))]+[N([[0,1],['drops',1],['fourteenth',14]],'P#',300,'bad')],[['cc0:whoosh-long-2s','drops',1],['cc0:error-1','fourteenth',.8]],hit='fourteenth'),
 sh('they',OFF,mv(c(-30,930,0,820,-12,0),c(0,955,0,440,0,0),1.4),[P('of',0,[[0,'cross'],['bad','shrug']],[[0,'smug'],['bad','happy']])],[['cc0:stinger-pizzicato-short','luck',.7]],hit='bad'),
 sh('and',RM,mv(c(20,930,0,640,8,0),c(0,955,0,360,0,0),1.1),[P('mv',0,[[0,'cross'],['explodes','omg']],[[0,'angry'],['explodes','scream']],fx=[[0,'steam']],shake=['explodes',22,4])],[['boom','explodes',1]],hit='explodes'),
 sh('this',TR,mv([340,360,1600,0,460,0,1250,4],[0,360,1250,0,480,0,1250,-2],1.2),[['tent',{'x':0,'y':0,'s':2.6,'col':'#D8262E','dz':-120}],P('of',0,'arms','happy',dz=60,s=.95),['circ' if 0 else 'patch',{'x':61,'y':-630,'w':30,'h':30,'col':'#E8242E','dz':120}],TX('CLOWN SHOW!','clown',165,'cap'),['confetti',{'at':'clown'}]],[['cc0:stinger-sax-short','clown',.9]],hit='clown'),
 sh('they#2',OFF,mv([-320,420,1250,20,520,0,1250,-4],[20,420,980,20,540,0,1250,2],1.7),RIG(200,[[0,'race'],["can't",'grid']],shake=["can't",16,8])+[P('of',-210,[[0,'eyes'],['control','omg']],[[0,'worry'],['control','scream']])],[['cc0:glitch-soft-1',"can't",.9],['cc0:glitch-soft-2','control',.9]],hit='control'),
])
S.append([
 sh(None,RM,mv(c(-20,930,0,760,-10,0),c(0,955,0,430,0,0),1.3),[P('mv',0,[[0,'cross'],['chance','point']],'angry')],[['cc0:question','chance',.6]],hit='chance'),
 sh('if',{'place':'desert','time':'dusk'},mv([360,300,1500,0,520,0,1250,4],[0,300,1200,0,560,0,1250,-2],1.4),[P('mv',-230,'walk','smug',dz=40),['suitcase',{'x':-20,'y':0,'s':.8,'dz':60}],['sign',{'x':200,'y':-760,'s':'VEGAS','px':120,'post':760,'at':'vegas','pop':1,'dz':-40}]],[['cc0:whoosh-medium-1s','go',.6],['cc0:bell-ding','vegas',.8]],hit='vegas'),
 sh('to#2',DK,mv(c(0,420,0,1300,12,2),c(0,420,0,980,0,0),1),[RAY,['pcards',{'x':-120,'y':-300,'s':'A|K|Q','z':1.35}],['coin',{'x':300,'y':-300,'s':1.2,'a':'$'}]],[['cc0:coins-clink-sequence','casino',.8]],hit='casino'),
])
S.append([
 sh(None,TG,mv([-420,260,1500,0,240,0,1250,-4],[60,260,1250,0,240,0,1250,2],1.4),[CAR([[0,-900],['pits',60]],0,1,dz=60),['stage',{'x':0,'y':0,'w':900,'h':0,'col':'#8E9BB2'}] if 0 else ['store',{'x':60,'y':0,'s':1.2,'label':'PITS','col':'#1C2F6B','dz':-160}]],[['cc0:whoosh-long-2s',.02,.9]],hit='pits'),
 sh("that's",RM,mv([320,420,1250,20,540,0,1250,4],[20,420,1050,20,580,0,1250,-2],1.4),RIG(230,[[0,'race'],['over','lose']])+[['gchair',{'x':-20,'y':0,'s':1,'dz':-60,'col':'#1C2F6B'}],P('mv',-230,[[0,'stand'],['over','wave']],[[0,'flat'],['over','smug']],dz=50),TX('GAME OVER','over',185,'bad')],[['cc0:error-1','over',.9]],hit='over'),
 sh('and',DK,mv(c(0,420,0,1200,-10,2),c(0,420,0,880,0,0),1.2),[RAY,['monitor',{'x':0,'y':-60,'z':1.7,'show':'words','s':'DELETE?','px':84}],['pcmouse',{'x':[[0,330],['uninstalling',120]],'y':[[0,-40],['uninstalling',-190]],'s':1.4,'dz':80}]],[['cc0:click-mouse','uninstalling',1]],hit='uninstalling'),
 sh('at',RM,mv(c(30,930,0,820,12,0),c(0,950,0,470,0,0),2.2),[P('mv',0,[[0,'cross'],['space','shrug']],[[0,'smug'],['space','happy']])],[['cc0:stinger-sax-short','computer',.8]],hit='space'),
])
S.append([
 sh(None,TR,mv([-320,320,1350,0,340,0,1250,-4],[0,320,1080,0,360,0,1250,2],1.2),[['trophy',{'x':0,'y':0,'s':2.2}],TX('?','who',360,'cap',y=300)],[['cc0:question','race',.8]],hit='race'),
 sh('his',{'place':'carpet'},mv([340,260,1500,0,600,0,1250,4],[0,260,1100,0,660,0,1250,-2],1),[P('tm',-190,[[0,'stand'],['team','arms']],[[0,'happy'],['team','yell']]),P('t2',190,[[0,'stand'],['team','cheer']],[[0,'happy'],['team','yell']],dz=30),['confetti',{'at':'team'}]],[['crowd','team',.9]],hit='team'),
 sh('the#2',TR,mv([-420,240,1300,0,180,0,1250,-5],[140,240,1150,20,180,0,1250,3],1.1),[CAR([[0,-700],['car',40]],0,1.1,dz=40),['lineflag',{'x':330,'y':0,'s':1.7,'dz':-60}],TX('NR. 2','car',240,'cap')],[['cc0:whoosh-short',.05,1]],hit='car'),
 sh('they',TR,mv([300,300,1500,0,240,0,1250,4],[0,300,1250,0,240,0,1250,-2],1.6),[CAR([[0,-400],['max',300]],0,.9,dz=-40),CAR([[0,-560],['max',-120]],0,.9,'#26407E',dz=90)],[['cc0:whoosh-medium-1s',.05,.7]],hit='faster'),
 sh('they#2',RM,mv([-300,420,1250,0,480,0,1250,-4],[0,460,760,40,520,0,1250,1],1.8),[['server',{'x':170,'y':0,'s':1.1,'label':'ONLINE'}],P('t2',-200,[[0,'stand'],['online','point']],[[0,'happy'],['online','smug']],dz=30)],[['cc0:beep-short','stay',.7],['cc0:success-bell','online',.8]],hit='online'),
])
cast=castof('bc-clown-s2')
cast.update({'mv':{**cast['mv'],'s':1,'hv':3},'tm':{**cast['tm'],'hv':2,'hat':'headset'},'t2':{'base':'man','c1':'#1C2F6B','leg':'#1C2F6B','skin':1,'hairc':1,'hv':5,'hat':'cap','hatc':'#1C2F6B'},'of':{**cast['of'],'s':1,'hv':4}})
done('bc-clown-s2',S,cast,'drive')
