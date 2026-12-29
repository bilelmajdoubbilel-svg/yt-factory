from common import *
GR={'place':'gridiron','time':'day'}; GN={'place':'gridiron','time':'night'}; RB={'place':'room','wall':'#3A2E5E','floor':'#26203A','window':-390,'time':'night'}; AR={'place':'arena'}
FB=lambda x,y,size=70,**k:['ball',{'x':x,'y':y,'size':size,'kind':'football',**k}]
PC=lambda x,c1,a,b,s=.75,y=-300,**k:['pcard',{'x':x,'y':y,'s':s,'col':c1,'a':a,'b':b,**k}]
S=[]
S.append([
 sh(None,AR,mv([-320,240,1500,0,620,0,1250,-5],[0,260,1100,0,680,0,1250,2],1.5),[P('jo',0,[[0,'stand'],['wins','arms']],[[0,'smug'],['wins','yell']]),['trophy',{'x':-320,'y':0,'s':1.6}],['trophy',{'x':320,'y':0,'s':1.3}],['confetti',{'at':'wins'}]],[['crowd','wins',.8],['cc0:stinger-win-brass',.05,.6]],hit='wins'),
 sh('on',DK,mv(c(0,330,0,1300,-14,4),c(0,330,0,900,0,0),.9),[RAY,['gamepad',{'x':0,'y':-330,'s':2}]],[['cc0:click-sharp','console',.8]],hit='console'),
 sh('and',GR,mv([-340,420,1450,20,560,0,1250,-4],[20,420,1080,0,580,0,1250,2],2.2),[P('pu',-40,[[0,'think'],["doesn't",'shrug']],[[0,'worry'],["doesn't",'shy']]),FB([[0,60],["doesn't",60],["doesn't+.4",120]],[[0,-640],["doesn't",-640],["doesn't+.4",-40]],62,dz=60),P('r1',330,'yell','yell',flip=1,dz=-200)],[['cc0:question',"doesn't",.7]],hit='throw'),
 sh('not',GR,mv(c(-20,930,0,760,-12,0),c(0,955,0,420,0,0),1),[P('pu',0,'cross','flat'),TX('0 PASSES','once',230,'bad')],[['boom','once',.7]],hit='once'),
])
S.append([
 sh(None,RB,mv([360,420,1400,0,520,0,1250,4],[40,420,1080,0,540,0,1250,-2],1.4),[P('jo',-200,'sit','focus',y=-60,hold=None),['gchair',{'x':-200,'y':0,'s':1,'dz':-40,'col':'#7A3FD0'}],['table',{'x':210,'y':0,'w':420,'h':260}],['monitor',{'x':210,'y':-280,'s':1,'show':'off','dz':20}],TX('2020','2020',260,'cap')],[['cc0:page-turn','2020',.7]],hit='2020'),
 sh('you',DK,mv(c(0,480,0,1500,-14,2),c(0,480,0,1150,0,0),1.8),[RAY]+[PC(x,col,a,b,.72,y,at=at,pop=1,dz=z) for x,y,col,a,b,at,z in ((-300,-420,'#F2C23A','99','QB','build',0),(0,-420,'#C9D2DE','95','RB','team',30),(300,-420,'#F2C23A','97','DE','real',0),(-150,-60,'#C98A4A','92','WR','nfl',60),(150,-60,'#C9D2DE','94','LB','stars',60))],[['cc0:pop-1','build',.7],['cc0:pop-2','team',.7],['cc0:pop-1','real',.7],['cc0:pop-2','nfl',.7],['cc0:pop-1','stars',.7]],hit='stars'),
 sh('but',DK,mv(c(0,330,0,1250,14,3),c(0,330,0,950,0,0),1.4),[RAY,['moneybag',{'x':0,'y':0,'s':1.7}],['stamp',{'x':0,'y':-200,'s':'BUDGET','px':150,'at':'budget','dz':90,'r':-6}]],[['cc0:stamp-thud','budget',.9]],hit='budget'),
 sh('and#2' if 0 else 'and',AR,mv([-340,260,1450,0,600,0,1250,-4],[0,260,1080,0,660,0,1250,2],2),[P('qs',-120,'arms','smug'),FB(150,-560,66,dz=60),['moneybag',{'x':280,'y':0,'s':.9,'at':'costs','drop':1}],['moneybag',{'x':400,'y':0,'s':.9,'at':'fortune','drop':1,'dz':60}],['moneybag',{'x':-400,'y':0,'s':1,'at':'a#3' if 0 else 'fortune+.15','drop':1,'dz':40}],N([[0,0],['costs',0],['fortune',999999]],'$#',200,'bad')],[['cc0:cash-register-cha-ching','fortune',.8]],hit='fortune'),
])
S.append([
 sh(None,RB,mv(c(-30,920,0,800,-14,0),c(0,955,0,420,0,0),1.2),[P('jo',0,[[0,'think'],['joke','hips']],[[0,'focus'],['joke','smug']])],[['cc0:bell-ding','joke',.7]],hit='joke'),
 sh('looks',DK,mv(c(-300,420,0,900,-6,0,1450,-2),c(300,420,0,900,6,0,1450,2),1.4),[RAY]+[PC(x,col,a,'QB',.8,-330) for x,col,a in ((-450,'#F2C23A','99'),(-150,'#F2C23A','96'),(150,'#C9D2DE','90'),(450,'#8A6B4A','19'))]+[TX('CHEAPEST','cheapest',170,'good')],[['cc0:sweep-long','looks',.6],['cc0:coin-clink','cheapest',.8]],hit='cheapest'),
 sh('and',GN,mv([0,220,1700,0,560,0,1250,4],[0,240,980,0,680,0,1250,-1],1.3),[P('pu',0,[[0,'stand'],['punter','wave']],[[0,'worry'],['punter','happy']]),['glow',{'x':0,'y':-500,'s':1.6,'dz':-120}]],[['cc0:stinger-sax-short','punter',.8]],hit='punter'),
 sh("that's",GR,mv([340,420,1500,0,540,0,1250,4],[0,420,1200,0,560,0,1250,-2],1.8),[P('r2',-300,'hips','tired'),P('r1',-20,'crouch','sad',dz=40),P('pu',330,[[0,'walk'],['nothing','stand']],'shy',flip=1),COB('nothing')],[['cc0:clock-tick','nothing',.8]],hit='nothing'),
 sh('and#2',GR,mv([-420,300,1500,0,540,0,1250,-4],[60,300,1250,0,720,0,1250,2],1.5),[P('pu',-120,[[0,'windup'],['kicks','kick']],[[0,'focus'],['kicks','yell']]),FB([[0,60],['kicks',60],['away',620]],[[0,-120],['kicks',-120],['away',-1500]],64,dz=40)],[['kick','kicks',1],['cc0:whoosh-long-2s','ball',.7]],hit='kicks'),
])
S.append([
 sh(None,RB,mv([320,420,1300,0,560,0,1250,4],[0,420,1000,0,600,0,1250,-2],1.7),[P('jo',0,[[0,'hold'],['monsters','cheer']],[[0,'smug'],['monsters','yell']]),['moneybag',{'x':-300,'y':0,'s':1.1}],['moneybag',{'x':310,'y':0,'s':1.2,'dz':40}]],[['cc0:coins-handful-1','saves',.6],['boom','monsters',.6]],hit='monsters'),
 sh('the#2',GN,mv([-300,300,1500,0,640,0,1250,-5],[0,300,1250,0,680,0,1250,2],.7),[P('r2',0,'lift','angry'),['rock',{'x':0,'y':-960,'s':1.0,'dz':-10}]],[['cc0:dry-thud','strongest',.9]],hit='strongest'),
 sh('the#3',GN,mv([-420,300,1300,60,520,0,1250,-6],[240,300,1250,60,520,0,1250,3],.8),[P('r1',[[0,-420],['fastest',160]],'run','yell'),['smoke',{'x':[[0,-560],['fastest',-60]],'y':-20,'n':8,'h':200,'col':'#C9BFA8'}]],[['cc0:whoosh-short',.05,1]],hit='fastest'),
 sh('the#4',GN,mv(c(30,930,0,640,10,0),c(0,955,0,360,0,0),.7),[P('r3',0,'cross','angry',fx='steam')],[['boom','meanest',.8]],hit='meanest'),
 sh('and',RB,mv([-300,500,1300,0,560,0,1250,-4],[0,560,820,0,640,0,1250,1],1.5),[['paper',{'x':60,'y':-640,'w':700,'h':520,'head':'THE PLAN','px':90,'rows':0}],['text',{'s':'RUN','x':90,'y':-540,'px':270,'col':'bad','at':'one','pop':1,'dz':30}],P('jo',-330,'point','smug',dz=60,s=.9)],[['cc0:paper-handle-1','plan',.8]],hit='word'),
 sh('run',GN,mv([0,300,1500,0,560,0,1250,-3],[0,300,700,0,760,0,1250,2],.7),[P('r1',0,'run','yell',z=[[0,-500],['run+.4',100]] if 0 else None),TX('RUN!','run',420,'cap',y=380)],[['boom','run',1],['crowd','run',.7]],hit='run'),
])
def runshot(at,cue,x0,x1,down,yaw,dl):
    return sh(at,GR,mv([-yaw*60,420,1600,0,480,0,1250,-yaw],[yaw*30,420,1350,0,500,0,1250,yaw*.5],1.2),[['r1',{'x':[[0,x0],[cue,x0*.4],[f'{cue}+.45',x1]],'s':1,'pose':'run','face':'yell','flip':int(x1<x0),'dz':40}],['d1',{'x':dl,'s':1,'pose':[[0,'crouch'],[f'{cue}+.2','lie']],'face':[[0,'angry'],[f'{cue}+.2','hurt']],'dz':-40}],FB(0,-3000,10),TX(down,.02,230,'cap'),TX('RUN!',cue,200,'good',y=560)],[['whistle',.02,.4],['cc0:whoosh-short',cue,.9]],hit=cue)
