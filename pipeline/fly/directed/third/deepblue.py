from lib import *
HA={'place':'chesshall'}; DK={'place':'dark'}; OF={'place':'office'}; OFN={'place':'office','time':'night'}; RM={'place':'room','wall':'#26305E','floor':'#141A38','window':-300,'time':'night'}; SN={'place':'street','time':'night'}
P=lambda n,x,pose,face,**k:[n,{'x':x,'s':1,'pose':pose,'face':face,**k}]
B=lambda s,x,y,**k:['bubble',{'s':s,'x':x,'y':y,'px':92,**k}]
SV=lambda x,s=1.1,**k:['server',{'x':x,'y':0,'s':s,'label':'',**k}]
EYE=lambda x,y,col='#7CFF9A',**k:['patch',{'x':x,'y':y,'w':34,'h':34,'col':col,**k}]
ROOK=lambda x,s=1.5,**k:['chessman',{'x':x,'y':0,'s':s,'kind':'r','col':'#3A3E4E',**k}]
POS={'g1':'K','f2':'P','g2':'P','h2':'P','a7':'R','g8':'k','f7':'p','g7':'p','h7':'p','d5':'r','b4':'q'}
BD=lambda mv_=True,**k:['chessboard',{'x':0,'y':-820,'w':840,'pos':POS,**({'move':[['moves','d5','d1']],'hl':[['moves',['d5','d1']]]} if mv_ else {}),**k}]
Q=lambda at='what':[['text',{'s':'?','x':x,'y':y,'px':px,'col':'#6CC4FF','sw':0,'pop':1,'at':f'{at}+{d}' if d else at,'dz':dz}] for x,y,px,d,dz in ((-360,-820,260,0,-40),(360,-900,320,.2,-60),(-330,-380,190,.4,60),(380,-420,210,.6,60))]
S=[]
S.append([
 sh(None,HA,mv([360,620,1600,120,420,0,1250,7],[-60,520,1150,30,520,0,1250,-2],1.8),[ROOK(230,2.3,dz=20),P('ka',-200,[[0,'think'],['drives','omg'],['crazy','cover']],[[0,'focus'],['drives','worry'],['crazy','scream']],fx=[[0,None],['crazy','steam']])],[['cc0:stinger-serious-low',.03,.7],['cc0:stinger-hit-short','crazy',.6]],hit='crazy'),
 sh('and',DK,mv(c(0,640,0,1350,0,0,1450,-10),c(0,640,0,880,0,0,1450,3),1),[['rays',{}],['calendar',{'x':0,'y':-640,'s':1.55,'big':15,'top':'YEARS'}]],[['cc0:page-turn',.05,.7],['cc0:page-turn','fifteen',.8]],hit='years'),
 sh('why',HA,mv(c(240,430,0,1200,-20,4),c(240,470,0,760,-4,0),1.2),[ROOK(240,2.3)],[['cc0:question','why',.6]],hit='played'),
])
S.append([
 sh(None,HA,mv([-420,340,1400,-60,620,0,1250,-4],[-120,340,1150,0,640,0,1250,2],1.9),[P('ka',0,[[0,'hips'],['kasparov','cross']],'smug'),['award',{'x':-330,'y':0,'s':1.3}],['award',{'x':330,'y':0,'s':1.3}]],[['cc0:clock-tick',.1,.6],['cc0:stinger-win-brass','kasparov',.5]],hit='kasparov'),
 sh('against',DK,mv([0,60,1500,0,700,0,1250,4],[0,60,1150,0,860,0,1250,-2],1.6),[['rays',{}],SV(-300,1.35,dz=-40),SV(300,1.35,dz=-40),SV(0,1.7,label='DEEP BLUE'),EYE(-90,-960,at='giant',pop=1,dz=40),EYE(90,-960,at='giant',pop=1,dz=40)],[['cc0:stinger-serious-low',.05,.8],['cc0:switch-1','giant',.6]],hit='giant'),
 sh('he',HA,mv(c(40,930,0,900,16,0),c(0,960,0,430,2,0),2),[P('ka',0,[[0,'up'],['easy','cross'],['right','stand']],[[0,'happy'],['easy','smug'],['right','worry']],fx=[[0,None],['right','sweat']])],[['cc0:success-1','last',.5],['cc0:question','right',.6]],hit='right'),
])
S.append([
 sh(None,HA,mv([420,420,1400,40,560,0,1250,4],[120,420,1200,0,580,0,1250,-2],1.9),[P('ka',-260,[[0,'think'],['winning','cross']],[[0,'focus'],['winning','smug']]),SV(280,1),EYE(230,-560,dz=30),EYE(330,-560,dz=30),['table',{'x':0,'y':0,'w':360,'h':250,'dz':40}],['chessman',{'x':-90,'y':-250,'s':.55,'kind':'k','dz':50}],['chessman',{'x':90,'y':-250,'s':.45,'kind':'r','col':'#3A3E4E','dz':50}]],[['cc0:success-1','winning',.5]],hit='winning'),
 sh('the',HA,mv(c(0,700,0,1000,-12,6),c(0,720,0,620,0,0),1.3),[SV(0,1.35),EYE(-80,-760,dz=30),EYE(80,-760,dz=30),['cobweb',{'x':1080,'y':0,'s':1.3,'ui':1,'at':'no'}]],[['cc0:error-4','no',.7]],hit='out'),
 sh('and',DK,mv(c(0,640,0,1700,10,14,1450,6),c(0,660,0,1250,-4,4,1450,-2),1.7),[['rays',{}],BD()],[['cc0:tick-soft','then',.6],['cc0:impact-wood-light','moves',1]],hit='rook'),
 sh('for',HA,mv(c(0,900,0,820,-14,0),c(0,960,0,360,-2,0),1.6),[P('ka',0,[[0,'stand'],['no#2','shrug'],['all','omg']],[[0,'flat'],['no#2','shock']],fx=[[0,None],['all','shockline']])],[['cc0:question','no#2',.8]],hit='all'),
])
S.append([
 sh(None,HA,mv([-300,300,1300,0,640,0,1250,-5],[-60,300,1050,0,700,0,1250,2],1.3),[P('ka',0,[[0,'stand'],['wins','arms']],[[0,'happy'],['wins','yell']]),['confetti',{'at':'wins'}]],[['crowd','wins',.6]],hit='wins'),
 sh('but',RM,mv([420,700,1350,60,340,0,1250,5],[120,620,1150,0,380,0,1250,-2],1.9),[['bed',{'x':0,'y':0,'s':1.05}],P('ka',-30,'lie','flat',y=-210,s=.84,dz=30,f={'lid':0}),['chessman',{'x':250,'y':-760,'s':.8,'kind':'r','col':'#3A3E4E','at':'rook','pop':1,'dz':60}]],[['cc0:clock-tick',.3,.6],['cc0:clock-tick',.9,.6],['cc0:stinger-serious-low','rook',.6]],hit='rook'),
 sh('nobody',RM,mv([-420,420,1200,-20,620,0,1250,-4],[200,420,1100,0,620,0,1250,3],1.6),[['ka',{'x':[[0,-260],[1.6,240]],'s':1,'pose':'walk','face':'worry'}]]+[['chessman',{'x':x,'y':0,'s':.9,'kind':'r','col':'#3A3E4E','dz':-160,'at':f'nobody+{i*.2:.1f}' if i else 'nobody','pop':1}] for i,x in enumerate((-420,-140,140,420))],[['cc0:pop-1','nobody',.5],['cc0:pop-1','nobody+.2',.5],['cc0:pop-1','nobody+.4',.5],['cc0:pop-1','nobody+.6',.5]],hit='that'),
 sh('unless',DK,mv(c(0,760,0,1500,16,8),c(0,800,0,900,-4,2),1.6),[['rays',{}],SV(0,1.7),EYE(-90,-960,'#FF5147',dz=40),EYE(90,-960,'#FF5147',dz=40)],[['cc0:swell-soft-3s','unless',.6],['cc0:switch-1','sees',.7]],hit='sees'),
 sh('that#3',RM,mv(c(0,930,0,700,12,0),c(0,960,0,340,0,0),1.3),[P('ka',0,[[0,'think'],['see','omg']],[[0,'worry'],['see','scream']],fx=[[0,'sweat']])],[['boom','see',.6]],hit='see'),
])
S.append([
 sh(None,HA,mv([400,320,1350,60,600,0,1250,4],[60,320,1150,0,640,0,1250,-2],1.8),[P('ka',-260,'stand',[[0,'focus'],['human','shock']]),SV(250,1.05),EYE(200,-580,dz=30),EYE(300,-580,dz=30),['cap',{}] if 0 else ['bubble',{'s':'MY TURN!','x':170,'y':-1060,'px':96,'at':'human','pop':1,'tail':1,'dz':60}]],[['cc0:stinger-hit-short','human',.7]],hit='human'),
 sh('and',HA,mv(c(-30,900,0,900,-14,0),c(0,940,0,480,-2,0),1.1),[P('ka',0,[[0,'stand'],['loses','cover']],[[0,'worry'],['loses','scream']])],[['crowd','loses',.5],['cc0:error-buzz-soft','loses',.7]],hit='loses'),
 sh('he',HA,mv([300,360,1200,60,600,0,1250,3],[-60,360,1000,0,620,0,1250,-2],1.4),[P('ka',-210,'point','angry',fx='steam'),SV(260,1.05),EYE(210,-580,dz=30),EYE(310,-580,dz=30)],[['cc0:bell-ding','helping',.5]],hit='helping'),
 sh('there',DK,mv(c(0,560,0,1200,-14,4),c(0,560,0,820,4,0),1.4),[['rays',{}],['door',{'x':0,'y':0,'s':1.35,'open':'person','col':'#26304E','in':'#7CFF9A'}],P('gn',0,[[0,'stand'],['person','omg']],[[0,'happy'],['person','shock']],at='person',s=.95,dz=12)],[['cc0:switch-1','person',.8]],hit='person'),
 sh('the#2',OF,mv(c(40,930,0,860,14,0),c(0,960,0,480,2,0),1.2),[P('bo',0,[[0,'stand'],['no','push']],[[0,'flat'],['no','angry']]),['text',{'s':'NO!','ui':1,'x':540,'y':340,'px':300,'col':'bad','pop':1,'at':'no'}]],[['cc0:stamp-thud','no',.9]],hit='no'),
])
S.append([
 sh(None,HA,mv(c(60,930,0,950,18,0),c(0,960,0,560,2,0),2.2),[P('ka',0,[[0,'sad'],['rubs','cover']],'tired')],[['cc0:swell-soft-3s','sighs',.5]],hit='face'),
 sh('he#3',HA,mv([-200,420,1200,0,600,0,1250,-3],[-200,420,1500,60,560,0,1250,3],1.7),[['ka',{'x':[[0,-120],['walks',-60],['away',640]],'s':1,'pose':[[0,'stand'],['walks','walk']],'face':'angry'}],SV(-330,1.05,dz=-80),EYE(-380,-580,dz=-40),EYE(-280,-580,dz=-40)],[['cc0:'+W,'walks',.7]],hit='away'),
 sh('for',DK,mv([0,60,1200,0,820,0,1250,4],[0,60,1700,0,700,0,1250,-2],2.2),[['rays',{}],SV(0,1.7),EYE(-90,-960,dz=40),EYE(90,-960,dz=40),['crown',{}] if 0 else ['trophy',{'x':0,'y':-1240,'s':1.3,'at':'wins','drop':1,'dz':30}],['confetti',{'at':'wins'}]],[['cc0:stinger-win-strings','wins',.8],['crowd','wins',.5]],hit='wins'),
 sh('against',HA,mv(c(0,930,0,640,-10,0),c(0,960,0,400,0,0),1.2),[P('ka',0,'omg',[[0,'worry'],['champion','scream']])],[['boom','champion',.6]],hit='champion'),
])
S.append([
 sh(None,DK,mv([-620,640,1300,-300,640,0,1250,0],[620,640,1300,300,640,0,1250,0],1.3),[['rays',{}]]+[['calendar',{'x':x,'y':-640,'s':.8,'big':n,'top':'YEAR'}] for x,n in ((-640,1),(-215,5),(215,10),(640,15))],[['cc0:whoosh-long-2s',.02,.7],['cc0:page-turn',.5,.6]],hit='later'),
 sh('one',OF,mv([360,300,1250,40,620,0,1250,4],[60,300,1000,0,660,0,1250,-2],2.3),[P('en',-160,[[0,'shiver'],['finally','wave']],[[0,'shy'],['finally','smug']]),ROOK(230,1.2,at='rook',pop=1)],[['cc0:pop-1','rook',.7]],hit='rook'),
 sh('what',DK,mv(c(0,850,0,1500,-10,6),c(0,850,0,700,2,0),1.6),[['rays',{}],SV(0,1.7),EYE(-90,-960,dz=40),EYE(90,-960,dz=40)]+Q('what'),[['cc0:riser-short-2s','what',.7]],hit='see'),
])
S.append([
 sh(None,OF,mv(c(0,930,0,820,-12,0),c(0,960,0,400,-1,0),.9),[P('en',0,[[0,'shrug']],[[0,'yell'],['nothing+.4','smug']])],[['cc0:stinger-sax-short',.05,.8]],hit='nothing'),
 sh('it',DK,mv(c(0,640,0,1200,14,2),c(0,640,0,820,0,0),1),[['rays',{}],SV(0,1.35),['bug',{'x':[[0,-300],['bug',0]],'y':[[0,-1100],['bug',-760]],'s':1.6,'dz':60}]],[['cc0:glitch-soft-1','bug',.9]],hit='bug'),
 sh('the',HA,mv([-300,360,1200,0,640,0,1250,-4],[-60,360,1000,0,680,0,1250,2],1.1),[SV(0,1.25),EYE(-75,-700,'#FFD23A',dz=30),EYE(75,-700,'#FFD23A',dz=30),['text',{'s':'UHM...','ui':1,'x':540,'y':340,'px':240,'col':'cap','pop':1,'at':'stuck'}]],[['cc0:error-buzz-soft','stuck',.8]],hit='stuck'),
 sh('so',DK,mv(c(0,640,0,1550,-12,12,1450,-4),c(0,660,0,1220,4,4,1450,2),1.4),[['rays',{}],['chessboard',{'x':0,'y':-820,'w':840,'pos':POS,'move':[['move','d5','d1']],'hl':[['picked',['d5','a5']],['a',['d5','h5']],['move',['d5','d1']]]}]],[['cc0:tick-soft','picked',.7],['cc0:tick-soft','a#2',.7],['cc0:impact-wood-light','move',1]],hit='move'),
 sh('at',HA,mv(c(-30,930,0,760,-10,0),c(0,970,0,320,0,0),1.3),[P('ka',0,[[0,'stand'],['random','cover']],[[0,'flat'],['random','scream']],fx=[[0,None],['random','steam']])],[['boom','random',.8]],hit='random'),
])
o=json.load(open(R+F['mr-deepblue-s2']+'1.json')); cast=o['cast']
cast.update({'ka':{**cast['ka'],'s':1.0,'hv':2,'hairc':1},'en':{**cast['en'],'hv':6,'glasses':1,'top':'shirt'},'gn':{'base':'man','c1':'#3FC1A5','skin':0,'hairc':3,'hv':3,'glasses':1},'bo':{'base':'suit','c1':'#26305E','tie':'#6CC4FF','hairc':5,'skin':0,'hv':4}})
cast.pop('e2',None)
D={'mood':'vintage','cast':cast,'draw':{'nohook':1}}
if __name__=='__main__': print(save('mr-deepblue-s2',S,**D),sum(map(len,S)),'shots')
