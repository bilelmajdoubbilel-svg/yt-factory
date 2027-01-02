from common import *
DG='#B9C0CE'; D2='#8E97AA'
dog=lambda x,y=0,s=1,**k:['dog',{'x':x,'y':y,'s':s,'col':DG,**k}]
OLD={'place':'room','wall':'#8C7A62','floor':'#4A3A2C','window':0}; NY={'place':'street','time':'night'}
S=[]
S.append([
 sh(None,NY,mv([-420,240,1500,80,420,0,1250,-6],[60,260,1250,120,520,0,1250,3],1.9),[['firework',{'x':-300,'y':-1180,'at':0}],['firework',{'x':320,'y':-1260,'at':'day','col':'#FFD23A'}],P('bs',[[0,-420],['dog',-180]],[[0,'run'],['dog','grab']],[[0,'yell'],['dog','scream']],dz=-40),dog([[0,-60],['disney',120],['dog',420]],0,1.05,run=1,flip=0,dz=60)],[['cc0:firework-burst' if 0 else 'boom',.05,.5],['cc0:whoosh-medium-1s','dog',.8]],hit='dog'),
 sh('pluto',DK,mv(c(-260,260,0,1000,-16,2),c(0,300,0,760,0,0),.9),[RAY,dog(-110,-20,1.15),TX('PLUTO!','pluto',240,'cap')],[['cc0:stinger-pizzicato-short','pluto',.9]],hit='pluto'),
 sh('now',ST,mv([380,420,1500,0,420,0,1250,5],[0,440,1250,0,460,0,1250,-1],1.5),[P('w1',-330,[[0,'stand'],['anyone','grab']],'happy',dz=-40),P('m1',340,[[0,'stand'],['take','grab']],'yell',dz=-40,flip=1),P('k1',-20,[[0,'cheer']],'happy',s=.72,dz=-120),dog(0,0,.95,dz=90)],[['cc0:pop-1','anyone',.7],['cc0:pop-2','take',.7]],hit='take'),
 sh('for',DK,mv(c(-120,460,0,1150,-12,2,1450,6),c(0,460,0,900,0,0,1450,-2),.8),[RAY,['camera',{'x':-170,'y':-10,'s':1.05}],dog(190,0,.7,flip=1),['clapper',{'x':90,'y':-640,'s':.75}]],[['cc0:camera-shutter-1' if 0 else 'cc0:whoosh-short',.02,.8]],hit='movie'),
 sh('for#2',DK,mv(c(0,340,0,1150,0,2,1450,-8),c(0,360,0,850,0,0,1450,2),.8),[RAY,['shirt',{'x':0,'y':-60,'s':1.35,'col':'#D8262E'}],dog(10,-250,.42,dz=30)],[['cc0:whoosh-short',.02,.8]],hit='t-shirt'),
 sh('even',ST,mv(c(0,930,0,900,10,0),c(0,955,0,430,0,0),.7),[P('m1',0,'point','happy')],[['cc0:bell-ding','you',.8]],hit='you'),
])
S.append([
 sh(None,OLD,mv([-360,420,1500,0,600,0,1250,-4],[40,440,1050,0,620,0,1250,2],2.2),[['tv',{'x':0,'y':-560,'s':.95,'view':{'bg':'plain','cam':[0,-330,1.5],'items':[['dog',{'x':0,'y':0,'s':1.1,'col':'#9A9A9A'}]]}}],['table',{'x':0,'y':0,'w':660,'h':200}],TX('1931',.2,230,'cap'),['sign',{'x':0,'y':-250,'s':'PLUTO','px':120,'post':0,'at':'name','pop':1,'dz':60}]],[['cc0:switch-1',.05,.7],['cc0:pop-1','name',.8]],hit='name'),
 sh('and',OFF,mv([360,420,1400,0,480,0,1250,4],[0,440,1050,0,460,0,1250,-1],2.6),[['safe',{'x':60,'y':0,'s':1.3}],dog(-20,-30,.5,dz=70,to='protected'),P('bs',-330,[[0,'stand'],['protected','hips']],'smug',dz=-40),N([['protected',0],['years',95]],'# YEARS',190,'cap')],[['cc0:drop-metal' if 0 else 'cc0:dry-thud','protected',.8],['cc0:clock-tick','years',.7]],hit='years'),
 sh('then',ST,mv([0,300,1200,0,420,0,1250,-4],[0,700,1700,0,520,0,1250,1],1.4),[P(n,x,'cheer','yell',dz=z,s=.9,flip=int(x>0)) for n,x,z in (('w1',-400,-60),('m1',-200,-140),('k1',0,-180),('m2',200,-140),('w2',400,-60))]+[dog(0,0,.9,dz=100),['confetti',{'at':'everybody'}]],[['crowd','everybody',.8],['cc0:stinger-energetic-hit','everybody',.6]],hit='everybody'),
])
S.append([
 sh(None,NY,mv([-380,300,1400,0,560,0,1250,-4],[0,320,1100,0,600,0,1250,1],1.9),[['calendar',{'x':-190,'y':-620,'s':1,'z':1,'big':1,'top':'JAN 2007'}],['fence',{'x':230,'y':0,'w':420,'h':330,'dz':40}],dog(230,0,.85,dz=-30)],[['cc0:page-turn','20',.8]],hit='20'),
 sh('in',HO,mv([0,300,1700,0,620,0,1250,4],[0,320,1300,0,640,0,1250,-1],1.3),[['capitol',{'x':0,'y':0,'s':1.15,'dz':-120}],TX('1998','1998',260,'cap')],[['cc0:stinger-serious-low','1998',.6]],hit='1998'),
 sh('congress',HO,mv([360,460,1350,0,620,0,1250,4],[0,480,1050,0,660,0,1250,-1],1.6),[['clock',{'x':0,'y':-1010,'size':190,'min':[[0,0],['longer',-3]],'hour':[[0,9],['longer',5]],'dz':-60}],P('p1',-300,[[0,'stand'],['made','up']],'happy'),P('p2',0,[[0,'stand'],['time','wave']],'smug',dz=-40),P('p3',300,[[0,'stand'],['longer','up']],'happy',flip=1)],[['gavel' if 0 else 'cc0:dry-thud','made',.8],['cc0:clock-tick','longer',.9]],hit='longer'),
 sh('disney',OFF,mv(c(-20,930,0,820,-12,0),c(0,955,0,450,0,0),.9),[P('bs',0,[[0,'stand'],['wanted','cheer']],[[0,'smug'],['wanted','happy']])],[['cc0:success-bell','wanted',.7]],hit='wanted'),
 sh('so',DK,mv(c(-200,520,0,1250,-14,3),c(0,520,0,980,0,0),2.2),[RAY,['paper',{'x':0,'y':-540,'z':.95,'head':'THE LAW','rows':7}],['stamp',{'x':0,'y':-520,'s':'MICKEY MOUSE','px':74,'at':'mickey','dz':50}]],[['cc0:stamp-thud','mickey',.9]],hit='mickey'),
])
S.append([
 sh(None,NY,mv([0,260,1500,0,760,0,1250,-4],[0,280,1200,0,800,0,1250,2],1.5),[['firework',{'x':-260,'y':-1240,'at':.1}],['firework',{'x':300,'y':-1180,'at':'free','col':'#FFD23A'}],['calendar',{'x':0,'y':-640,'z':1.35,'s':1.35,'big':1,'top':'JAN 2024'}]],[['cc0:page-turn',.05,.8],['boom','free',.5]],hit='2024'),
 sh('and',DK,mv([-300,520,1700,0,640,0,1250,-4],[0,520,1200,0,660,0,1250,1],2.4),[['screen',{'x':0,'y':-820,'w':700,'h':520,'view':{'bg':'dark','cam':[0,-560,1.1],'items':[['rays',{}],['hood' if 0 else 'm2',{'x':0,'s':1,'pose':'arms','face':'flat','sil':True}]]}}],['text',{'s':'TRAILER','x':0,'y':-1120,'px':130,'col':'cap','at':'trailer','pop':1}],['crowd',{'x':0,'y':130,'n':9,'dz':60,'s':.8}]],[['cc0:switch-1','somebody',.6],['cc0:riser-short-2s','showed',.5],['boom','trailer',.6]],hit='trailer'),
 sh('for',HO,mv(c(0,900,0,1000,12,2),c(0,940,0,520,0,0),1),[P('w1',-150,'omg','scream'),P('m1',190,'cover','scream',flip=1,dz=-40),['flybat',{'x':[[0,-600],['movie+.3',500]],'y':-1180,'s':.8,'dz':40}]],[['crack','horror',.7]],hit='horror'),
])
S.append([
 sh(None,ST,mv([360,460,1300,0,560,0,1250,4],[0,480,1050,0,560,0,1250,-1],2.4),[P('bs',-270,[[0,'yell'],['only','point']],[[0,'yell'],['only','flat']]),['dog',{'x':210,'y':0,'s':1.05,'col':'#9A9A9A','dz':50}],['sign',{'x':220,'y':-440,'s':'1931','px':150,'post':0,'at':'1931','pop':1}],['text',{'s':'FREE','x':220,'y':-640,'px':150,'col':'good','at':'free','pop':1,'dz':60}]],[['cc0:error-buzz-soft','careful',.6],['cc0:success-bell','free',.8]],hit='careful'),
 sh('and',ST,mv(c(-240,250,0,900,-20,0),c(-60,300,0,620,0,0),1.4),[['dog',{'x':-110,'y':0,'s':1.1,'col':'#9A9A9A','r':[[0,0],['weird',-10]]}]],[['cc0:question','weird',.8]],hit='weird'),
 sh('because',ST,mv([-340,420,1350,0,520,0,1250,-4],[20,440,1000,0,540,0,1250,2],1.1),[['dog',{'x':-170,'y':0,'s':1.05,'col':'#9A9A9A','dz':40}],P('m1',270,[[0,'stand'],['talk','omg']],[[0,'happy'],['talk','shock']],flip=1,dz=-40),B('HELLO!',-210,-640,px=130,at='talk',pop=1)],[['cc0:pop-2','talk',.9]],hit='talk'),
 sh('he',ST,mv(c(160,330,0,950,16,0),c(20,420,0,700,0,0),2.2),[['dog',{'x':140,'y':0,'s':1.15,'col':'#9A9A9A','flip':1,'dz':40}],B('KISS ME!',-20,-700,px=150,at='kiss',pop=1)],[['cc0:stinger-sax-short','kiss',.9]],hit='kiss'),
])
S.append([
 sh(None,DK,mv(c(-300,200,0,1200,-18,4),c(0,220,0,820,0,0),1.1),[RAY,['mtrap',{'x':0,'y':0,'s':1.2,'snap':'trap'}]],[['crack','trap',.9]],hit='trap'),
 sh('the',OLD,mv([-300,420,1350,0,560,0,1250,-4],[0,440,1100,0,580,0,1250,1],2.1),[['tv',{'x':-170,'y':-560,'s':.62,'view':{'bg':'plain','cam':[0,-330,1.5],'items':[['dog',{'x':0,'y':0,'s':1.1,'col':'#9A9A9A'}]]}}],['table',{'x':-170,'y':0,'w':480,'h':280}],['check',{'x':-170,'y':-560,'s':1.3,'at':'free','pop':1,'dz':60}],['moneybag',{'x':260,'y':0,'s':1.25}],['cross',{'x':260,'y':-230,'s':1.1,'at':"isn't",'pop':1,'dz':60}]],[['cc0:success-bell','free',.8],['cc0:error-buzz-soft',"isn't",.9]],hit="isn't"),
 sh('and#2',DK,mv(c(200,420,0,1400,14,5),c(0,460,0,1000,0,0),1.6),[RAY,['rock',{'x':0,'y':0,'s':1.5}],['stamp',{'x':0,'y':-250,'s':'BRAND','px':120,'dz':60}],TX('FOREVER','forever',200,'cap')],[['cc0:stinger-serious-low','forever',.7]],hit='forever'),
 sh('so',ST,mv([340,360,1350,0,520,0,1250,4],[0,380,1100,0,540,0,1250,-1],1),[P('m1',-240,[[0,'point'],['movie','cheer']],'yell'),['camera',{'x':40,'y':0,'s':1,'dz':60}],dog(330,0,.8,flip=1)],[['cc0:pop-1','movie',.8]],hit='movie'),
 sh('but',ST,mv(c(0,900,0,900,-10,0),c(0,950,0,480,0,0),1.6),[P('m1',0,[[0,'think'],['disney','shrug']],[[0,'happy'],['disney','worry']])],[['cc0:question','disney',.8]],hit='disney'),
 sh('then',ST,mv([0,220,1100,0,560,0,1250,5],[0,260,1350,0,600,0,1250,-2],1.5),[P(n,[[0,x0],['too',x]],'run','angry',dz=z,hold=['suitcase',{'s':.4},'B' if 0 else 'F']) for n,x0,x,z in (('l1',-900,-320,-60),('l2',-1000,-110,40),('l3',-1100,110,-60),('l4',-1200,320,40))],[['cc0:sweep-long','lawyers',.7],['boom','come',.5]],hit='come'),
])
S.append([
 sh(None,OFF,mv([-340,420,1300,0,620,0,1250,-4],[20,440,1000,0,660,0,1250,2],1.9),[['calendar',{'x':230,'y':-700,'z':1.1,'s':1.1,'big':1,'top':'JAN 2028'}],P('bs',-200,[[0,'eyes'],["goofy's",'omg']],[[0,'worry'],["goofy's",'scream']])],[['cc0:page-turn',.05,.8],['cc0:downlifter-2s',"goofy's",.6]],hit="goofy's"),
])
cast={'bs':{'base':'suit','c1':'#26305E','tie':'#FFD23A','hairc':5,'skin':0,'hv':4,'s':1.04},
'm1':{'base':'man','c1':'#3FC1A5','leg':'#26305E','skin':0,'hairc':1,'hv':2,'top':'hoodie'},'m2':{'base':'man','c1':'#F28A1A','leg':'#26232F','skin':3,'hairc':0,'hv':4},
'w1':{'base':'woman','c1':'#E86AA6','skin':0,'hairc':2,'long':2,'hv':0},'w2':{'base':'woman','c1':'#7A3E8E','skin':4,'hairc':0,'long':2,'hv':0},'k1':{'base':'kid','c1':'#FFD23A','skin':1,'hairc':1},
'p1':{'base':'suit','c1':'#4A5A7A','tie':'#D8262E','hairc':5,'hv':1},'p2':{'base':'suit','c1':'#6B4326','tie':'#3FC1A5','hairc':0,'skin':3,'hv':1},'p3':{'base':'suit','c1':'#26232F','tie':'#6CC4FF','hairc':3,'hv':5},
'l1':{'base':'suit','c1':'#26232F','tie':'#D8262E','hairc':1,'hv':4,'glasses':1},'l2':{'base':'suit','c1':'#26232F','tie':'#D8262E','hairc':0,'skin':3,'hv':1},'l3':{'base':'suit','c1':'#26232F','tie':'#D8262E','hairc':2,'hv':3},'l4':{'base':'suit','c1':'#26232F','tie':'#D8262E','hairc':5,'hv':0,'glasses':1}}
done('bo-pluto-s1',S,cast,'drive')
