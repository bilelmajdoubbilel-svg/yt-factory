from lib import *
LIFT={'place':'room','wall':'#7A6A8A','floor':'#4A3E58'}; FD={'place':'gridiron','time':'day'}; FN={'place':'gridiron','time':'night'}; CL={'place':'room','wall':'#7FA8A0','floor':'#8A6A4A'}; LOCK={'place':'room','wall':'#2F5F4A','floor':'#173026','lockers':'#3E8064'}; DK={'place':'dark'}
SZ={'fri':1.24,'fris':1.24,'pal':.86,'ne':.9,'ne2':.9,'ne3':.9}
P=lambda n,x,pose,face,**k:[n,{'x':x,'s':SZ.get(n,1),'pose':pose,'face':face,**k}]
FB=lambda **k:['ball',{'kind':'football','size':50,**k}]
S=[]
S.append([
 sh(None,LIFT,mv([-420,420,1500,-60,540,0,1350,-6],[-60,560,1400,-30,540,0,1350,2],1.8),[['elevator',{'x':60,'y':0,'n':'2','open':-1}],['fridge',{'x':60,'y':-30,'s':1.9,'dz':2,'shake':['refrigerator',10,.5]}],P('pal',-400,[[0,'think'],['this','point']],[[0,'worry'],['this','shock']],dz=90)],[['cc0:bell-ding',.05,.7],['cc0:dry-thud','refrigerator',.8],['cc0:question','this',.5]],hit='refrigerator'),
 sh('oh',LIFT,mv([0,620,1500,0,560,0,1450,1],[60,760,1000,0,680,0,1450,-3],1.6),[['elevator',{'x':0,'y':0,'n':'2','open':-1}],P('fris',0,[[0,'stand'],['man','wave']],[[0,'flat'],['man','happy']],dz=6)],[['cc0:pop-large-bubble',0,0]][:0]+[['cc0:disappear',.02,.6],['cc0:stinger-pizzicato-short',"that's",.6]],hit='man'),
])
S.append([
 sh(None,LIFT,mv([420,1500,900,40,520,0,1250,7],[250,1180,980,30,560,0,1250,-3],1.9),[['elevator',{'x':0,'y':0,'n':'4','open':-1}],P('fris',70,'hips','smug',dz=6),P('pal',-250,'omg','hurt',dz=20,fx='sweat')],[['cc0:drag-item',.1,.5],['cc0:dry-thud','corner',.6]],hit='squeezed'),
 sh('and',LIFT,mv([120,200,700,-160,640,0,1150,-6],[40,260,560,-170,680,0,1150,3],2.4),[['elevator',{'x':0,'y':0,'n':'5','open':-1}],P('fris',150,'stand',[[0,'flat'],['refrigerator','shock']],dz=-4),P('pal',-190,[[0,'yell'],['big','point']],[[0,'yell'],['refrigerator','happy']],dz=30)],[['cc0:pop-1','man',.5],['cc0:pop-2','big',.5]],hit='refrigerator'),
 sh('and#2',LIFT,mv(c(0,900,0,900,-20,3),c(0,950,0,470,-6,0),1.5),[P('fris',0,[[0,'think'],['name','shrug']],[[0,'worry'],['name','happy']])],[['cc0:swell-soft-3s',0,.4]]),
 sh('the#2',DK,mv(c(0,560,0,1500,0,-8,1450,-10),c(0,600,0,1250,0,-8,1450,2),1.1),[['rays',{}],P('fris',-190,'cross','smug'),['fridge',{'x':240,'y':0,'s':2.0}]],[['boom','refrigerator#2',.8],['cc0:success-bell','refrigerator#2',.5]],hit='refrigerator#2'),
])
S.append([
 sh(None,CL,mv([-520,150,1000,0,520,0,1250,5],[-160,130,950,0,560,0,1250,-3],2.6),[['k1',{'x':-330,'s':.6,'pose':'eyes','face':'shock'}],['kidf',{'x':0,'s':1.02,'pose':[[0,'wave'],['two','hips']],'face':'happy','dz':-40}],['k2',{'x':260,'s':.6,'flip':1,'pose':'omg','face':'shock'}],['k3',{'x':450,'s':.6,'flip':1,'pose':'point','face':'happy','dz':-30}]],[['cc0:bell-ding',.05,.5],['cc0:impact-soft-3','two',.7]],hit='two'),
 sh('then',{'place':'hall'},mv(c(0,620,0,1500,28,6),c(0,760,0,1000,12,3),1.9),[P('fri',0,[[0,'wave'],['nfl','arms']],'happy'),['camera',{'x':-420,'y':-420,'z':.8,'dz':120}],['confetti',{'at':'nfl'}]],[['cc0:camera',0,0]][:0]+[['cc0:success-1','picks',.5],['crowd','nfl',.5]],hit='nfl'),
 sh('and',LOCK,mv(c(0,930,0,1000,-22,-5),c(0,960,0,440,-6,-2),2.4),[P('coa2',0,[[0,'cross'],['what','yell']],[[0,'angry'],['what','yell']],fx=[[0,''],['what','red+steam']])],[['cc0:error-buzz-soft','what',.6]],hit='wasted'),
 sh('wasted',LOCK,mv([300,1900,900,0,420,0,1250,8],[160,1500,950,0,480,0,1250,0],.9),[P('fri',0,'sad','sad',fx='gloom')],[['cc0:error-4',.05,.5]]),
])
S.append([
 sh(None,FD,mv([500,180,1300,-60,560,0,1250,-4],[260,150,1100,-20,600,0,1250,2],2.2),[P('coa',-190,[[0,'cross'],['big','eyes']],'focus'),P('ne2',330,'crouch','focus',flip=1,dz=-300,s=1),P('ne3',560,'crouch','focus',flip=1,dz=-300)],[['whistle','watches',.4]]),
 sh('five',FD,mv([-300,240,1250,-200,520,0,1250,-6],[420,240,1250,320,520,0,1250,3],.9),[['fri',{'x':[[0,-420],[1,420]],'s':1.24,'pose':'run','face':'yell'}],['ne2',{'x':[[0,-760],[1,-160]],'s':.95,'pose':'run','face':'tired','dz':-160}],['smoke',{'x':[[0,-560],[1,280]],'y':0,'h':200,'w':260,'size':50,'col':'#C9B48E'}]],[['cc0:whoosh-long-2s',0,.7]]),
 sh('and',FD,mv(c(0,900,0,860,22,5),c(0,960,0,430,5,0),2),[P('coa',0,[[0,'think'],['crazy','up']],[[0,'focus'],['crazy','shock'],['idea','smug']],fx=0)],[['cc0:swell-soft-3s',0,.4],['cc0:bell-ding','idea',.7]],hit='idea'),
 sh('what',FD,mv(c(0,640,0,1300,-24,6),c(0,700,0,1050,-10,4),1.6),[P('coa',-280,[[0,'hold'],['ball','stand']],'happy',hold=['ball',{'kind':'football','size':50,'to':'ball'},'F']),P('fri',190,[[0,'stand'],['ball','hold']],[[0,'flat'],['ball','shock']],flip=1,fx=0),FB(x=30,y=-560,at='ball')],[['cc0:pop-1','ball',.6]],hit='ball'),
 sh('to',FD,mv(c(0,900,0,700,14,2),c(0,960,0,400,3,0),1.2),[P('fri',0,'omg','shock',fx='shockline')],[['cc0:question','refrigerator',.6]],hit='refrigerator'),
])
S.append([
 sh(None,FN,mv([120,110,2600,0,640,0,1300,-3],[40,90,760,0,720,0,1300,3],2.8),[P('fri',0,'run','yell',shake=['three',14,2.6]),['smoke',{'x':0,'y':0,'h':240,'w':600,'size':60,'col':'#C9B48E','dz':-80}]],[['boom',.1,.6],['boom','thirty-five',.6],['boom','coming',.7],['cc0:riser-short-2s','pounds',.5]]),
 sh('who',FN,mv([-420,900,900,0,520,0,1250,4],[-120,760,850,0,560,0,1250,-3],1.5),[P('ne',-260,'shiver','worry',fx='sweat'),P('ne2',0,'shiver','shock',fx=0),P('ne3',260,'shiver','worry',flip=1,fx='sweat')],[['cc0:clock-tick',.1,.6],['cc0:clock-tick',.6,.6]]),
 sh('exactly',FN,mv([0,1700,1150,0,420,0,1250,-8],[100,1350,1050,0,480,0,1250,8],.8),[['ne',{'x':[[0,-160],[.6,-520]],'y':[[0,0],[.3,-560],[.7,-330]],'r':[[0,0],[.6,-78]],'s':.9,'pose':'omg','face':'shock'}],['ne3',{'x':[[0,160],[.6,520]],'y':[[0,0],[.3,-700],[.7,-420]],'r':[[0,0],[.6,82]],'s':.9,'pose':'omg','face':'shock','flip':1}],P('fri',0,'run','yell',hold=['ball',{'kind':'football','size':50},'F'])],[['cc0:impact-soft-2',.03,.9],['cc0:dry-thud',.3,.7]],hit='exactly'),
 sh('touchdown',FN,mv([-200,90,1000,0,680,0,1200,-5],[80,80,860,0,760,0,1200,4],1.1),[P('fri',0,'arms','yell'),['confetti',{}]],[['crowd',0,.9],['cc0:stinger-win-brass',.02,.5]],hit='touchdown'),
 sh('and#2',FN,mv([700,300,1200,60,900,0,1250,4],[420,260,1050,40,860,0,1250,-3],1.9),[P('fri',0,[[0,'eyes'],['catches','hold']],[[0,'worry'],['catches','shock']],y=[[0,0],['even',-160],['catches',-120],['it',0]],fx=0),FB(trail=1,spin=9,fly=[.1,'catches',[900,-1500],[70,-820],160],to='catches'),FB(x=100,y=-700,at='catches')],[['cc0:'+W,.1,.5],['cc0:pop-2','catches',.7]],hit='catches'),
])
S.append([
 sh(None,{'place':'gridiron','time':'night'},mv([-700,900,1500,0,560,0,1250,8],[-120,300,1050,0,520,0,1250,-2],1.5),[['trophy',{'x':0,'y':0,'s':1.7}],['confetti',{}]],[['crowd',0,.8],['cc0:stinger-fanfare-short',0,.5]],hit='super'),
 sh('one',FN,mv([-60,70,760,0,440,0,1200,-7],[60,60,640,0,480,0,1200,2],1.1),[P('ne',-300,'crouch','angry',fx=0),P('ne2',0,'crouch','angry',fx=0),P('ne3',300,'crouch','angry',flip=1,fx=0)],[['cc0:stinger-serious-low',0,.6]]),
 sh('everybody',FN,mv(c(0,620,0,1500,24,2),c(0,760,0,1050,10,0),2),[P('pay',0,[[0,'stand'],['walter','hips']],'smug'),['patch',{'x':0,'y':-30,'w':300,'h':40,'col':'#FFE9A8'}],['rays',{'x':0,'y':-600}]][:1]+[['crowd',{'x':0,'y':0,'dz':-420,'n':7}]],[['cc0:shimmer-long',0,0]][:0]+[['cc0:swell-soft-3s',0,.5],['crowd','walter',.6]],hit='walter'),
 sh('and',FN,mv(c(0,900,0,900,-18,-4),c(0,950,0,460,-4,-2),1.2),[P('coa',0,[[0,'yell'],['calls','point']],'yell',fx=0)],[['whistle','coach',.4]]),
 sh('the#4',FN,mv(c(-60,700,0,1300,10,4),c(-60,760,0,900,4,2),1.2),[P('fri',-230,[[0,'point'],['refrigerator','shrug']],[[0,'shock'],['refrigerator','smug']],fx=0),P('pay',230,'omg','shock',flip=1,dz=-40)],[['boom','refrigerator',.8],['cc0:stinger-hit-short','refrigerator',.6]],hit='refrigerator'),
])
S.append([
 sh(None,FN,mv([520,150,900,0,480,0,1200,8],[260,120,820,0,560,0,1200,-5],1.2),[['ne',{'x':-60,'s':.95,'pose':[[0,'push'],['over','lie']],'face':[[0,'yell'],['over','hurt']],'dz':60,'fx':0}],['fri',{'x':[[0,-420],['linebacker',120]],'y':[[0,0],['over',-190],['linebacker',0]],'s':1.24,'pose':'run','face':'yell','hold':['ball',{'kind':'football','size':50},'F']}]],[['cc0:impact-soft-2','over',.9]],hit='over'),
 sh('and',FN,mv([0,2300,1000,0,300,0,1250,-9],[80,1900,950,0,420,0,1250,6],.9),[P('fri',0,'down','yell'),['ball',{'kind':'football','size':56,'spin':8,'fly':[0,.35,[60,-900],[130,-40],30]}],['confetti',{}]],[['cc0:stamp-thud',.3,.9],['crowd',.3,.9]],hit='scores'),
 sh('the',FN,mv([-420,90,900,0,560,0,1200,4],[-160,80,900,0,680,0,1200,-2],1.8),[['podium',{'x':0,'y':0,'s':1}]][:0]+[P('fri',0,'hips','smug'),['num',{'v':[[0,0],['man',335]],'fmt':'# POUNDS','y':-1130,'px':170,'col':'cap'}]],[['cc0:calculator-keys',0,.4],['cc0:impact-soft-3','ever',.7]],hit='ever'),
 sh('the#2',FN,mv(c(0,520,0,1700,-24,8),c(0,600,0,1300,-8,5),1),[P('fri',0,'arms','yell',dz=-20),['fan',{'x':-400,'s':.95,'pose':'cheer','face':'happy','dz':40}],P('pay',400,'cheer','happy',flip=1,dz=40),['confetti',{}]],[['crowd',0,.7]]),
 sh('and#2',DK,mv(c(0,640,0,1500,0,0,1450,-8),c(0,620,0,760,0,0,1450,2),1.4),[['rays',{}],['ring',{'x':0,'y':-620,'s':1.7,'at':0,'pop':1}]],[['cc0:reverse-cymbal-2s',0,.4],['cc0:success-chime','ring',.6]],hit='ring'),
])
S.append([
 sh(None,LOCK,mv(c(0,820,0,1000,20,4),c(0,860,0,800,8,2),1.6),[['fan',{'x':-120,'s':1,'pose':'hold','face':'smug'}],['ring',{'x':20,'y':-590,'s':.5,'at':'size','pop':1,'dz':40}]],[['cc0:pop-1','size',.6]],hit='ten'),
 sh('his',LOCK,mv(c(0,640,0,1700,-12,2),c(0,640,0,1050,-4,0),1.3),[['fan',{'x':-330,'s':.9,'pose':'omg','face':'shock'}],['ring',{'x':150,'y':[[0,-1700],['twenty-five',-560]],'s':2.6,'dz':40}]],[['cc0:faller',0,0]][:0]+[['cc0:whoosh-long-2s',0,.5],['boom','twenty-five',.9]],hit='twenty-five'),
 sh('a#2',DK,mv([0,1250,900,0,560,0,1250,-6],[60,760,1000,0,480,0,1250,3],2),[['rays',{}],['ring',{'x':0,'y':-560,'s':2.3}],['coin',{'x':0,'y':[[0,-1500],['coin',-1150],['right',-1000],['through',-470],['it',-440],['it+.35',300]],'size':104,'a':'50c','spin':0,'dz':14}]],[['cc0:coin-drop','fits',.8],['cc0:coin-clink','it',.8]],hit='through'),
 sh('so',LOCK,mv(c(-40,900,0,1100,16,-3),c(-40,930,0,720,6,-1),1.6),[P('coa2',-130,[[0,'cross'],['pick','cover']],[[0,'flat'],['pick','shy']],dz=60),P('fri',250,'hips','smug',flip=1,dz=-120)],[['cc0:stinger-sax-short','pick',.5]],hit='pick'),
 sh('got',FN,mv([-260,130,1100,0,680,0,1250,-5],[-40,110,700,20,860,0,1250,1],2.6),[P('fri',0,[[0,'stand'],['biggest','point']],[[0,'smug'],['ever','yell']]),['ring',{'x':250,'y':-820,'s':.95,'dz':90,'at':'biggest','pop':1}],['confetti',{'at':'ever'}]],[['cc0:riser-short-2s',0,.5],['boom','ever',.8],['crowd','ever',.9]],hit='ever'),
])
o=json.load(open(R+F['fs-fridge-s2']+'1.json')); cast=o['cast']
cast.update({'coa2':{'base':'suit-brown','hairc':5,'glasses':1,'hat':'cap','hatc':'#16213F'},'pay':{**cast['fri'],'fat':0,'num':'34'},'fan':{'base':'fb-blue','c1':'#16213F','hatc':'#16213F','leg':'#F4F6FB','num':'9','skin':0},'ne2':{'base':'fb-red','num':'56','skin':3},'ne3':{'base':'fb-red','num':'50','skin':1},'kidf':{'base':'kid','c1':'#E0672A','skin':4,'fat':1,'hairc':1},'k1':{'base':'kid','c1':'#3E8FD0','skin':0},'k2':{'base':'kid','c1':'#F2B632','skin':3,'hairc':1},'k3':{'base':'kid','c1':'#6CB07A','skin':1}})
D={'mood':'drive','cast':cast,'draw':{'nohook':1},'thumbnail':{**o['thumbnail'],'words':[['A FRIDGE','white'],['SCORED?!','yellow']]}}
if __name__=='__main__': print(save('fs-fridge-s2',S,**D),sum(map(len,S)),'shots')
