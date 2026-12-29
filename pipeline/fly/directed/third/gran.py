from lib import *
RN={'place':'room','wall':'#3A3E6E','floor':'#1E2236','window':-380,'time':'night'}; RD={'place':'room','wall':'#C98E4A','floor':'#6B3A24','window':-300,'time':'day'}; TR={'place':'track','time':'day'}; TN={'place':'track','time':'night'}; DK={'place':'dark'}; DE={'place':'desert','time':'dusk'}; HO={'place':'hall'}; ST={'place':'street','time':'day'}; CA={'place':'carpet','time':'night'}
P=lambda n,x,pose,face,**k:[n,{'x':x,'s':1,'pose':pose,'face':face,**k}]
B=lambda s,x,y,**k:['bubble',{'px':92,'s':s,'x':x,'y':y,**k}]
N=lambda v,fmt='#',px=170,c='bad',y=300,**k:['num',{'v':v,'fmt':fmt,'ui':1,'x':540,'y':y,'px':px,'col':c,**k}]
TX=lambda s,at,px=250,col='cap',y=330,**k:['text',{'s':s,'ui':1,'x':540,'y':y,'px':px,'col':col,'pop':1,'at':at,**k}]
PAD={'hold':['gamepad',{'s':.4,'buzz':1},'both']}
CAR=lambda x=0,**k:['woodcar',{'x':x,'y':0,'s':1.05,'drive':1,**k}]
IN=lambda x=0,face='focus',**k:P('ja',x-110,'sit',face,y=-56,s=.98,dz=-20,tweak={'hN':[150,-420],'hF':[190,-440]},**k)
def WC(x=0,face='focus',**k): return [IN(x,face,**k),CAR(x)]
MON=lambda x=330,s=1.0,**k:[['table',{'x':x,'y':0,'w':300,'h':330,'dz':-80}],['monitor',{'x':x,'y':-330,'s':s,'show':'race','dz':-70}]]
RC=lambda x,y=60,s=1.1,col='#D8262E',num='1',**k:['racer',{'x':x,'y':y,'s':s,'col':col,'num':num,**k}]
PR=lambda x,y=40,s=1.2,**k:['proto',{'x':x,'y':y,'s':s,'col':'#D8262E','num':'35',**k}]
S=[]
S.append([
 sh(None,RN,mv([460,520,1650,60,380,0,1250,6],[-60,460,1400,0,400,0,1250,-3],1.8),MON(420)+WC(0),[['cc0:impact-wood-light','wood',.9]],hit='wood'),
 sh('it',RN,mv([0,1300,1350,0,300,0,1250,-5],[0,760,1500,0,360,0,1250,2],1.2),MON(420)+WC(0),[['cc0:pop-1','bedroom',.5]],hit='bedroom'),
 sh('and',RN,mv(c(-60,560,0,980,24,2),c(-100,600,0,520,6,-2),2.2),WC(0,[[0,'focus'],['real','yell']]),[['cc0:riser-short-2s','about',.5],['boom','driver',.5]],hit='real'),
])
S.append([
 sh(None,TR,mv([-420,260,1400,-40,420,0,1250,-4],[120,260,1150,0,440,0,1250,2],2),[P('kd',-60,[[0,'stand'],['five','cheer']],[[0,'happy'],['five','yell']],s=.66),RC([[0,-1100],['race',-300],['five',1000]],40,.9,dz=-140)],[['cc0:whoosh-long-2s','race',.7]],hit='five'),
 sh('but',DK,mv(c(0,330,0,1300,0,0,1450,8),c(0,330,0,1050,0,0,1450,-2),1.2),[['rays',{}],RC(0,-60,1.15)]+[['moneybag',{'x':x,'y':y,'s':.9,'at':f'costs+{i*.1:.1f}' if i else 'costs','drop':1,'dz':60}] for i,(x,y) in enumerate(((-300,-40),(0,-40),(300,-40),(-150,-300),(150,-300)))],[['cc0:coins-handful-2','costs',.8]],hit='fortune'),
 sh('so',RD,mv([-300,380,1350,0,560,0,1250,-4],[60,380,1150,0,580,0,1250,2],2.2),[['sofa',{'x':-60,'y':-20,'s':1.15,'col':'#3E8A54'}],P('kd',-90,'sit','yell',y=-160,s=.8,dz=20,**PAD),P('nb',330,'cross',[[0,'flat'],['neighbors','tired']],flip=1,dz=-60),['clock',{'x':240,'y':-1010,'s':.7,'dz':-120}]],[['cc0:bell-ding' if 0 else 'cc0:pop-2','gran',.6]],hit='neighbors'),
 sh('until',ST,mv([300,300,1200,0,560,0,1250,4],[0,300,1000,0,580,0,1250,-2],1.8),[P('nb',-200,[[0,'hold'],['give','grab']],'flat'),P('kd',230,[[0,'stand'],['playstation','cheer']],[[0,'happy'],['playstation','yell']],s=.72,flip=1),['gconsole',{'x':60,'y':-470,'s':.55,'dz':60}]],[['cc0:success-1','playstation',.7]],hit='playstation'),
])
S.append([
 sh(None,{'place':'hall'},mv([-400,320,1250,-40,640,0,1250,-4],[60,320,1050,0,660,0,1250,2],1.5),[['ja',{'x':[[0,-300],[1.4,0]],'s':1,'pose':[[0,'walk'],['racing','up']],'face':'happy','hold':['book',{'s':.45},'F']}]],[['cc0:book-open','college',.7]],hit='racing'),
 sh('and',DK,mv(c(0,640,0,1250,0,0,1450,8),c(0,640,0,880,0,0,1450,-2),1.2),[['rays',{}],['calendar',{'x':0,'y':-640,'s':1.6,'big':[[0,1]] and 3,'top':'WEEKS'}]],[['cc0:page-turn','three',.8]],hit='weeks'),
 sh('too',{'place':'hall'},mv(c(0,900,0,860,14,0),c(0,950,0,480,0,0),1),[['board',{'x':0,'y':-1000,'w':900,'h':340,'v':'x² + y² = ?','dz':-160}],P('ja',0,[[0,'read'],['math','cover']],[[0,'worry'],['math','scream']],fx=[[0,None],['math','sweat']])],[['cc0:error-buzz-soft','math',.7]],hit='math'),
])
S.append([
 sh(None,{'place':'room','wall':'#D9CDB8','floor':'#8A6B4A','window':-420,'time':'day'},mv([360,320,1300,0,620,0,1250,4],[60,320,1080,0,640,0,1250,-2],1.4),[P('ja',-160,[[0,'hold'],['clothes','shrug']],'tired',hold=['shirt',{'s':.4,'c1':'#3FC1A5'},'both']),['table',{'x':250,'y':0,'w':420,'h':300}],['jeans',{'x':250,'y':-300,'s':.5,'dz':20}]],[['cc0:panel-collapse','clothes',.5]],hit='clothes'),
 sh('and',RN,mv([-500,420,1500,-40,360,0,1250,-4],[60,420,1350,0,380,0,1250,2],1.8),MON(420)+WC(0,'happy'),[['cc0:switch-1','night',.6]],hit='car'),
 sh('then',RN,mv([420,520,760,420,520,0,1250,3],[420,520,620,420,500,0,1250,-1],1.5),MON(420,1.15)+[B('WANT TO RACE?',420,-880,at='asks',pop=1,dz=40,px=58)],[['cc0:notification-2','asks',.9]],hit='asks'),
 sh('win',DK,mv(c(0,520,0,1350,-14,6),c(0,520,0,850,4,0),1.4),[['rays',{}],['gchair',{'x':0,'y':0,'s':1.35,'col':'#D8262E'}],['arrow',{'a':[330,-1050],'b':[130,-760],'at':'seat','dz':60}]],[['cc0:stinger-win-brass','seat',.6]],hit='seat'),
])
S.append([
 sh(None,DK,mv([0,1500,1700,0,360,0,1250,-5],[0,1100,1500,0,460,0,1250,2],1.8),[['rays',{}],['crowd',{'x':0,'y':0,'dz':-200,'n':11,'pose':'hold','face':'focus'}],['crowd',{'x':0,'y':0,'dz':40,'n':9,'pose':'arms','face':'yell','seed':3}],N([[0,0],['people',90000]],'#',230,'cap')],[['crowd',.05,.8]],hit='people'),
 sh('he',RN,mv(c(-80,560,0,1000,26,2),c(-110,600,0,620,8,-2),1.4),WC(0,'focus',fx='sweat')+[['clock',{'x':300,'y':-960,'s':.8,'dz':-120}]],[['cc0:clock-tick','five',.8],['cc0:clock-tick','hours',.8]],hit='hours'),
 sh('and',RN,mv([420,560,900,420,520,0,1250,-2],[420,560,620,420,500,0,1250,1],1.1),MON(420,1.15),[['cc0:whoosh-short',.05,.7]],hit='lap'),
 sh('on',RN,mv([0,1100,1200,0,340,0,1250,5],[-40,560,1050,-60,460,0,1250,-2],1.5),MON(420)+WC(0,[[0,'focus'],['last','yell']])+[TX('LAST NIGHT!','last',150,'bad'),['confetti',{'at':'night'}]],[['cc0:success-bell','night',.8]],hit='night'),
])
S.append([
 sh(None,TR,mv([-420,240,1500,-60,400,0,1250,-5],[60,240,1300,0,420,0,1250,2],1.4),[P('jr',-240,[[0,'stand'],['track','omg']],[[0,'happy'],['track','shock']]),RC(230,20,1,dz=60)],[['cc0:stinger-serious-low','real',.5]],hit='track'),
 sh('with',TR,mv([700,160,1100,100,260,0,1250,6],[-500,160,1100,-60,260,0,1250,-4],1.1),[RC([[0,-900],[1.2,600]],40,1.1,'#2F6FD0','7',dz=-120),RC([[0,-700],[1.2,900]],80,1.2,dz=80)],[['cc0:whoosh-long-2s',.02,1]],hit='cars'),
 sh('and',TR,mv([0,260,1500,0,420,0,1250,-3],[0,260,1300,0,420,0,1250,2],1),[RC([[0,-300],['wins',500]],40,1.15),['num',{'v':1,'fmt':'P#','ui':1,'x':540,'y':330,'px':320,'col':'good','at':'wins'}]],[['crowd','wins',.8],['cc0:'+W,'wins',.8]],hit='wins'),
 sh('by',TR,mv([0,400,1200,0,600,0,1250,-3],[0,400,1000,0,640,0,1250,1],1.3),[['podium',{'x':0,'y':0,'s':1.0}] if 0 else P('jr',0,'arms','yell'),TX('+8 SEC','eight',240,'good'),['confetti',{}]],[['cc0:stinger-fanfare-short','eight',.7]],hit='eight'),
])
S.append([
 sh(None,TR,mv([360,320,1250,60,620,0,1250,4],[80,320,1050,20,640,0,1250,-2],2.4),[P('r1',-280,[[0,'stand'],['press','point']],[[0,'smug'],['press','yell']]),P('r2',-20,[[0,'stand'],['joke','cross']],'smug'),P('jr',300,'cross',[[0,'flat'],['start','angry']],flip=1),B('PRESS START!',-140,-1080,at='press',pop=1,dz=60)],[['cc0:key-press','start',.9]],hit='start'),
 sh('half',DE,mv([-700,200,1300,-200,360,0,1250,-4],[500,200,1300,100,360,0,1250,3],2),[PR([[0,-700],[2,500]]),['racer',{'x':[[0,-1400],[2,-300]],'y':20,'s':.9,'col':'#2F6FD0','num':'7','dz':-160}]],[['cc0:whoosh-long-2s',.02,.9]],hit='races'),
 sh('for',DK,mv(c(0,640,0,1250,0,0,1450,8),c(0,640,0,900,0,0,1450,-2),1.4),[['rays',{}],['clock',{'x':0,'y':-700,'s':1.9}],N([[0,0],['hours',24]],'# H',270,'cap')],[['cc0:clock-tick','twenty-four',.8],['cc0:clock-tick','hours',.8]],hit='hours'),
 sh('third',DE,mv([-260,300,1300,0,640,0,1250,-4],[0,300,1080,0,680,0,1250,2],1.3),[P('jr',0,[[0,'stand'],[.25,'lift']],'yell'),['trophy',{'x':20,'y':-860,'s':.7,'at':.25,'pop':1}],['confetti',{}]],[['cc0:stinger-win-brass',.1,.6],['crowd',.1,.5]],hit='class'),
])
S.append([
 sh(None,TN,mv([700,200,1300,200,340,0,1250,5],[-500,200,1300,-120,340,0,1250,-3],2.2),[PR([[0,700],[2.2,-500]],flip=1),['proto',{'x':[[0,1500],[2.2,200]],'y':20,'s':1,'col':'#2F6FD0','num':'8','dz':-160,'flip':1}],['rain',{}]],[['cc0:whoosh-long-2s',.02,.9]],hit='famous'),
 sh('third',TN,mv(c(-30,930,0,840,-14,0),c(0,960,0,500,0,0),1.6),[P('jr',0,[[0,'up'],['again','arms']],[[0,'happy'],['again','yell']]),TX('3RD','third',300)],[['crowd','again',.7]],hit='again'),
 sh('even',CA,mv([-360,300,1350,0,640,0,1250,-4],[60,300,1100,0,680,0,1250,2],2.2),[P('jr',-60,[[0,'wave'],['movie','cross']],'smug'),['clapper',{'x':300,'y':-20,'s':1.1,'s2':0}],['protocam',{}] if 0 else ['camera',{'x':-380,'y':-300,'s':.8}]],[['cc0:stamp-thud','movie',.8]],hit='movie'),
 sh('so',RN,mv([-420,480,1500,-20,360,0,1250,-4],[40,480,1300,0,400,0,1250,2],2),WC(0,[[0,'focus'],['much','smug']])+[P('mu',420,[[0,'hips'],['much','point']],'angry',flip=1,dz=-60)],[['cc0:question','much',.6]],hit='much'),
 sh('press',RN,mv(c(-90,600,0,900,14,0),c(-110,610,0,430,0,0),.9),WC(0,[[0,'smug'],['start','yell']]),[['cc0:key-press','press',1],['boom','start',.6]],hit='start'),
])
for s in S:
    for h in s: h['items']=[[k,{a:b for a,b in v.items() if a!='s2'}] for k,v in h['items']]
o=json.load(open(R+F['bc-gran-s2']+'1.json')); cast=o['cast']
cast.update({'ja':{**cast['ja'],'s':1.0,'hv':2,'top':'hoodie'},'jr':{**cast['jr'],'s':1.0,'hv':2},'kd':{'base':'kid','c1':'#3FC1A5','skin':2,'hairc':0,'hv':2},'nb':{'base':'man','c1':'#E0A92E','skin':0,'hairc':5,'hv':4,'glasses':1,'top':'knit'},'r1':{**cast['r1'],'hv':3},'r2':{**cast['r2'],'hv':1},'mu':{'base':'woman','c1':'#8E6BFF','skin':0,'hairc':3,'long':2,'hv':0}})
cast.pop('f1',None)
D={'mood':'drive','cast':cast,'draw':{'nohook':1}}
if __name__=='__main__': print(save('bc-gran-s2',S,**D),sum(map(len,S)),'shots')