S.append([
 runshot(None,'run',-600,560,'1ST DOWN',4,120),
 runshot('second','run#2',600,-560,'2ND DOWN',-4,-120),
 sh('third',GR,mv(c(0,900,0,900,-14,0),c(0,955,0,400,0,0),1.5),[P('pu',0,[[0,'stand'],['think','shrug']],[[0,'flat'],['think','smug']]),TX('3RD DOWN',.02,230,'cap')],[['whistle',.02,.4],['cc0:question','think',.8]],hit='think'),
 sh('everybody',GN,mv([320,360,1450,0,540,0,1250,4],[0,360,1100,0,560,0,1250,-2],1.4),[P('d1',-290,'crouch','worry',fx='sweat'),P('d2',0,'crouch','shock',dz=40),P('d3',290,'crouch','worry',fx='sweat')],[['cc0:stinger-serious-low','knows',.7]],hit='knows'),
 sh('and',GN,mv([0,360,1700,0,520,0,1250,-4],[0,360,1050,0,600,0,1250,2],1.5),[P('r2',0,'run','angry',dz=90),['d1',{'x':[[0,-200],['stop',-430]],'y':[[0,0],['nobody',0],['stop',-620]],'r':[[0,0],['nobody',0],['stop',-140]],'s':.9,'pose':'yell','face':'scream'}],['d2',{'x':[[0,200],['stop',430]],'y':[[0,0],['nobody',0],['stop',-700]],'r':[[0,0],['nobody',0],['stop',150]],'s':.9,'pose':'yell','face':'scream'}]],[['boom','nobody',.9],['cc0:whoosh-medium-1s','can',.8]],hit='stop'),
])
S.append([
 sh(None,CA,mv([0,260,1700,0,520,0,1250,-4],[0,260,1000,0,680,0,1250,1],1.6),[P('jo',0,[[0,'walk'],['final','arms']],'smug'),TX('THE FINAL','final',190,'cap')],[['crowd','final',.7],['cc0:stinger-intro-bells','final',.4]],hit='final'),
 sh('without',GR,mv(c(0,120,0,1000,-10,6),c(0,110,0,520,0,3),1.4),[FB(0,-70,90),['bug',{'x':[[0,-300],[.8,60],[1.6,20]],'y':[[0,-420],[.8,-240],[1.6,-230]],'s':.5,'dead':0,'dz':40}],COB()],[['cc0:clock-tick','single',.8],['cc0:clock-tick','pass',.8]],hit='pass'),
 sh('and',AR,mv(c(30,930,0,800,14,0),c(0,955,0,430,0,0),1.4),[P('op',0,[[0,'think'],['zero','omg']],[[0,'worry'],['zero','scream']]),TX('0','zero',420,'bad',y=380)],[['cc0:error-buzz-soft','zero',.8]],hit='zero'),
 sh('seventeen',AR,mv([-300,300,1350,0,620,0,1250,-4],[0,300,1080,0,680,0,1250,2],1.2),[P('jo',-150,'arms','yell'),P('op',270,'cover','sad',flip=1,dz=-60),TX('17 : 0','seventeen',300,'good'),['confetti',{}]],[['cc0:success-1','seventeen',.7],['crowd','nothing',.8]],hit='nothing'),
])
S.append([
 sh(None,DK,mv(c(0,400,0,1500,-14,6),c(0,400,0,1080,0,0),1.4),[RAY]+[['moneybag',{'x':x,'y':0,'s':1.05,'at':at,'drop':1,'dz':z}] for x,at,z in ((-300,.05,0),(300,.2,0),(0,.35,70))]+[N([[0,0],['dollars',65000]],'$#',240,'good')],[['cc0:coins-handful-1',.1,.7],['cc0:cash-register-cha-ching','dollars',.7]],hit='dollars'),
 sh('and',DK,mv(c(-60,560,0,1300,-16,3,1450,-6),c(0,560,0,950,0,0,1450,2),2.2),[RAY,['belt',{'x':0,'y':-560,'s':1.05,'a':'RUN','px':96}],N([[0,0],['more',0],['crystals',700]],'#+',180,'cap')],[['cc0:swell-soft-3s','golden',.6],['cc0:success-bell','crystals',.8]],hit='belt'),
 sh('for',GR,mv([0,360,1500,0,560,0,1250,-3],[0,360,950,0,600,0,1250,2],1.4),[P('jo',0,'run','yell'),['belt',{'x':0,'y':-330,'s':.36,'dz':60,'bob':1}]],[['cc0:whoosh-short',.05,.8],['cc0:stinger-win-brass','ahead',.6]],hit='straight'),
])
S.append([
 sh(None,GR,mv([360,300,1500,0,560,0,1250,4],[0,300,1080,0,640,0,1250,-2],1.1),[P('pu',0,[[0,'stand'],['punter','wave']],'happy'),FB(-280,-70,70)],[['cc0:pop-1','punter',.8]],hit='punter'),
 sh('tress',DK,mv(c(0,480,0,1250,-12,2),c(0,480,0,960,0,0),1.7),[RAY,FB(-210,-440,115,at=.05,pop=1),FB(210,-440,115,at='two',pop=1),TX('2','two',360,'cap')],[['cc0:pop-1','two',.8],['cc0:pop-2','passes',.8]],hit='two'),
 sh('and#2',AR,mv([-340,240,1500,0,600,0,1250,-5],[0,240,1050,0,700,0,1250,2],1.6),[P('pu',0,[[0,'stand'],['champion','arms']],[[0,'shy'],['champion','yell']]),['trophy',{'x':-320,'y':0,'s':1.6}],['belt',{'x':0,'y':-330,'s':.36,'dz':60}],['confetti',{'at':'champion'}]],[['crowd','champion',.8]],hit='champion'),
 sh('he',GR,mv(c(30,930,0,820,12,0),c(0,955,0,420,0,0),2.2),[P('pu',0,[[0,'cross'],['better','hips']],[[0,'smug'],['better','happy']])],[['cc0:stinger-sax-short',"brady's",.8]],hit='better'),
])
cast=castof('bc-nopass-s2')
cast.update({'jo':{**cast['jo'],'s':1},'pu':{'base':'man','c1':'#8A1C2C','leg':'#26232F','num':'8','skin':0,'hairc':3,'hv':3,'beard':1},'qs':{'base':'man','c1':'#3FA05A','leg':'#26232F','num':'0','skin':2,'hairc':0,'hat':'crown'},'r1':{**cast['r1'],'num':'8','hat':'helmet'},'r2':{**cast['r2'],'num':'0'},'r3':{**cast['r2'],'num':'8','w':1.35},'d1':{**cast['d1'],'num':'0'},'d2':{**cast['d2'],'num':'8'},'d3':{**cast['d2'],'num':'0','skin':1}})
done('bc-nopass-s2',S,cast,'drive')
