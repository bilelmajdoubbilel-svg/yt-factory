from common import *
GAR={'place':'room','wall':'#8A7A66','floor':'#4A4038','window':-420,'time':'day'}
TB=lambda x=0,w=520,**k:['table',{'x':x,'y':0,'w':w,'h':300,'dz':-10,**k}]
SE=lambda x,y=-300,s=1.2,q='SEARCH',c1='#F4F6FB',c2='#DCE8F8',**k:['group',{'x':x,'y':y,'s':s,'items':[['monitor',{'x':0,'y':0,'show':'off','cols':[c1,c2]}],['sign',{'x':0,'y':-190,'s':q,'px':62,'post':0,'w':330}],['ball',{'x':-90,'y':-340,'size':20,'kind':'soccer'}] if 0 else ['text',{'s':'? ? ?','x':0,'y':-318,'px':70,'col':'hi'}]],**k}]
S=[]
S.append([
 sh(None,OFF,mv([-300,420,1550,0,520,0,1250,-6],[10,460,1230,10,560,0,1250,2],1.4),[P('gb',-270,[[0,'hold'],['buy','cheer']],[[0,'smug'],['buy','happy']],dz=90,hold=['moneybag',{'s':.5},'F']),P('la',90,'wave','happy',dz=-150),P('se',370,'wave','happy',flip=1,dz=-150),TB(210,430,dz=30),SE(210,-300,.86,dz=40),['sign',{'x':210,'y':-50,'s':'FOR SALE','px':80,'post':0,'dz':90,'tc':'bad'}]],[['cc0:stinger-intro-bells',.05,.6],['cc0:pop-2','google',.6]],hit='google'),
 sh('all',OFF,mv([360,300,1250,0,620,0,1250,4],[60,300,1000,0,640,0,1250,-2],2.4),[P('gb',0,[[0,'hips'],['million','think']],[[0,'smug'],['million','happy']]),N([[0,1000000],['million',750000]],'$#',170,'cap')],[['cc0:cash-register-cha-ching','million',.7]],hit='million'),
 sh('and',OFF,mv(c(40,930,0,900,16,2),c(0,960,0,420,0,0),1.8),[P('gb',0,[[0,'stand'],['no','cross']],[[0,'flat'],['no','smug']]),TX('NO.','no',330,'bad')],[['cc0:error-buzz-soft','no',.8]],hit='no'),
])
S.append([
 sh(None,DK,mv(c(0,640,0,1300,0,0,1450,8),c(0,640,0,1000,0,0,1450,-2),1),[RAY,SE(0,-260,1.7,'1999')],[['cc0:switch-1',.05,.8]],hit='1999'),
 sh('george',OFF,mv([-360,300,1250,0,640,0,1250,-4],[-40,300,980,0,680,0,1250,2],1.6),[P('gb',0,[[0,'wave'],['excite','up']],[[0,'smug'],['excite','yell']]),['server',{'x':-360,'y':0,'h':760,'dz':-120}],['server',{'x':360,'y':0,'h':760,'dz':-120}]],[['cc0:bell-ding','bell',.6],['cc0:success-1','excite',.6]],hit='excite'),
 sh('one',DK,mv(c(0,420,0,1500,-26,8),c(0,420,0,1050,16,-2),1.6),[RAY,['globe',{'x':0,'y':-420,'s':1.7}],['gb',{'x':0,'y':-740,'s':.55,'pose':'arms','face':'yell','dz':40}]],[['cc0:whoosh-long-2s',.05,.7]],hit='world'),
 sh('it',ST,mv([-420,380,1500,0,520,0,1250,4],[0,380,1250,0,540,0,1250,-2],2.6),[['store',{'x':0,'y':0,'s':1.05,'dz':-260,'label':'BURRITOS','col':'#C2521A'}]]+[P(n,x,p,'happy',dz=z,s=.86,flip=int(x>0)) for n,x,p,z in (('f1',-400,'wave',0),('f2',-240,'hold',70),('f3',-80,'cheer',20),('f4',90,'hold',70),('f5',250,'cheer',20),('f6',410,'wave',0))]+[['taco',{'x':0,'y':-560,'s':1.3,'at':'burrito','pop':1,'dz':120}]],[['cc0:pop-1','six',.6],['cc0:pop-2','burrito',.8]],hit='burrito'),
])
S.append([
 sh(None,GAR,mv([-420,420,1450,0,520,0,1250,-4],[60,420,1150,0,540,0,1250,2],2.6),[P('la',-270,[[0,'eyes'],['larry','wave']],[[0,'focus'],['larry','happy']],dz=-40),P('se',270,[[0,'eyes'],['sergey','wave']],[[0,'focus'],['sergey','happy']],flip=1,dz=-40),TB(0,460,dz=30),SE(0,-300,1.05,dz=30)],[['cc0:keyboard-typing-1s',.05,.7],['cc0:bell-ding','larry',.5],['cc0:bell-ding','sergey',.5]],hit='sergey'),
 sh('their',GAR,mv([0,1100,1500,0,440,0,1250,4],[0,620,1300,0,520,0,1250,-2],1.8),[P('la',-330,'stand','happy',dz=-20),P('se',-110,'stand','happy',dz=20),P('e3',110,'stand','flat',dz=-20),P('e4',330,'stand','tired',dz=20,flip=1,at='or',pop=1),N([[0,1],['three',3],['four',4]],'#',300,'cap')],[['cc0:pop-1','three',.7],['cc0:pop-2','four',.7]],hit='four'),
 sh('and#3',DK,mv(c(0,420,0,1400,14,6),c(0,440,0,950,-2,0),1.4),[RAY,['moneybag',{'x':0,'y':0,'s':2.1}],N([[0,0],['million',1000000]],'$#',170,'good')],[['cc0:coins-handful-1',.1,.6],['cc0:cash-register-cha-ching','million',.7]],hit='million'),
 sh('he',OFF,mv(c(-30,930,0,700,-10,0),c(0,960,0,390,0,0),1),[P('gb',0,[[0,'stand'],['no','cross']],[[0,'flat'],['no','yell']])],[['boom','no',.7]],hit='no'),
])
S.append([
 sh(None,OFF,mv([360,300,1250,0,620,0,1250,4],[40,300,1050,0,640,0,1250,-2],2.6),[P('iv',0,[[0,'stand'],['down','push'],['seven','up']],[[0,'smug'],['seven','yell']]),N([[0,1000000],['down',1000000],['fifty',750000]],'$#',170,'cap')],[['cc0:downlifter-2s','down',.6],['cc0:cash-register-cha-ching','thousand',.7]],hit='thousand'),
 sh('and',OFF,mv(c(40,920,0,900,16,2),c(0,960,0,380,0,0),2),[P('gb',0,[[0,'think'],['still','cross']],[[0,'focus'],['no','angry']]),TX('STILL NO!','no',190,'bad')],[['cc0:question','bell',.5],['cc0:error-buzz-soft','no',.8]],hit='no'),
])
S.append([
 sh(None,OFN,mv([-280,300,1160,0,640,0,1250,-4],[-40,300,960,0,680,0,1250,2],.9),[P('iv',0,'shrug',[[0,'worry'],['why','shock']],fx=[[0,'question'],['why','question']] if 0 else [[0,None],['why','sweat']])],[['cc0:question','why',.8]],hit='why'),
 sh('they',DK,mv([-520,620,1500,-60,560,0,1250,-4],[320,620,1400,60,560,0,1250,3],2.4),[RAY,SE(-330,-200,1.25,'SEARCH','#F6D9D6','#E8A9A2'),SE(330,-200,1.25,'SEARCH','#DDEBFB','#A9CBF2'),['calendar',{'x':0,'y':-1010,'s':.7,'big':[[0,1]] and 7,'top':'WEEKS' if 0 else 'DAYS','at':'weeks','pop':1}] if 0 else ['clock',{'x':0,'y':-1010,'s':1.1}]],[['cc0:keyboard-typing-1s',.1,.7],['cc0:clock-tick','weeks',.7]],hit='weeks'),
 sh('side',OFF,mv([0,560,1350,0,600,0,1250,3],[0,560,1050,0,620,0,1250,-1],1),[P('gb',0,'eyes','focus',dz=-120),SE(-300,-120,1.05,'SEARCH','#F6D9D6','#E8A9A2',dz=80),SE(300,-120,1.05,'SEARCH','#DDEBFB','#A9CBF2',dz=80)],[['cc0:whoosh-short',.05,.6]],hit='side#2'),
 sh('and',OFF,mv(c(-40,930,0,840,-14,2),c(0,960,0,360,0,0),2.2),[P('gb',0,[[0,'think'],["can't",'shrug']],[[0,'focus'],["can't",'flat']]),B('SAME!',250,-1230,at='difference',pop=1)],[['cc0:pop-1','difference',.7]],hit='difference'),
])
S.append([
 sh(None,OFF,mv([380,300,1250,0,640,0,1250,4],[60,300,1000,0,660,0,1250,-2],1.5),[P('la',-200,[[0,'stand'],['one','point']],[[0,'flat'],['thing','smug']]),P('gb',230,'cross','worry',flip=1)],[['cc0:stinger-serious-low','thing',.5]],hit='thing'),
 sh('rip',DK,mv([-480,500,1400,0,480,0,1250,-6],[60,500,1150,0,520,0,1250,3],2.2),[RAY,['server',{'x':[[0,170],['search',170],['search+.4',760]],'y':[[0,0],['search',0],['search+.4',80]],'r':[[0,0],['rip',0],['rip+.2',-7],['whole',6],['search',0],['search+.4',58]],'h':900}],P('la',-190,[[0,'grab'],['mine','arms']],'yell'),['bolt',{'x':150,'y':-500,'s':1.2,'at':'rip','to':'whole'}],SE(270,-160,1.2,at='mine',pop=1,dz=60)],[['cc0:glitch-soft-1','rip',.9],['cc0:dry-thud','search+.35',1],['cc0:pop-2','mine',.8]],hit='mine'),
 sh('tell',OFN,mv([0,1300,1500,0,460,0,1250,4],[0,760,1300,0,560,0,1250,-2],1.6),[['crowd',{'x':0,'y':0,'dz':-170,'n':11,'pose':'stand','face':'worry'}]]+[P(n,x,'hold','worry',dz=60,flip=int(x>0),hold=['laptop',{'s':.42},'both']) for n,x in (('e3',-290),('e5',10),('e4',300))]+[N([[0,0],['engineers',300]],'#+',220,'cap') if 0 else TX('HUNDREDS!','hundreds',140,'cap')],[['crowd','hundreds',.4]],hit='engineers'),
 sh('that',DK,mv(c(0,360,0,1400,-16,8),c(0,360,0,950,4,2),1.8),[RAY,['can',{'x':0,'y':0,'s':1.5,'open':1,'hits':['trash']}]]+[['laptop',{'x':x,'y':[[0,-1500],[f'work+{i*.18:.2f}',-1500],[f'work+{i*.18+.35:.2f}',-560]],'s':.95,'r':r,'to':f'work+{i*.18+.36:.2f}','dz':-20}] for i,(x,r) in enumerate(((-60,-20),(50,24),(-10,-8),(40,14)))],[['cc0:paper-crumple','work+.3',.8],['cc0:dry-thud','trash',.9]],hit='trash'),
 sh('never',OFF,mv(c(20,940,0,620,8,0),c(0,960,0,340,0,0),.8),[P('gb',0,'yell','scream',fx=[[0,'steam']])],[['boom','never',.8]],hit='never'),
])
S.append([
 sh(None,OFF,mv([-360,300,1250,0,620,0,1250,-4],[-40,300,1020,0,640,0,1250,2],2.4),[P('gb',-230,[[0,'stand'],['ahead','wave']],[[0,'flat'],['ahead','smug']]),['iv',{'x':[[0,230],['buy',230],['yourself+.4',560]],'s':1,'pose':[[0,'stand'],['buy','walk']],'face':[[0,'shock'],['buy','happy']],'hold':['moneybag',{'s':.5},'F']}]],[['cc0:pop-1','ahead',.6],['cc0:coins-handful-2','yourself',.6]],hit='yourself'),
 sh('two',DK,mv(c(0,640,0,1300,0,0,1450,-9),c(0,640,0,950,0,0,1450,2),.9),[RAY,['calendar',{'x':0,'y':-640,'s':1.6,'big':2,'top':'YEARS'}]],[['cc0:page-turn',.05,.8]],hit='years'),
 sh('the#2',SN,mv([360,300,1500,0,600,0,1250,4],[60,300,1200,0,620,0,1250,-1],1.4),[['rain',{}],['store',{'x':0,'y':0,'s':1.15,'dz':-160,'label':'EXCITE' if 0 else 'WEBSITE','closed':1,'dark':1}],['gb',{'x':-300,'y':0,'s':1,'pose':'sad','face':'sad','dz':60}],['stamp',{'x':0,'y':-620,'s':'BANKRUPT','px':150,'at':'bankrupt','dz':40}]],[['cc0:stamp-thud','bankrupt',1]],hit='bankrupt'),
 sh('the#3',DK,mv(c(0,480,0,1350,14,4),c(0,520,0,1120,-2,0),2),[RAY,SE(0,-150,1.45,'SOLD'),N([[0,0],['ten',10]],'$#M',230,'bad')],[['gavel' if 0 else 'cc0:impact-wood-light','sold',.9],['cc0:coins-clink-sequence','million',.5]],hit='ten'),
])
S.append([
 sh(None,DK,mv(c(0,420,0,1700,-24,10),c(0,420,0,1050,10,-2),1.8),[RAY,['globe',{'x':0,'y':-420,'s':1.8}]]+[['moneybag',{'x':x,'y':y,'s':.8,'at':f'worth+{i*.09:.2f}','drop':1,'dz':z}] for i,(x,y,z) in enumerate(((-420,0,80),(420,0,80),(-250,0,190),(250,0,190),(0,0,240)))]+[TX('TRILLIONS!','trillions',158,'good')],[['cc0:stinger-win-brass','trillions',.7]],hit='trillions'),
 sh('so',CA,mv([-380,300,1300,0,640,0,1250,-4],[20,300,1080,0,660,0,1250,2],1.7),[P('rp',-220,'point','smug',hold=['mic',{'s':.34},'F']),P('go',220,[[0,'stand'],['regret','omg']],[[0,'flat'],['regret','shock']],flip=1)],[['cc0:question','regret',.7]],hit='regret'),
 sh('and#2',CA,mv(c(-50,920,0,880,-16,2),c(0,950,0,560,0,0),1.9),[P('go',0,[[0,'think'],['back','stand']],[[0,'worry']],fx=[[0,'sweat']])],[['cc0:clock-tick','knew',.6]],hit='then'),
 sh('it#2',CA,mv(c(30,950,0,560,10,0),c(0,965,0,330,0,0),1.6),[P('go',0,[[0,'stand'],['good','up']],[[0,'worry'],['good','smug']],fx=[[0,'sweat']])],[['cc0:stinger-sax-short','good',.8]],hit='decision'),
])
cast=castof('bo-google-s2')
cast.update({'gb':{**cast['gb'],'s':1,'hv':4},'la':{**cast['la'],'s':1,'hv':2},'se':{**cast['se'],'s':1,'hv':5},'iv':{**cast['iv'],'s':1,'hv':3},'go':{**cast['gb'],'s':1,'hv':4,'hairc':5},'e3':{'base':'man','c1':'#3FC1A5','skin':3,'hairc':0,'hv':1,'glasses':1},'e4':{'base':'man','c1':'#E86AA6','skin':0,'hairc':3,'hv':6},'e5':{'base':'woman','c1':'#8E6BFF','skin':4,'hairc':0,'long':2,'hv':0},
 'rp':{'base':'woman','c1':'#D8262E','skin':0,'hairc':1,'long':2,'hv':0},**{f'f{i}':{'base':b,'c1':c1,'skin':sk,'hairc':h,'hv':v,**({'long':2} if b=='woman' else {})} for i,(b,c1,sk,h,v) in enumerate((('man','#2F6FD0',0,1,2),('man','#E0A92E',1,0,5),('woman','#C2186B',0,2,0),('man','#3FA05A',3,0,3),('man','#8E6BFF',0,3,6),('man','#FF8A3A',2,0,1)),1)}})
done('bo-google-s2',S,cast,'drive')
