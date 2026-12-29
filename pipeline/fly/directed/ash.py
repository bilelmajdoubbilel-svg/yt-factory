from lib import *
DM={'place':'diamond','time':'day'}; ST={'place':'street','time':'day'}; HO={'place':'room','wall':'#7FB8C4','floor':'#4E7E8A','window':1}; LK={'place':'room','wall':'#8A93B8','floor':'#6B5B6E','lockers':'#C8262E'}
SZ={'k1':.66,'k2':.7}
P=lambda n,x,pose,face,**k:[n,{'x':x,'s':SZ.get(n,1),'pose':pose,'face':face,**k}]
BB=lambda **k:['ball',{'kind':'baseball','size':40,**k}]
BAT={'hold':['bat',{},'F']}
rows=lambda z=-260,n=7,**k:['crowd',{'x':0,'y':0,'dz':z,'n':n,**k}]
OH={'pose':'omg','face':'shock'}
S=[]
S.append([
 sh(None,DM,mv(c(10,960,0,400,-10,0),c(0,940,0,620,6,2),1.6),[P('alin',0,[[0,'stand'],['nose','grab']],[[0,'shock'],['nose','hurt']],fx='stars')],[['cc0:impact-soft-1',0,.9],['cc0:bell-ding',.12,.4]],hit='broken'),
 sh('a#2',DM,mv(c(0,620,0,1500,24,8),c(0,660,0,1150,10,5),1.9),[P('k1',-330,'omg','shock',dz=60),P('alin',0,'cover','hurt',fx='stars'),P('k2',330,'eyes','shock',flip=1,dz=60),BB(size=60,trail=1,spin=9,fly=[0,'hit',[900,-1500],[40,-860],30],to='hit'),BB(size=46,spin=6,fly=['hit',"end",[40,-860],[380,-50],220],at='hit')],[['cc0:'+W,.05,.6],['cc0:impact-soft-2','hit',.9]],hit='hit'),
 sh('and',DM,mv([-500,500,1300,60,620,0,1250,-5],[-120,420,1000,40,680,0,1250,3],1.8),[P('ash',-60,[[0,'stand'],['worse','bat']],[[0,'shy'],['worse','focus']],**BAT)],[['cc0:stinger-serious-low',0,.7]],hit='worse'),
])
S.append([
 sh(None,ST,mv([700,420,1700,100,420,0,1250,4],[-200,320,1300,0,420,0,1250,-2],1.8),[['roundcar',{'x':[[0,-1100],[1.7,80]],'y':0,'s':1.1}]],[['cc0:whoosh-long-2s',0,.6]]),
 sh('alice',ST,mv([-420,300,1100,-60,520,0,1250,-3],[220,320,1050,20,520,0,1250,2],1.7),[P('ali',0,'walk','happy'),P('k1',-280,'walk','happy',dz=50),P('k2',270,'walk','happy',dz=50)],[['cc0:pop-1','alice',.5]],hit='alice'),
 sh('day',DM,mv(c(0,640,0,1350,-20,8),c(0,680,0,1080,-6,5),2),[rows(),P('k1',-290,'cheer','happy',dz=60),P('ali',0,[[0,'wave'],['grandsons','hold']],'happy',hold=['hotdog',{'s':.42},'F']),P('k2',290,'up','happy',flip=1,dz=60)],[['crowd',0,.5]]),
])
S.append([
 sh(None,DM,mv([460,70,900,60,600,0,1200,6],[240,60,800,20,680,0,1200,-3],1.7),[P('ash',0,'bat','smug',**BAT)],[['cc0:stinger-fanfare-short','richie',.4]],hit='richie'),
 sh('he',DM,mv([0,1900,1300,0,460,-60,1250,-7],[80,1500,1300,0,520,-60,1250,5],1.8),[P('ash',-160,'swing','focus',**BAT),P('ump',250,'cover','worry',flip=1,dz=-60)]+[BB(size=44,trail=1,spin=8,fly=[.1+.4*i,.8+.4*i,[-40,-520],a,120]) for i,a in enumerate(([1000,-1500],[-1100,-1300],[300,-2100],[1200,-700]))],[['crack',.1,.7],['crack',.5,.7],['crack',.9,.7],['crack',1.3,.7]]),
 sh('pitch',DM,mv(c(0,640,0,1250,-24,2),c(0,700,0,950,-10,1),.8),[['pit',{'x':0,'s':1,'pose':[[0,'windup'],[.35,'throw']],'face':'focus'}],BB(size=44,trail=1,spin=9,fly=[.4,.8,[80,-760],[260,-900],0])],[['cc0:'+W,.35,.6]]),
 sh('swing',DM,mv([-300,520,760,0,560,0,1200,-6],[120,480,720,0,560,0,1200,6],.9),[P('ash',-60,[[0,'bat'],['crack','swing']],'yell',**BAT),BB(size=44,trail=1,spin=9,fly=['crack','end',[90,-520],[1300,-1500],60],at='crack')],[['cc0:'+W,0,.6],['crack','crack',1]],hit='crack'),
 sh('foul#2',{'place':'diamond','time':'day'},mv([-500,300,1500,0,1300,-600,1200,-10],[100,900,1300,160,1500,-600,1200,4],.9),[BB(size=110,trail=1,spin=6,fly=[0,'end',[-300,-900],[330,-1900],160])],[['cc0:whoosh-medium-1s',0,.6]]),
 sh('and',DM,mv(c(40,700,0,1250,-22,4),c(0,900,0,640,-6,1),1.9),[rows(pose=[[0,'cheer'],['straight','omg']],face=[[0,'happy'],['straight','shock']]),P('k1',-290,'point','shock',dz=60),P('ali',0,[[0,'wave'],['straight','omg'],['nose','cover']],[[0,'happy'],['straight','shock'],['nose','hurt']],fx=[[0,''],['nose','stars']]),BB(size=62,trail=1,spin=9,fly=['goes','nose',[-900,-1700],[20,-880],20],to='nose')],[['cc0:riser-short-2s',0,.6],['cc0:impact-soft-2','nose',1]],hit='nose'),
])
STR=lambda dz=30,y=-430:['stretcher',{'x':0,'y':y,'s':1,'dz':dz}]
S.append([
 sh(None,DM,mv([300,900,1200,0,620,0,1250,0],[260,880,1150,0,620,0,1250,0],1.1),[P('ash',-160,'cover','shock',fx=0),P('ump',230,'stand','shock',flip=1,dz=-60)],[['cc0:disappear',0,.7]]),
 sh('everybody',DM,mv([-700,760,900,-260,560,-260,1250,4],[700,760,900,260,560,-260,1250,-4],1),[rows(-260,9,**OH)],[['cc0:whoosh-soft',0,.5]]),
 sh('helpers',DM,mv([-600,200,1200,-260,460,0,1250,-6],[320,200,1200,160,460,0,1250,4],1.5),[['doc',{'x':[[0,-900],[1.5,-150]],'s':1,'pose':'run','face':'worry'}],['nur',{'x':[[0,-500],[1.5,340]],'s':1,'pose':'run','face':'worry','dz':-20}],['stretcher',{'x':[[0,-700],[1.5,90]],'y':-480,'s':.62,'dz':30}]],[['cc0:whoosh-long-2s',0,.5],['cc0:alert-soft',.1,.5]]),
 sh('they',DM,mv([-420,300,1300,-60,480,0,1250,-3],[260,360,1250,20,500,0,1250,2],2),[P('doc',-440,'hold','focus',dz=-20),P('nur',440,'hold','focus',flip=1,dz=-20),STR(),P('alin',-60,'lie','tired',y=-490,dz=36,s=.8,fx=0)],[['cc0:drag-item','lift',.6]]),
 sh('okay',DM,mv([0,1500,700,-60,560,0,1200,-6],[-140,1250,560,-180,600,0,1200,4],1.8),[STR(),P('alin',-60,'lie',[[0,'tired'],['safe','happy']],y=-490,dz=36,s=.8,fx=0),P('doc',-470,'hold','happy',dz=-60)],[['cc0:success-chime','safe',.6]],hit='safe'),
])
S.append([
 sh(None,DM,mv(c(0,900,0,900,18,-3),c(0,950,0,520,5,-1),1.4),[P('ump',0,[[0,'stand'],['play','yell']],[[0,'flat'],['play','yell']],fx=0)],[['whistle','play',.6]],hit='play'),
 sh('next',DM,mv([-300,1250,1200,0,620,0,1250,-4],[-160,1000,1100,0,640,0,1250,2],1),[P('ash',0,'bat','worry',fx='sweat',**BAT)],[['cc0:clock-tick',.05,.6],['cc0:clock-tick',.5,.6]]),
 sh('swings',DM,mv([420,80,700,30,620,0,1150,8],[200,70,660,20,640,0,1150,-6],1),[P('ash',0,[[0,'bat'],['swings+.1','swing']],[[0,'focus'],['foul','shock']],**BAT),BB(size=46,trail=1,spin=9,fly=['swings+.18','end',[120,-540],[700,-2100],40],at='swings+.18')],[['crack','swings+.18',1]],hit='foul'),
 sh('it',DM,mv([0,200,1500,0,900,-600,1200,0],[60,500,1500,60,2000,-600,1200,-8],1),[BB(size=80,trail=1,spin=5,fly=[0,'end',[-200,-700],[120,-2300],40])],[['cc0:whoosh-medium-1s',0,.6]]),
 sh('it#2',DM,mv([0,2700,700,0,300,0,1100,10],[40,2100,650,0,420,0,1100,-8],1),[P('doc',-440,'up','shock',dz=-20),P('nur',440,'omg','shock',flip=1,dz=-20,fx=0),STR(),P('alin',-60,'lie','shock',y=-490,dz=36,s=.8,fx=0),BB(size=90,spin=5,dz=300,y=[[0,-1900],[1,-900]],x=100)],[['cc0:faller',0,0]][:0]+[['cc0:downlifter-2s',0,.6]]),
 sh('oh',DM,mv(c(0,930,0,560,-10,2),c(0,960,0,390,-3,0),1),[P('ash',0,'omg','shock',fx='shockline')],[['cc0:question',.02,.5]],hit='no'),
 sh('no#2',DM,mv([-500,200,1100,0,460,0,1250,-6],[300,240,1050,40,480,0,1250,5],1.2),[P('k1',-260,'arms','yell',dz=40),P('k2',20,'omg','yell',dz=60,fx=0),P('ump',330,'eyes','shock',flip=1,dz=-60,fx=0)],[['cc0:error-buzz-soft','no#3',.5],['cc0:error-buzz-soft','no#4',.6]],hit='no#4'),
])
S.append([
 sh(None,DM,mv([-1300,1500,2300,0,640,-700,1250,4],[-300,1250,2000,0,640,-700,1250,-2],1.6),[rows(-500,9,pose='eyes',face='worry'),['crowd',{'x':0,'y':0,'dz':-200,'n':9,'gap':190,**OH}],BB(size=70,spin=4,x=[[0,-300],[1.6,-60]],y=[[0,-1700],[1.6,-1250]],dz=100)],[['cc0:swell-soft-3s',0,.6]]),
 sh('and',DM,mv([-200,1500,1300,-40,560,0,1250,-6],[60,900,1000,0,520,0,1250,3],1.7),[P('doc',-440,'hold','shock',dz=-20),P('nur',440,'hold','shock',flip=1,dz=-20,fx=0),STR(),P('alin',-60,'lie',[[0,'tired'],['finds','shock'],['alice','hurt']],y=-490,dz=36,s=.8,fx=0),BB(size=64,trail=1,spin=8,fly=[0,'alice',[700,-1900],[230,-620],0],to='alice',dz=50),BB(size=54,spin=8,fly=['alice','end',[230,-620],[700,-1100],200],at='alice',dz=50),['burst',{'x':230,'y':-620,'s':.8,'at':'alice','to':'alice+.4','dz':60}]],[['cc0:riser-short-2s',0,.6],['cc0:impact-soft-2','alice',1]],hit='alice'),
 sh('on',DM,mv([300,460,700,-40,520,0,1150,6],[60,520,560,-150,540,0,1150,-3],1),[STR(),P('alin',-60,'lie','angry',y=-490,dz=36,s=.8,fx=0),P('nur',470,'omg','shock',flip=1,dz=-60,fx=0)],[['cc0:stinger-hit-short','stretcher',.6]],hit='stretcher'),
 sh('this',DM,mv([0,1900,900,0,420,0,1250,-8],[0,2500,1000,0,360,0,1250,8],2.2),[P('doc',-440,'cover','worry',dz=-20,fx=0),P('nur',440,'eyes','worry',flip=1,dz=-20,fx=0),STR(),P('alin',-60,'lie','hurt',y=-490,dz=36,s=.8,fx='stars')],[['cc0:error-4','breaks',.6],['cc0:stinger-serious-low','leg',.5]],hit='breaks'),
])
BED=[['bed',{'x':0,'y':0,'s':1}],P('alib',60,'sit','angry',y=-190,s=.86,fx=0)]
S.append([
 sh(None,HO,mv(c(60,620,0,1350,-14,4),c(-40,680,0,1050,-4,3),2),[['door',{'x':-330,'y':0,'dz':-120,'open':.2,'in':'#FFE7A8'}],P('ashc',-330,[[0,'stand'],['visits','hold']],'shy',dz=-60),['bed',{'x':250,'y':0,'s':.9}],P('alib',300,'sit',[[0,'tired'],['visits','angry']],y=-170,s=.82,flip=1,fx=0)],[['cc0:impact-wood-light',.1,.7]],hit='visits'),
 sh('and',HO,mv(c(0,930,0,620,-12,2),c(0,950,0,430,-3,0),1.4),[P('alib',0,'cross',[[0,'angry'],['somehow','smug']],fx=0)],[['cc0:clock-tick',.05,.7],['cc0:clock-tick',.55,.7]],hit='somehow'),
 sh('they',HO,mv([-420,560,1150,-40,620,0,1250,-4],[160,620,1000,0,640,0,1250,3],1.5),[P('ashc',-230,[[0,'wave'],['friends','cheer']],'happy'),['bed',{'x':260,'y':0,'s':.8,'dz':-30}],P('alib',270,'sit','happy',y=-160,s=.86,flip=1)],[['cc0:success-1','friends',.7]],hit='friends'),
 sh('and#2',LK,mv([-420,110,1050,-40,620,0,1200,-5],[160,90,950,0,700,0,1200,3],2.6),[P('p1',-330,'hips','happy',s=1.1,dz=-80),P('ash',0,'wave','happy',s=1.1,dz=-100),P('p2',330,'hips','happy',flip=1,s=1.1,dz=-80),P('k1',-160,'cheer','happy',dz=60),P('k2',170,'hold','happy',flip=1,dz=60,hold=['ball',{'kind':'baseball','size':44},'F'])],[['crowd','team',.5],['cc0:success-bell','whole',.5]],hit='whole'),
])
S.append([
 sh(None,HO,mv([300,560,1000,20,480,0,1250,4],[60,460,820,-40,480,0,1250,-2],1.9),[P('k1',-210,[[0,'think'],['says','stand']],'flat',s=.74,dz=60),['bed',{'x':270,'y':0,'s':.8,'dz':-30}],P('alib',280,'sit','happy',y=-160,s=.86,flip=1)],[['cc0:swell-soft-3s',0,.4]]),
 sh('grandma',HO,mv(c(0,640,0,760,-14,-4),c(0,660,0,520,-6,-3),2),[P('k1',0,[[0,'stand'],['think','shrug']],[[0,'shy'],['think','happy']],s=.76)],[['cc0:pop-1','grandma',.6]],hit='grandma'),
 sh('go',HO,mv(c(0,640,0,560,10,-3),c(0,660,0,700,4,-3),1.7),[P('k1',0,[[0,'stand'],['eagles','hold']],'happy',s=.76,hold=['ball',{'kind':'football','size':50,'at':'eagles'},'F'])],[['cc0:pop-2','eagles',.7]],hit='eagles'),
 sh('and#2',HO,mv(c(0,920,0,760,-10,2),c(0,950,0,390,-2,0),1.7),[P('alib',0,'stand',[[0,'happy'],['hit','shock']],fx=[[0,''],['face','shockline']])],[['cc0:clock-tick',.05,.6],['cc0:disappear','hit',.5]],hit='face'),
 sh('with',HO,mv([200,520,1000,0,560,0,1250,3],[60,500,900,0,560,0,1250,-2],1.2),[P('k1',-190,'throw','happy',s=.76,dz=40),P('k2',210,'cheer','happy',flip=1,s=.76,dz=20),BB(kind='football',size=60,spin=7,trail=1,dz=200,fly=[.15,'end',[-100,-640],[60,-900],160])],[['cc0:'+W,.15,.7],['cc0:stinger-pizzicato-short','football',.8]],hit='football'),
])
o=json.load(open(R+F['ni-ashburn-s2']+'1.json')); cast=o['cast']; ali=cast['ali']
cast.update({'ali':{**ali,'long':0,'hat':'bun'},'alin':{**ali,'hat':'bun','marks':'nose'},'alib':{**ali,'c1':'#DDE8F4','hat':'bun','marks':'plaster'},'ump':'umpire','pit':{'base':'bb-grey','num':'27','skin':0,'hairc':0},'nur':{'base':'woman','c1':'#F4F6FB','leg':'#F4F6FB','hairc':1},'p1':{'base':'bb-white','num':'36','hatc':'#C8262E','cuff':'#C8262E','skin':0,'hairc':1},'p2':{'base':'bb-white','num':'14','hatc':'#C8262E','cuff':'#C8262E','skin':3,'hairc':1}})
D={'mood':'vintage','cast':cast,'draw':{'nohook':1},'thumbnail':o['thumbnail']}
if __name__=='__main__': print(save('ni-ashburn-s2',S,**D),sum(map(len,S)),'shots')
