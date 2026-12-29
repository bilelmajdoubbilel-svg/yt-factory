from lib import *
ICE={'place':'plain','time':'dusk'}; PI={'place':'pitch','time':'day'}; PG={'place':'pitch','time':'grey'}; PN={'place':'pitch','time':'night'}; OF={'place':'office','time':'day'}; CLUB={'place':'room','wall':'#5A78A8','floor':'#3A4460','window':1}; HOME={'place':'room','wall':'#C98A5A','floor':'#6B4634','window':1}; AIR={'place':'hall'}; DK={'place':'dark'}; ST={'place':'street','time':'grey'}
SZ={'scout':.98}
P=lambda n,x,pose,face,**k:[n,{'x':x,'s':SZ.get(n,1),'pose':pose,'face':face,**k}]
BL=lambda **k:['ball',{'kind':'soccer','size':54,**k}]
o=json.load(open(R+F['st-volcano-s2']+'1.json'))
CONE=[i for i in o['scenes'][0]['shots'][0]['items'] if i[0]=='group'][0][1]['items']
def VOL(x=0,s=1.5,dz=-420,lava='end',**k):
    y=-620*s
    r=[['group',{'x':x,'y':0,'s':s,'dz':dz,'items':CONE,**k}],['smoke',{'x':x,'y':y-60,'h':1300,'w':240,'size':150,'n':16,'dz':dz-10,'col':'#5A5560','speed':.35}]]
    if lava is not None: r+=[['fire',{'x':x,'y':y+20,'w':210,'h':420,'dz':dz+4,**({'at':lava} if lava!='end' else {})}]]
    return r
