from lib import *
AR={'place':'arena'}; OFF={'place':'office','wall':'#6B7C94','floor':'#39435A'}; GYM={'place':'room','wall':'#C98A5A','floor':'#8A5A34'}; ST={'place':'street','time':'day'}; DEN={'place':'room','wall':'#D0A060','floor':'#7A4E32','panels':1}
SZ={'kar':1.22,'karl':1.22,'opp':.86,'opp2':.88}
P=lambda n,x,pose,face,**k:[n,{'x':x,'s':SZ.get(n,1),'pose':pose,'face':face,**k}]
hoop=lambda **k:['hoop',k]
B=lambda **k:['ball',{'kind':'hoops','size':54,**k}]
S=[]
S.append([
 sh(None,AR,mv([760,1640,620,510,1080,0,1150,-8],[640,1420,560,500,980,0,1150,5],1.5),[hoop(),P('kar',430,[[0,'up'],['illegal','omg']],[[0,'yell'],['illegal','shock']],y=[[0,-420],['illegal',-330],['illegal+.25',0]]),B(x=590,y=[[0,-1240],['illegal',-1180],['illegal+.2',-700]],spin=5)],[['boom','is',.5],['whistle','illegal',.8]],hit='illegal'),
 sh('for',AR,mv(c(0,560,0,1500,-26,4),c(0,560,0,1250,-10,2),2.4),[P('ref',-280,[[0,'point'],['nobody','cross']],'angry'),B(x=230,y=-330,size=190,spin=0),['bars',{'x':230,'y':0}]],[['cc0:stamp-thud',.05,.7],['whistle','nobody',.5]],hit='nobody'),
 sh('and',AR,mv(c(0,900,0,900,18,4),c(0,960,0,520,4,1),1.8),[P('kar',0,[[0,'stand'],['one','shrug']],[[0,'flat'],['one','shy']])],[['cc0:whoosh-reverse-1s',0,.5],['cc0:question','one',.5]],hit='one'),
])
S.append([
 sh(None,AR,mv([260,120,1050,-40,560,0,1150,4],[120,60,900,0,860,0,1150,-3],2),[P('kar',70,'hips','smug',s=1.35),P('opp',-300,[[0,'stand'],['seven','omg']],[[0,'flat'],['seven','shock']],s=.72)],[['cc0:swell-soft-3s',0,.4],['cc0:pop-1','seven',.5]],hit='seven'),
 sh('his',AR,mv([1500,900,1500,250,620,0,1250,3],[1000,760,1300,300,640,0,1250,-2],1.8),[hoop(swish='games'),P('kar',-120,[[0,'shoot']],'focus'),P('opp2',200,'up','yell',flip=1,dz=-40),B(trail=1,spin=6,fly=['team','games',[-60,-1250],[610,-1100],260])],[['cc0:'+W,'team',.5]]),
 sh('and',AR,mv([0,2200,1100,0,350,-60,1250,-8],[80,1900,1000,0,420,-60,1250,6],1.8),[P('kar',0,'arms','yell'),P('opp',-430,'lie','hurt',dz=160,fx=0),P('opp2',470,'sad','sad',flip=1,dz=-60),['confetti',{'at':'thirty'}]],[['crowd',0,.6],['cc0:stinger-win-brass','thirty',.4]],hit='thirty'),
])
bosses=lambda f,p:[P('boss',-350,p,f,dz=-60),P('boss2',0,p,f,dz=-80),P('boss3',350,p,f,dz=-60,flip=1),['table',{'x':0,'y':0,'w':1100,'h':300,'dz':110}]]
S.append([
 sh(None,OFF,mv([280,1250,1000,0,540,0,1250,5],[160,980,1150,0,600,0,1250,-2],2.4),bosses('worry','think'),[['cc0:downlifter-2s',0,.4],['cc0:clock-tick','after',.6]]),
 sh('and',OFF,mv(c(-20,760,0,1150,-14,6),c(0,760,0,1000,-6,4),1.7),[P('boss',-210,[[0,'read'],['rule','point']],[[0,'smug'],['rule','angry']]),['paper',{'x':210,'y':-640,'w':480,'h':480,'top':'NEW RULE','head':[[0,'...'],['no','NO|DUNKS']] and 'NO|DUNKS','px':116,'rows':1,'at':'rule','pop':1}]],[['cc0:pencil-write',0,.5],['cc0:paper-handle-1','rule',.6]]),
 sh('no',OFF,mv(c(0,900,0,760,-14,-6),c(0,950,0,430,-4,-2),1),[P('boss2',0,'yell','yell',fx='red+steam')],[['cc0:stamp-thud',.02,.9]],hit='dunks'),
 sh('for',ST,mv([-300,260,900,30,420,0,1250,-3],[-160,300,760,20,430,0,1250,2],1.3),[P('kid',0,'hold','sad',s=.8,hold=['ball',{'kind':'hoops','size':54},'F'],fx='gloom')],[['cc0:error-4',.05,.4]]),
])
S.append([
 sh(None,AR,mv([-700,500,1500,120,700,0,1250,-4],[-300,760,1300,200,760,0,1250,2],1.6),[hoop(broken='dangerous'),P('boss',60,[[0,'point'],['dangerous','cover']],[[0,'worry'],['dangerous','shock']])],[['cc0:glitch-soft-1','dangerous',.6],['cc0:impact-soft-3','dangerous',.6]],hit='dangerous'),
 sh('they#2',AR,mv([1300,260,1200,340,640,0,1250,5],[1100,300,1100,380,560,0,1250,-4],1.7),[hoop(hit='no'),['opp',{'x':[[0,300],['no',420],['skill',360]],'y':[[0,0],['takes',-260],['no',-240],['skill',0]],'s':1,'pose':[[0,'run'],['takes','up'],['no','omg'],['skill','lie']],'face':[[0,'focus'],['no','shock'],['skill','hurt']]}],B(x=560,y=-1180,to='no'),B(spin=9,trail=1,fly=['no','skill',[560,-1180],[-500,-900],300])],[['cc0:whoosh-long-2s',0,.4],['cc0:dry-thud','no',.7],['cc0:impact-soft-1','skill',.8]],hit='skill'),
 sh('but',{'place':'dark'},mv(c(0,640,0,1500,0,0,1450,-14),c(0,640,0,900,0,0,1450,2),1.1),[['rays',{}],['paper',{'x':0,'y':-640,'w':700,'h':760,'top':'SPORTS NEWS','head':'BECAUSE|OF HIM?','px':130,'rows':2,'r':[[0,-40],[.5,-3]]}]],[['cc0:whoosh-medium-1s',0,.5],['cc0:page-turn','newspapers',.6]]),
 sh('they#3',DEN,mv(c(0,820,0,900,24,8),c(0,880,0,620,8,4),1.9),[P('kar',0,'read',[[0,'focus'],['him','shock']])],[['cc0:paper-handle-2',.05,.5],['cc0:stinger-pizzicato-short','him',.5]],hit='him'),
])
S.append([
 sh(None,GYM,mv([520,1180,900,-60,720,0,1300,-4],[380,1040,860,-40,760,0,1300,2],2.6),[P('kar',-190,'sad','sad'),P('woo',230,[[0,'stand'],['matter','shrug']],'flat',flip=1,dz=40)],[['cc0:stinger-calm-pad',0,.4]]),
 sh('it#2',GYM,mv(c(0,880,0,900,-24,-6),c(0,950,0,480,-6,-2),2),[P('woo',0,[[0,'think'],['better','point']],[[0,'flat'],['better','smug']])],[['cc0:reverse-cymbal-2s','going',.4],['cc0:bell-ding','better',.5]],hit='better'),
 sh('better#2',GYM,mv(c(0,930,0,760,16,2),c(0,960,0,400,4,0),.8),[P('kar',0,'omg','shock',fx='shockline')],[['cc0:question',.02,.6]],hit='better#2'),
 sh('they',AR,mv([-600,180,1300,-40,460,0,1250,-5],[500,260,1200,160,460,0,1250,4],1.6),[['boss',{'x':[[0,-420],['shot',520]],'s':1,'pose':'run','face':'smug','hold':['ball',{'kind':'hoops','size':54},'F']}],P('kar',-420,'grab','yell',dz=-240)],[['cc0:whoosh-long-2s',0,.6],['cc0:disappear','shot',.5]]),
])
S.append([
 sh(None,AR,mv(c(0,900,0,1000,-30,6),c(0,950,0,470,-10,0),1.3),[P('kar',0,[[0,'stand'],['another','hips']],[[0,'flat'],['another','smug']])],[['cc0:shimmer',0,0]][:0]+[['cc0:swell-soft-3s',0,.5],['cc0:pop-2','another',.6]],hit='another'),
 sh('he#2',AR,mv([1000,800,700,60,760,0,1300,6],[-500,700,1150,60,760,0,1300,-3],1.1),[P('kar',-60,'hold','focus',hold=['ball',{'kind':'hoops','size':54},'F']),P('opp2',260,'arms','angry',flip=1,dz=-30)],[['cc0:whoosh-long-2s',0,.6],['skate','around',.4]]),
 sh('one#2',AR,mv([-330,90,700,30,900,0,1050,-6],[-200,50,620,40,1150,0,1050,4],1.6),[P('kar',0,'up','focus'),P('opp2',330,'omg','shock',flip=1,dz=-80),B(x=95,y=[[0,-1150],['there',-1400]],spin=3)],[['cc0:riser-short-2s',0,.5]]),
 sh('and',AR,mv([-500,2100,1100,120,1150,0,1200,-10],[1100,1700,1000,420,1000,0,1200,6],1.9),[hoop(swish='sky'),P('kar',-160,'follow','smug'),P('opp2',130,'up','shock',flip=1),B(size=60,trail=1,spin=5,fly=[0,'sky',[-120,-1350],[612,-1110],420])],[['cc0:faller',0,0]][:0]+[['cc0:downlifter-2s',0,.4],['cc0:'+W,'sky',.6]]),
 sh('the#3',AR,mv([700,330,1050,400,900,0,1250,-7],[480,260,900,400,900,0,1250,4],1.1),[hoop(swish='skyhook'),P('kar',210,'arms','yell',dz=40)],[['crowd',.02,.9],['cc0:stinger-win-brass',.02,.5]],hit='skyhook'),
])
S.append([
 sh(None,AR,mv([-900,500,1300,60,820,0,1250,5],[-500,300,1300,60,900,0,1250,-3],1.2),[P('kar',-190,'up','smug',y=-120),P('opp',130,'up','yell',flip=1,y=[[0,0],['luck',-220],['that',0]]),P('opp2',340,'up','angry',flip=1,y=[[0,0],['blocking',-260],['that',0]],dz=60),B(x=-100,y=-1500,spin=4)],[['cc0:'+W,'luck',.5],['cc0:'+W,'blocking',.5]]),
 sh('he',AR,mv(c(0,700,0,1300,-26,-4),c(0,760,0,1050,-14,-4),1.1),[P('kar',-60,'up','happy'),['trophy',{'x':240,'y':0,'s':1.05,'dz':60}],['confetti',{}]],[['cc0:success-bell','wins',.6]],hit='wins'),
 sh('and',AR,mv([0,2000,900,0,420,0,1250,8],[60,1800,900,0,460,0,1250,2],1),[P('kar',0,'arms','yell'),['trophy',{'x':-330,'y':0,'s':.95,'dz':60}],['trophy',{'x':330,'y':0,'s':.95,'dz':60}],['trophy',{'x':0,'y':0,'s':.95,'dz':330,'at':'again','pop':1}],['confetti',{}]],[['cc0:success-bell',.02,.6],['cc0:success-bell','again',.7]],hit='again'),
 sh('then',{'place':'arena','time':'night'},mv(c(0,700,0,1500,30,3),c(0,760,0,1200,12,2),2.6),[P('karl',0,[[0,'shoot'],['more','up'],['than','arms']],'focus'),['num',{'v':[['then',0],['more',9000],['anyone',38387]],'fmt':'# POINTS','y':-1130,'px':150,'col':'good','at':'scores'}]],[['cc0:whoosh-medium-1s',0,.5],['cc0:countdown-beeps-3-2-1',0,0]][:1]+[['crowd','anyone',.7]],hit='anyone'),
 sh('that#2',DEN,mv(c(0,640,0,1150,-16,4),c(0,700,0,880,8,3),2.4),[['kid',{'x':0,'s':.95,'pose':'cheer','face':'happy','to':'stands'}],['fanm',{'x':0,'s':1,'at':'stands','to':'forty','pop':1,'pose':'cross','face':'flat'}],['fano',{'x':0,'s':1,'at':'forty','pop':1,'pose':'shrug','face':'tired'}]],[['cc0:clock-tick',.05,.7],['cc0:clock-tick','stands',.7],['cc0:clock-tick','almost',.7],['cc0:pop-1','stands',.5],['cc0:pop-2','forty',.7]],hit='forty'),
])
S.append([
 sh(None,OFF,mv(c(0,800,0,1000,14,7),c(0,820,0,740,4,3),2.2),[P('bosso',-60,[[0,'think'],['give','hold']],[[0,'tired'],['give','happy']],hold=['ball',{'kind':'hoops','size':60},'F']),['gift',{'x':330,'y':0,'s':.8,'dz':60,'at':'give','to':0}] ][:1],[['cc0:calendar',0,0]][:0]+[['cc0:page-turn',.05,.5],['cc0:appear','give',.5]]),
 sh('too',AR,mv(c(0,930,0,560,-16,2),c(0,950,0,440,-4,0),.8),[P('karl',0,'shrug','smug')],[['cc0:error-buzz-soft',.02,.4]],hit='late'),
 sh('they',AR,mv([-420,1250,760,0,640,0,1250,5],[-160,930,700,0,820,0,1250,-2],2.4),[P('kar',0,[[0,'hold'],['away','sad']],[[0,'happy'],['away','sad']]),B(x=175,y=-560,to='away',at=0)],[['cc0:stinger-serious-low',0,.5],['cc0:riser-short-2s','away',.4]]),
 sh('you',{'place':'arena','time':'night'},mv([-200,120,1200,0,700,0,1300,-4],[-60,110,760,0,860,0,1300,0],1.9),[P('karl',0,[[0,'cross'],['kareem','arms']],[[0,'smug'],['kareem','yell']]),['confetti',{'at':'kareem'}]],[['cc0:reverse-cymbal-2s',0,.5],['boom','kareem',.8],['crowd','kareem',.9]],hit='kareem'),
])
cast=json.load(open(R+F['hb-dunk-s2']+'1.json'))['cast']
cast.update({'karl':{**cast['karl'],'glasses':1,'num':'33'},'boss':{'base':'suit','hairc':5,'c1':'#4A4F66','fat':1,'stache':1},'boss2':{'base':'suit-brown','hairc':0,'glasses':1,'hat':'bald'},'boss3':{'base':'suit','hairc':3,'c1':'#5A3F66'},'bosso':{'base':'suit','hairc':5,'c1':'#4A4F66','fat':1,'stache':1},'woo':{'base':'suit','c1':'#2F4F7A','hairc':5,'glasses':1},'kid':{'base':'kid','c1':'#F2B632','skin':3,'hairc':1},'fanm':{'base':'man','c1':'#F2B632','skin':3,'hairc':1},'fano':{'base':'man2','c1':'#F2B632','skin':3,'hairc':5,'glasses':1,'hat':'tuft'}})
D={'mood':'tension','cast':cast,'draw':{'nohook':1},'thumbnail':{'words':[['DUNKING','white'],['BANNED?!','red']],'colors':['#7A3BD0','#1B0A3C'],'items':json.load(open(R+F['hb-dunk-s2']+'1.json'))['thumbnail']['items']}}
if __name__=='__main__': print(save('hb-dunk-s2',S,**D),sum(map(len,S)),'shots')
