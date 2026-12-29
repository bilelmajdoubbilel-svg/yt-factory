from lib import *
DM={'place':'diamond','time':'day'}; FARM={'place':'farm','time':'morning'}; HO={'place':'street','time':'morning'}; RM={'place':'room','wall':'#8A7A5A','floor':'#5A4030','window':1}; ST={'place':'street','time':'day'}; DK={'place':'dark'}
SZ={'jk':.92,'kid':.66,'babe':1.06}
P=lambda n,x,pose,face,**k:[n,{'x':x,'s':SZ.get(n,1),'pose':pose,'face':face,**k}]
BB=lambda **k:['ball',{'kind':'baseball','size':44,**k}]
BAT={'hold':['bat',{},'F']}
rows=lambda z=-260,n=7,**k:['crowd',{'x':0,'y':0,'dz':z,'n':n,**k}]
S=[]
S.append([
 sh(None,DM,mv([-420,700,1150,0,620,0,1250,-7],[-60,560,980,20,640,0,1250,3],2.6),[P('babe',0,[[0,'stand'],['threw','down'],['ground','cross']],[[0,'angry'],['threw','yell']],fx='red+steam'),['bat',{'x':[[0,90],['threw',90],['ground',330]],'y':[[0,-620],['threw',-700],['ground',-30]],'r':[[0,20],['threw',60],['ground',455]],'s':1.1,'dz':60}]],[['cc0:'+W,'threw',.8],['cc0:impact-wood-light','ground',1]],hit='ground'),
 sh('because',DM,mv(c(0,640,0,1300,-20,4),c(0,760,0,820,-6,1),1.2),[P('jk',0,'hips','smug')],[['cc0:stinger-pizzicato-short',.05,.6]],hit='her'),
 sh("she's",DM,mv(c(0,900,0,700,12,0),c(0,920,0,440,3,0),1.3),[P('jk',0,[[0,'stand'],['seventeen','wave']],[[0,'smug'],['seventeen','happy']])],[['cc0:pop-2','seventeen',.7]],hit='seventeen'),
])
S.append([
 sh(None,FARM,mv([-900,420,1700,-100,360,0,1250,4],[500,360,1500,120,380,0,1250,-2],1.8),[['bus',{'x':[[0,-700],[1.8,260]],'y':0,'s':1.2}],['smoke',{'x':[[0,-1000],[1.8,-80]],'y':0,'h':180,'w':260,'size':50,'col':'#C9B48E'}]],[['cc0:whoosh-long-2s',.02,.7]]),
 sh('the#2' if 0 else 'yankees',DM,mv([560,110,1200,120,620,0,1250,5],[-260,110,1100,-40,640,0,1250,-3],1.7),[P('babe',-60,'walk','smug',dz=60),P('lou',-380,'walk','smug',**BAT),P('ya',300,'walk','flat',flip=0),P('yb',600,'walk','smug')],[['boom','yankees',.5],['cc0:stinger-fanfare-short',.05,.5]],hit='yankees'),
 sh('to',DM,mv([0,760,1500,0,420,0,1250,-4],[0,620,1300,0,440,0,1250,2],1.1),[P('sm1',-330,'shiver','worry',s=.8),P('sm2',0,'shiver','shock',s=.76,fx=0),P('sm3',330,'eyes','worry',s=.8,flip=1,fx='sweat')],[['cc0:tick-soft',.1,.6]],hit='small'),
 sh('easy',DM,mv(c(0,940,0,800,14,0),c(0,980,0,470,4,0),1.1),[P('babe',0,'wave','smug')],[['cc0:stinger-sax-short','day',.5]],hit='easy'),
])
S.append([
 sh(None,DM,mv([0,300,1100,0,560,0,1250,-4],[0,360,1300,0,540,0,1250,2],1.5),[P('sm1',-250,'stand','smug',dz=60),P('sm3',250,'stand','smug',flip=1,dz=60),P('jk',0,'eyes','shy',dz=-160)],[['cc0:reverse-cymbal-2s',.02,.5]]),
 sh('jackie',DM,mv(c(0,700,0,1250,24,3),c(0,820,0,820,6,0),1.2),[P('jk',0,[[0,'toss'],['mitchell','hips']],'smug'),BB(x=110,y=[[0,-640],[.4,-980],['mitchell',-640]],spin=6,dz=30)],[['cc0:success-1','jackie',.5]],hit='jackie'),
 sh('when',HO,mv([-420,300,1100,-40,460,0,1250,4],[-160,300,1000,0,480,0,1250,-3],2),[P('kid',-240,[[0,'windup'],['showed','throw'],['throw','cheer']],[[0,'focus'],['throw','happy']]),P('nb',230,[[0,'crouch'],['throw','up']],'happy',flip=1),['house',{'x':0,'y':0,'s':1.2,'dz':-420,'lit':1}],BB(trail=1,spin=7,fly=['showed','how',[-160,-420],[180,-420],160])],[['cc0:'+W,'showed',.6],['cc0:dry-thud','how',.6]],hit='throw'),
 sh('and',HO,mv(c(0,900,0,900,-16,-2),c(0,950,0,480,-4,0),1),[P('nb',0,[[0,'hips'],['neighbor#2','hips']],'happy',fx=0)],[['cc0:question','neighbor#2',.4]]),
 sh('a#2',{'place':'diamond','time':'night'},mv([-300,100,1100,0,640,0,1250,-7],[-80,90,860,0,720,0,1250,3],1.5),[P('vance',0,[[0,'windup'],['pitcher','throw']],'yell'),BB(trail=1,spin=9,fly=['pitcher','end',[120,-760],[1200,-900],30],at='pitcher'),['confetti',{'at':'pitcher'}]],[['cc0:stinger-win-brass','star',.5],['cc0:'+W,'pitcher',.8],['crowd','pitcher',.7]],hit='star'),
])
S.append([
 sh(None,DM,mv([-200,1000,900,60,860,0,1250,3],[-120,900,760,60,880,0,1250,-2],1),[P('jk',210,'stand','happy',flip=1,s=.84,dz=-120),P('babe',-150,'point','shock',dz=40)],[['cc0:question','girl',.6]],hit='girl'),
 sh('babe',DM,mv([460,420,1300,20,640,0,1250,5],[160,440,1100,0,660,0,1250,-2],1.7),[P('babe',0,[[0,'stand'],['newspapers','hips']],[[0,'flat'],['newspapers','smug']]),P('r1',-370,'read','focus',dz=80),P('r2',370,'read','focus',flip=1,dz=80),['camera',{'x':-600,'y':-460,'s':.8,'dz':90}]],[['cc0:click-mouse',.3,.6],['cc0:click-mouse',.7,.6],['cc0:pencil-write','newspapers',.5]]),
 sh('women',DK,mv(c(0,640,0,1300,0,0,1450,-12),c(0,640,0,960,0,0,1450,2),2),[['rays',{}],['paper',{'x':0,'y':-640,'w':900,'h':900,'top':'THE MORNING NEWS','head':'NEVER,|SAYS RUTH','px':112,'rows':4}]],[['cc0:page-turn',.05,.7],['cc0:stamp-thud','never',.8]],hit='never'),
 sh('they',DM,mv(c(-60,900,0,880,16,-1),c(-60,960,0,470,4,-1),1.4),[P('babe',0,[[0,'shrug'],['delicate','wave']],'smug')],[['cc0:stinger-sax-short','delicate',.5]],hit='delicate'),
])
PW=lambda a,d:sh(a,DM,mv(c(0,640,0,1150,-22,2),c(0,700,0,880,-10,1),.7),[P('jk',0,[[0,'windup'],[.22,'throw']],'focus'),BB(trail=1,spin=9,fly=[.26,'end',[110,-640],[700,-760],0])],[['cc0:'+W,.22,.7]])
S.append([
 sh(None,DM,mv([-420,90,1100,-40,700,0,1250,6],[-60,80,900,0,780,0,1250,-2],1.3),[P('babe',0,[[0,'walk'],['up','bat']],'smug',**BAT)],[['boom',.1,.5],['boom',.6,.5]],hit='up'),
 PW('pitch',0),
 sh('swing',DM,mv([-320,520,760,0,560,0,1200,-6],[120,480,720,0,560,0,1200,6],1),[P('babe',-60,[[0,'bat'],[.15,'swing'],['miss','follow']],[[0,'yell'],['miss','shock']],**BAT),BB(trail=1,spin=9,fly=[0,.5,[-900,-640],[900,-520],0])],[['cc0:'+W,.15,.9],['cc0:pop-1','miss',.6]],hit='miss'),
 sh('pitch#2',DM,mv(c(0,900,0,820,20,-4),c(0,900,0,620,10,-2),.7),[P('jk',0,[[0,'windup'],[.22,'throw']],'yell'),BB(trail=1,spin=9,fly=[.26,'end',[110,-640],[-600,-700],0])],[['cc0:'+W,.22,.8]]),
 sh('swing#2',DM,mv([300,1300,800,0,520,0,1200,8],[60,1200,780,0,540,0,1200,-6],1.2),[P('babe',-40,[[0,'bat'],[.15,'swing'],['again','grab']],[[0,'yell'],['again','shock']],spin=0,**BAT),BB(trail=1,spin=9,fly=[0,.5,[900,-660],[-900,-520],0])],[['cc0:'+W,.15,.9],['cc0:error-1','again',.6]],hit='again'),
 sh('he#2',DM,mv([-460,300,1100,60,640,0,1250,4],[-200,320,950,60,680,0,1250,-2],1.4),[P('babe',-190,[[0,'stand'],['umpire','yell']],[[0,'shock'],['umpire','angry']]),P('ump',260,'stand','flat',flip=1,dz=-40)],[['cc0:stinger-hit-short','umpire',.5]]),
 sh('check',DM,mv(c(60,930,0,900,-14,0),c(60,960,0,470,-3,0),1.5),[P('ump',0,[[0,'hold'],['ball','think']],[[0,'focus'],['ball','flat']]),BB(size=80,x=170,y=-760,dz=70,spin=1.2),['babe',{'x':-330,'s':1,'pose':'eyes','face':'angry','dz':-80}]],[['cc0:question','ball',.6]],hit='ball'),
])
S.append([
 sh(None,DM,mv(c(0,930,0,640,-10,0),c(0,950,0,380,-2,0),1),[P('jk',0,'stand','focus',fx=0)],[['cc0:swell-soft-3s',0,.6],['cc0:clock-tick',.2,.5]],hit='more'),
 sh('he',DM,mv([-700,560,900,-120,600,0,1250,-3],[-260,560,900,-60,620,0,1250,2],1.4),[P('babe',-40,[[0,'bat'],['swing','bat']],[[0,'focus'],['swing','shock']],**BAT),BB(size=60,trail=1,spin=9,fly=[.05,"doesn't+.7",[-900,-660],[150,-560],0]),P('cat' if 0 else 'ump',330,'crouch','focus',flip=1,dz=-60)],[['cc0:'+W,.05,.8],['cc0:dry-thud',"doesn't+.7",.8]]),
 sh('strike',DM,mv([60,300,1000,0,700,0,1250,-9],[20,260,760,0,760,0,1250,3],1.1),[P('ump',0,[[0,'stand'],['three','up']],'yell',fx=0),['text',{'s':'STRIKE 3!','y':-1190,'px':190,'col':'bad','pop':1,'at':'three'}]],[['whistle',0,0]][:0]+[['boom','three',.9],['crowd','three',.8]],hit='three'),
 sh('babe',DM,mv([-300,160,1100,0,660,0,1250,-6],[60,160,950,0,700,0,1250,5],1.4),[P('babe',-60,[[0,'lift'],['throws','down']],'yell',fx='red+steam'),['bat',{'x':[[0,0],['throws',0],['bat',420]],'y':[[0,-1050],['throws',-1000],['bat',-30]],'r':[[0,80],['throws',90],['bat',450]],'s':1.1,'dz':60}]],[['cc0:'+W,'throws',.9],['cc0:impact-wood-light','bat',1]],hit='throws'),
 sh('and',DM,mv([300,900,1300,-60,440,0,1250,3],[200,1150,1700,60,420,0,1250,-2],1.4),[['babe',{'x':[[0,-120],[1.4,420]],'s':1,'pose':'walk','face':'angry','fx':'steam'}],P('jk',-420,'wave','smug',dz=-100)],[['cc0:downlifter-2s',.05,.6]],hit='away'),
])
S.append([
 sh(None,DM,mv([420,80,1100,20,740,0,1250,-6],[120,70,860,0,820,0,1250,3],1.6),[P('lou',0,[[0,'walk'],['gehrig','bat']],'focus',s=1.08,**BAT)],[['boom','lou',.7],['boom','giant',.7]],hit='gehrig'),
 sh('swing',DM,mv([-320,520,760,0,560,0,1200,-7],[-120,480,720,0,560,0,1200,2],.5),[P('lou',-40,[[0,'bat'],[.1,'swing']],'yell',**BAT),BB(trail=1,spin=9,fly=[0,.4,[-900,-640],[900,-520],0])],[['cc0:'+W,.05,.9]]),
 sh('swing#2',DM,mv([320,520,760,0,560,0,1200,7],[120,480,720,0,560,0,1200,-2],.5),[P('lou',-40,[[0,'bat'],[.1,'swing']],'yell',flip=1,**BAT),BB(trail=1,spin=9,fly=[0,.4,[900,-640],[-900,-520],0])],[['cc0:'+W,.05,.9]]),
 sh('swing#3',DM,mv([0,1350,760,0,520,0,1200,9],[0,1250,700,0,560,0,1200,-4],.8),[P('lou',-40,[[0,'bat'],[.1,'swing'],['out','omg']],[[0,'yell'],['out','shock']],**BAT),BB(trail=1,spin=9,fly=[0,.4,[-900,-640],[900,-520],0])],[['cc0:'+W,.05,.9],['boom','out',.9]],hit='out'),
 sh('two',DM,mv([-300,460,1300,0,520,0,1250,4],[-60,460,1200,0,520,0,1250,-2],1.1),[['stage',{'x':0,'y':0,'w':900,'h':150,'col':'#5A3A22'}],P('babe',-210,'sit','sad',y=-110,fx='gloom'),P('lou',210,'sit','sad',y=-110,flip=1,fx=0)],[['cc0:error-4','legends',.6]],hit='legends'),
 sh('seven',DK,mv(c(0,640,0,1250,0,0,1450,8),c(0,640,0,900,0,0,1450,-2),1),[['rays',{}]]+[BB(size=92,x=x,y=y,at=.06*i,pop=1) for i,(x,y) in enumerate(((-270,-860),(-90,-860),(90,-860),(270,-860),(-180,-600),(0,-600),(180,-600)))],[['cc0:pop-1',.06*i,.6] for i in range(7)],hit='pitches'),
 sh('the',DM,mv([-500,700,1300,0,640,0,1250,-4],[260,640,1150,0,640,0,1250,3],1.8),[rows(-160,8,pose='omg',face='shock'),P('fm',-240,'omg','shock',dz=60),P('fw',30,'arms','yell',dz=90),P('kid',290,'cheer','yell',flip=1,dz=90)],[['crowd',.02,1]],hit='believe'),
])
S.append([
 sh(None,ST,mv([-420,420,1200,0,640,0,1250,4],[-120,420,1050,0,660,0,1250,-2],1.6),[P('fm',-200,[[0,'think'],['show','shrug']],'flat'),P('r1',200,[[0,'cross'],['just','shrug']],'smug',flip=1)],[['cc0:tick-soft','just',.6]],hit='show'),
 sh('so',RM,mv([500,560,1400,0,540,0,1250,-3],[200,520,1150,0,560,0,1250,2],2),[['chair',{'x':-130,'y':0,'s':1.1,'dz':-60}],P('old',-130,'sit','happy',s=.9),P('rep',270,[[0,'stand'],['ask','hold']],'happy',flip=1),['mic',{'x':90,'y':-620,'s':.6,'dz':60,'r':-30,'at':'ask','pop':1}]],[['cc0:book-open',.05,.4],['cc0:pop-1','ask',.5]],hit='lady'),
 sh('did',RM,mv(c(0,900,0,860,18,0),c(0,940,0,520,5,0),1.2),[P('rep',0,[[0,'think'],['win','shrug']],'smug')],[['cc0:question','win',.6]],hit='win'),
 sh('and',RM,mv(c(-20,520,0,950,-16,2),c(-20,500,0,620,-4,0),1.2),[['chair',{'x':0,'y':0,'s':1.1,'dz':-60}],P('old',0,'sit',[[0,'flat'],['says','smug']],s=.9)],[['cc0:swell-soft-3s',.02,.5]]),
 sh('better',DM,mv([-340,120,1100,0,640,0,1250,-6],[-100,110,860,0,700,0,1250,3],1.5),[P('jk',0,[[0,'windup'],['them','throw']],'yell'),BB(trail=1,spin=9,fly=['them','end',[110,-640],[1100,-700],0],at='them')],[['cc0:'+W,'them',.8]],hit='better'),
 sh("couldn't",RM,mv(c(-10,540,0,760,8,0),c(0,470,0,470,1,0),1.3),[['chair',{'x':0,'y':0,'s':1.1,'dz':-60}],P('old',0,'sit','smug',s=.9)],[['cc0:stinger-sax-short','me',.7],['boom','me',.5]],hit='me'),
])
o=json.load(open(R+F['ni-mitchell-s2']+'1.json')); cast=o['cast']; j=cast['jackie']
cast.update({'jk':{**j,'long':2,'hairc':2,'hv':0,'lash':1},'kid':{'base':'kid','c1':'#C9784E','skin':0,'hairc':2,'long':2,'hv':0},'nb':{'base':'man','c1':'#5A6B8A','skin':0,'hairc':2,'hv':0},'vance':{'base':'bb-blue','num':'15','skin':0,'hairc':2},
 'sm1':{'base':'bb-white','num':'4','skin':0,'hairc':1},'sm2':{'base':'bb-white','num':'12','skin':1,'hairc':2},'sm3':{'base':'bb-white','num':'8','skin':0,'hairc':3},'ya':{'base':'bb-grey','num':'7','skin':0,'hairc':1,'hatc':'#1C2F5E'},'yb':{'base':'bb-grey','num':'5','skin':1,'hairc':1,'hatc':'#1C2F5E'},
 'r1':{'base':'suit-brown','hat':'fedora','hatc':'#5A3F2C','skin':0,'hairc':1},'r2':{'base':'suit','hat':'fedora','hatc':'#2B2838','skin':0,'hairc':2,'glasses':1},'fm':{'base':'man','c1':'#6A7A4A','hat':'flat','skin':0,'hairc':1},'fw':{'base':'woman','c1':'#B8242E','hairc':2,'skin':1},
 'old':{'base':'woman','c1':'#7A5A8E','hairc':5,'skin':0,'glasses':1,'hat':'bun'},'rep':{'base':'man','c1':'#3E6E8E','hairc':1,'skin':3,'hv':0}})
D={'mood':'vintage','cast':cast,'draw':{'nohook':1},'thumbnail':o['thumbnail']}
if __name__=='__main__': print(save('ni-mitchell-s2',S,**D),sum(map(len,S)),'shots')