ROCKS=lambda x=0,y=-930,dz=-300,at=0:[['rock',{'x':[[at,x],[f'{at}+1.1' if isinstance(at,str) else at+1.1,x+a]],'y':[[at,y],[f'{at}+.45' if isinstance(at,str) else at+.45,y-b],[f'{at}+1.1' if isinstance(at,str) else at+1.1,-20]],'s':c_,'dz':[[at,dz],[f'{at}+1.1' if isinstance(at,str) else at+1.1,d]],'at':at}] for a,b,c_,d in ((-520,700,.5,200),(480,820,.6,120),(-250,980,.4,340),(700,520,.45,-60),(140,1050,.5,300))]
S=[]
S.append([
 sh(None,ICE,mv([-300,240,1700,0,900,-300,1250,-6],[120,200,1350,0,980,-300,1250,3],1.8),VOL()+ROCKS()+[P('sam',-330,'omg','shock',dz=420,fx=0)],[['boom',.02,1],['cc0:impact-soft-2',.5,.7]],hit='volcano'),
 sh('the',PI,mv(c(0,640,0,1400,24,5),c(0,760,0,960,8,2),2),[P('mys',0,[[0,'stand'],['best','hips']],'smug'),BL(x=170,y=-30,dz=40),['confetti',{'to':'striker'}],['text',{'s':'?','x':0,'y':-1200,'px':300,'col':'cap','pop':1,'at':'striker'}]],[['crowd',.05,.6],['cc0:question','striker',.6]],hit='striker'),
])
S.append([
 sh(None,PG,mv([-500,200,1300,0,560,0,1250,5],[-160,220,1100,60,580,0,1250,-2],1.5),[P('b1',-140,[[0,'kick'],['blackburn','kick']],'focus'),BL(trail=1,fly=['blackburn',"can't",[-40,-60],[900,-1500],60],at=0)],[['cc0:dry-thud','blackburn',.8]],hit='blackburn'),
 sh('score',PG,mv([0,700,1700,0,420,0,1250,-3],[0,500,1350,0,440,0,1250,2],1.3),[['goal',{'x':0,'y':-30,'w':760,'h':480,'dz':-120}],['chair',{'x':0,'y':0,'s':.62,'dz':-70,'col':'#B0332E'}],P('kp',0,'sit','sleep',dz=-40)]+[['cobweb',{'x':372,'y':-500,'s':.75,'dz':-110}]],[['cc0:tick-soft',.2,.6],['cc0:error-1','score',.5]],hit='score'),
 sh('all',PG,mv([-700,520,900,-280,680,0,1250,0],[500,520,900,220,680,0,1250,0],1.5),[P('b1',-420,'shrug','shy'),P('b2',0,'cover','sad',dz=-30,fx=0),P('b3',400,'sad','sad',flip=1)],[['cc0:downlifter-2s',.05,.5]]),
 sh('eight',DK,mv(c(0,640,0,1250,0,0,1450,-7),c(0,640,0,900,0,0,1450,2),1.8),[['rays',{}],['num',{'v':[[0,0],['goals',8]],'fmt':'#','x':0,'y':-560,'px':520,'col':'bad'}]],[['cc0:calculator-keys',.02,.5],['cc0:error-buzz-soft','whole',.6]],hit='goals'),
])
S.append([
 sh(None,PG,mv(c(0,900,0,960,-18,-3),c(0,950,0,500,-4,-1),1.7),[P('scout',0,[[0,'eyes'],['found','up']],[[0,'focus'],['found','yell']],fx=[[0,0],['found','shockline']])],[['cc0:swell-soft-3s',0,.4],['cc0:bell-ding','found',.7]],hit='found'),
 sh('a',{'place':'pitch','time':'morning'},mv([600,120,1300,60,620,0,1250,5],[260,100,950,20,680,0,1250,-3],1.6),[P('mys',0,[[0,'run'],['poland','hips']],[[0,'focus'],['poland','smug']]),BL(x=170,y=-30,dz=40),['flag',{'x':-420,'y':-520,'w':300,'h':200,'kind':'pl','dz':-160}]][:2],[['cc0:pop-1','poland',.6]],hit='poland'),
 sh('he',{'place':'pitch','time':'morning'},mv([-300,140,900,-40,620,0,1200,-6],[-140,120,780,0,640,0,1200,4],.8),[P('mys',-80,[[0,'kickback'],['scores','kick']],'yell'),BL(trail=1,fly=['scores','end',[60,-60],[1200,-700],40],at=0)],[['cc0:dry-thud','scores',.9],['crowd','scores',.5]],hit='scores'),
 sh('and',PG,mv([420,900,900,0,560,0,1200,7],[260,860,800,0,600,0,1200,-4],.8),[['mys',{'x':0,'y':[[0,-120],['scores#2',-300],['scores#2+.3',-60]],'s':1,'pose':'cheer','face':'yell'}],BL(trail=1,fly=[0,'scores#2',[-900,-1100],[60,-1150],90]),BL(trail=1,fly=['scores#2','end',[60,-1150],[1200,-500],20],at='scores#2')],[['cc0:dry-thud','scores#2',.9],['crowd','scores#2',.6]],hit='scores#2'),
 sh('and#2',PN,mv([0,300,-420+1400,0,560,0,1200,-4],[0,260,860,0,600,0,1200,4],1.1),[['goal',{'x':0,'y':-30,'w':760,'h':500,'dz':-200}],P('kpl',-190,'keeper','shock',dz=-120),BL(trail=1,fly=[0,'scores#3',[700,-60],[180,-400],80]),P('mys',330,'arms','yell',flip=1,dz=140)],[['cc0:dry-thud',.05,.8],['crowd','scores#3',.9]],hit='scores#3'),
])
S.append([
 sh(None,CLUB,mv(c(0,900,0,1000,18,1),c(0,940,0,620,6,0),1.4),[P('sam',0,[[0,'think'],['wants','up']],[[0,'smug'],['wants','yell']])],[['cc0:success-1','wants',.5]],hit='wants'),
 sh('the#2',CLUB,mv([-260,560,1250,0,640,0,1250,-4],[-60,560,1050,0,660,0,1250,2],1.8),[['moneybag',{'x':-180,'y':0,'s':'£','at':'three','pop':1,'dz':60}],['moneybag',{'x':60,'y':0,'s':'£','at':'million','pop':1,'dz':90}],['moneybag',{'x':290,'y':0,'s':'£','at':'pounds','pop':1,'dz':60}],P('sam',-420,'point','happy',dz=-60),['text',{'s':'£3 MILLION','y':-1130,'px':165,'col':'good','pop':1,'at':'pounds'}]],[['cc0:coin-drop','three',.7],['cc0:coin-drop','million',.7],['cc0:cash-register-cha-ching','pounds',.8]],hit='pounds'),
 sh('but',CLUB,mv(c(0,930,0,900,-18,-2),c(0,960,0,440,-4,0),1.4),[P('chair',0,[[0,'cross'],['worries','think']],[[0,'flat'],['worries','worry']],fx=[[0,0],['worries','sweat']])],[['cc0:stinger-serious-low',.05,.5]],hit='worries'),
 sh('do',CLUB,mv([420,440,1200,0,640,0,1250,4],[160,440,1050,0,660,0,1250,-3],2.2),[P('chair',-230,'shrug','flat'),P('sam',230,[[0,'stand'],['great','omg']],[[0,'happy'],['great','angry']],flip=1,fx=[[0,0],['really','steam']])],[['cc0:question','poland',.6]],hit='really'),
])
S.append([
 sh(None,CLUB,mv(c(-40,860,0,1050,16,2),c(-20,900,0,760,6,1),1.2),[P('sam',0,[[0,'phone'],['invite','wave']],'happy')],[['cc0:notification-2',.05,.6]]),
 sh('come',HOME,mv([-300,420,1250,0,640,0,1250,-4],[-80,420,1050,0,660,0,1250,3],2),[P('mysc',0,[[0,'phone'],['club','cheer']],[[0,'focus'],['club','happy']]),['bubble',{'s':'COME OVER!','x':-120,'y':-1190,'px':120,'at':0,'pop':1}]],[['cc0:pop-1',.05,.5],['cc0:success-1','club',.5]]),
 sh('the',AIR,mv([500,420,1400,60,560,0,1250,4],[200,420,1150,20,600,0,1250,-2],1.4),[P('mysc',-150,[[0,'walk'],['booked','up']],'happy'),['suitcase',{'x':160,'y':0,'s':1}],['paper',{'x':300,'y':-640,'w':420,'h':230,'head':'TICKET','px':90,'rows':1,'at':'booked','pop':1,'dz':60}]],[['cc0:drag-item',.1,.4],['cc0:stamp-thud','booked',.7]],hit='booked'),
 sh('and',ICE,mv([0,260,1900,0,760,-300,1250,0],[0,240,1500,0,860,-300,1250,0],1.6),VOL(lava=None)[:1]+[['bird',{'x':-300,'y':-1100,'s':.5}]],[['cc0:swell-soft-3s',0,.6],['cc0:riser-short-2s','iceland',.5]]),
 sh('boom',ICE,mv([-200,160,1200,0,1100,-300,1250,-9],[160,200,1900,0,900,-300,1250,5],1.2),VOL()+ROCKS(),[['boom',.02,1],['boom',.45,.8],['cc0:impact-soft-2',.2,.9]],hit='boom'),
])
S.append([
 sh(None,DK,mv([-700,640,1200,-260,640,0,1250,3],[500,640,1200,200,640,0,1250,-3],1.6),[['smoke',{'x':x,'y':300,'h':1500,'w':500,'size':170,'n':12,'col':'#6A6470','dz':z}] for x,z in ((-700,-60),(-300,40),(100,-60),(500,40),(850,-60))]+[['plane',{'x':[[0,-260],[1.6,140]],'y':[[0,-560],[1.6,-700]],'s':.9,'dz':-20,'r':[[0,-6],[1.6,10]]}]],[['cc0:whoosh-long-2s',.02,.8]],hit='ash'),
 sh('no',AIR,mv([260,560,1250,0,700,0,1250,-3],[60,560,1050,0,740,0,1250,2],1.1),[['board',{'x':0,'y':-900,'w':800,'h':420,'label':'FLIGHTS','v':[[0,'---'],['planes','CANCELLED']],'dz':-80}],P('mysc',0,[[0,'eyes'],['planes','omg']],[[0,'worry'],['planes','shock']],dz=60,s=.9)],[['cc0:error-buzz-soft','planes',.8]],hit='planes'),
 sh('not',AIR,mv([0,560,1050,0,440,0,1250,0],[0,560,960,0,440,0,1250,0],1),[P('mysc',-120,'sit','tired'),['suitcase',{'x':190,'y':0,'s':1}]],[['cc0:clock-tick',.05,.7],['cc0:clock-tick',.4,.7]]),
 sh('not#2',AIR,mv([0,560,930,0,440,0,1250,0],[0,560,840,0,440,0,1250,0],1),[P('mysc',-120,'sit','sleep'),['suitcase',{'x':190,'y':0,'s':1}],['cobweb',{'x':1080,'y':0,'s':1.5,'ui':1}]],[['cc0:clock-tick',.05,.7],['cc0:clock-tick',.4,.7]],hit='tomorrow'),
 sh('and',{'place':'pitch','time':'day'},mv(c(0,840,0,1050,18,2),c(0,880,0,800,6,1),1.6),[P('led2',0,[[0,'phone'],['says','yell']],'happy')],[['cc0:notification-2',.05,.7]],hit='germany'),
 sh('hey',AIR,mv(c(-40,900,0,760,-14,0),c(-40,940,0,480,-4,0),1.6),[P('mysc',0,[[0,'phone'],['come','eyes']],[[0,'flat'],['come','happy']],fx=0),['bubble',{'s':'COME TO US!','x':0,'y':-1240,'px':100,'at':'come','pop':1}]],[['cc0:pop-2','come',.6]],hit='us'),
])
S.append([
 sh(None,PN,mv([0,1300,1500,0,460,0,1250,4],[0,800,1150,0,560,0,1250,-2],1.2),[P('led',0,[[0,'stand'],['signs','up']],'happy'),['confetti',{'at':'signs'}]],[['cc0:pencil-write',.05,.6],['crowd','signs',.6]],hit='signs'),
 sh('one',PN,mv([-420,120,1000,-40,640,0,1200,-6],[-160,100,840,0,680,0,1200,4],2),[P('led',-80,[[0,'kick'],['three','arms']],'yell'),BL(trail=1,fly=[.1,.7,[60,-60],[1300,-900],60]),['num',{'v':[[0,0],['three',103]],'fmt':'# GOALS','y':-1190,'px':170,'col':'cap'}]],[['cc0:dry-thud',.1,.9],['cc0:calculator-keys',.2,.5],['crowd','goals',.8]],hit='three'),
 sh('then',PN,mv([420,200,1300,0,600,0,1250,5],[120,200,1050,0,640,0,1250,-2],1.4),[P('leb',0,[[0,'walk'],['munich','hips']],'smug')],[['boom','munich',.6]],hit='munich'),
 sh('one#2',PN,mv([-300,420,1100,-60,440,0,1250,-3],[0,300,1050,0,640,0,1250,3],1.6),[['stage',{'x':-60,'y':0,'w':700,'h':120,'col':'#7A1F2A'}],['leb',{'x':[[0,0],['bench',120]],'y':[[0,-90],['bench',0]],'s':1,'pose':[[0,'sit'],['bench','run']],'face':[[0,'flat'],['bench','focus']]}]],[['whistle','comes',.6],['cc0:'+W,'bench',.7]],hit='bench'),
 sh('and#2',PN,mv([0,260,1200,60,600,0,1250,-5],[0,240,1000,60,640,0,1250,5],1.2),[['goal',{'x':120,'y':-30,'w':900,'h':520,'dz':-220}],P('kpl',170,[[0,'keeper'],['five','cover']],[[0,'shock'],['five','sad']],dz=-140),P('leb',-260,[[0,'kick'],['five','arms']],'yell',dz=80)]+[BL(trail=1,fly=[.04+.17*i,.34+.17*i,[-120,-60],a,60]) for i,a in enumerate(([-160,-420],[420,-430],[60,-460],[330,-120],[-240,-120]))],[['cc0:dry-thud',.04+.17*i,.8] for i in range(5)]+[['crowd','five',.9]],hit='five'),
 sh('in',DK,mv(c(0,640,0,1250,0,0,1450,7),c(0,640,0,880,0,0,1450,-3),1.2),[['rays',{}],['clock',{'x':0,'y':-560,'s':1.6,'v':[[0,0],['nine',1.5]]}]],[['cc0:clock-tick',.05,.8],['cc0:clock-tick',.3,.8],['cc0:success-bell','nine',.7]],hit='nine'),
])
S.append([
 sh(None,{'place':'hall'},mv([-420,900,1300,0,560,0,1250,-5],[-60,560,1000,0,680,0,1250,2],1.8),[P('suitl',0,[[0,'stand'],['best','lift']],'happy'),['award',{'x':-250,'y':0,'s':1,'at':0,'pop':1,'dz':40}],['award',{'x':250,'y':0,'s':1,'at':'best','pop':1,'dz':40}],['confetti',{'at':'best'}]],[['cc0:stinger-fanfare-short','best',.7],['crowd','world',.6]],hit='best'),
 sh('and',ST,mv(c(0,640,0,1400,20,5),c(0,700,0,1050,8,3),2.4),[P('fan',-190,'sad','sad'),P('sam',200,[[0,'stand'],['premier','cover']],[[0,'sad'],['premier','sad']],flip=1,fx=0),['rain',{}]],[['cc0:downlifter-2s',.05,.6],['cc0:error-4','premier',.5]],hit='anymore'),
 sh('his',PN,mv(c(0,1080,0,1100,-16,-6),c(0,980,0,520,-4,-1),1.8),[P('pol',0,[[0,'stand'],['robert','hips']],'smug')],[['cc0:riser-short-2s',.02,.5],['boom','lewandowski',.9],['crowd','lewandowski',.6]],hit='lewandowski'),
 sh('and#2',{'place':'sea','time':'day'},mv([-600,700,1500,0,800,0,1250,-4],[400,760,1300,0,820,0,1250,3],1.6),[['plane',{'x':[[0,-420],[1.6,420]],'y':-820,'s':1.2}]],[['cc0:whoosh-long-2s',.02,.7]],hit='flown'),
 sh('blackburn#2',CLUB,mv(c(0,900,0,960,16,1),c(0,960,0,420,3,0),1.7),[P('sam',0,[[0,'stand'],['choice','omg']],[[0,'shock'],['choice','scream']],fx=[[0,0],['choice','shockline']])],[['cc0:reverse-cymbal-2s',.02,.5],['boom','choice',.8]],hit='choice'),
])
cast=o['cast']; 
cast.update({'mys':{**cast['lew'],'hv':4},'mysc':{**cast['lem'],'hv':4},'led':{**cast['led'],'hv':4},'led2':{**cast['led'],'num':'16','hairc':3,'hv':0},'leb':{**cast['leb'],'hv':4},'pol':{**cast['lew'],'c1':'#F4F6FB','leg':'#D8262B','sock':'#F4F6FB','sock2':'#D8262B','cuff':'#D8262B','num':'9','numc':'#D8262B','hv':4},
 'suitl':{'base':'suit','c1':'#20243A','hairc':1,'hv':4,'skin':0},'chair':{'base':'suit-brown','hairc':5,'glasses':1,'skin':0,'hv':0},'scout':{'base':'man','c1':'#4E6A4A','hat':'cap','hatc':'#2F6FD0','skin':0,'hairc':2,'stache':1},
 'b1':{'base':'sc-blue','c1':'#2F6FD0','leg':'#F4F6FB','num':'10','numc':'#F4F6FB','skin':0,'hairc':3,'hv':1},'b2':{'base':'sc-blue','c1':'#2F6FD0','leg':'#F4F6FB','num':'25','numc':'#F4F6FB','skin':3,'hairc':1,'hat':'bald'},'b3':{'base':'sc-blue','c1':'#2F6FD0','leg':'#F4F6FB','num':'7','numc':'#F4F6FB','skin':1,'hairc':1,'hv':3},'kpl':{'base':'keeper','c1':'#3FA36B','num':'1','skin':0,'hairc':3}})
D={'mood':'bright','cast':cast,'draw':{'nohook':1},'thumbnail':o['thumbnail']}
if __name__=='__main__': print(save('st-volcano-s2',S,**D),sum(map(len,S)),'shots')
