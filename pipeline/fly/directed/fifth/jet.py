from common import *
RO={'place':'room','wall':'#4E8FA8','floor':'#5A4632','window':-400,'time':'day'}; RN={'place':'room','wall':'#2E4A6E','floor':'#2A2436','window':-400,'time':'night'}; SKY={'place':'plain','cols':['#3FA0E8','#CDEBFA']}; CT={'place':'court'}
JT=lambda x,y,s=1,**k:['jet',{'x':x,'y':y,'s':s,**k}]
CANS=lambda n,x0,dx,y=0,s=.8,**k:[['soda',{'x':x0+i*dx,'y':y,'s':s,**k}] for i in range(n)]
CQ=lambda x,y,s=1,**k:['cheque',{'x':x,'y':y,'s':s,'a':'$700,000','payee':'PAY TO: SODA CO','d':'FOR: 1 JET',**k}]
S=[]
S.append([
 sh(None,DK,mv(c(0,640,0,1500,-14,4,1450,-5),c(0,640,0,1050,0,0,1450,2),1.7),[RAY,CQ(0,-640,1.25),],[['cc0:whoosh-short',.03,.7],['cc0:cash-register-cha-ching','thousand',.7]],hit='thousand'),
 sh('and',ST,mv([-380,260,1700,40,640,0,1250,-5],[60,260,1400,0,720,0,1250,3],2),[P('st',-150,[[0,'point'],['jet','arms']],[[0,'smug'],['jet','yell']],dz=60),JT([[0,-1300],['fighter',-900],['please',160]],[[0,-1250],['please',-1120]],1.25,dz=-60)],[['cc0:sweep-long','fighter',.8]],hit='jet'),
])
S.append([
 sh(None,LVR:={'place':'room','wall':'#8E5A7A','floor':'#4A3040','window':0},mv([-300,520,1300,0,620,0,1250,-4],[0,540,1000,0,640,0,1250,1],1.6),[['tv',{'x':0,'y':-600,'s':.8,'show':'off'}],['table',{'x':0,'y':0,'w':620,'h':250}],['text',{'s':'NEW AD!','x':0,'y':-570,'px':120,'col':'cap','dz':60,'at':'ad','pop':1}]],[['cc0:switch-1',.05,.7]],hit='ad'),
 sh('you',DK,mv(c(-500,300,0,1000,0,3,1450,-4),c(420,300,0,1000,0,3,1450,2),1.9),[RAY]+[['soda',{'x':-800+i*230,'y':0,'s':1.2,'at':f'you+{i*.12:.2f}','drop':1}] for i in range(8)]+[N([['you',0],['points',500]],'# POINTS',150,'cap')],[['cc0:pop-1','you',.6],['cc0:pop-2','pepsi',.6],['cc0:coins-clink-sequence','collect',.6]],hit='points'),
 sh('for',DK,mv(c(0,300,0,1150,0,2,1450,8),c(0,300,0,850,0,0,1450,-2),.6),[RAY,['shirt',{'x':0,'y':-60,'s':1.2,'col':'#2F6FD0'}]],[['cc0:whoosh-short',.02,.8]],hit='t-shirt'),
 sh('for#2',DK,mv(c(0,300,0,1150,0,2,1450,-8),c(0,300,0,850,0,0,1450,2),.6),[RAY,['shirt',{'x':0,'y':-60,'s':1.25,'col':'#5A3218'}],['patch',{'x':0,'y':-330,'w':9,'h':220,'col':'#E8B93A','dz':20}]],[['cc0:whoosh-short',.02,.8]],hit='jacket'),
 sh('and#2',ST,mv([400,260,1700,-20,560,0,1250,5],[-40,260,1300,0,600,0,1250,-2],1.9),[['house',{'x':300,'y':0,'s':1.3,'dz':-300}],JT([[0,-1300],['lands',-120]],[[0,-1100],['lands',-560],['jet',-440]],1.15,dz=-60),['kd',{'x':260,'y':0,'s':.85,'pose':'cheer','face':'yell','at':'jet','pop':1,'dz':70}],TX('SCHOOL','school',170,'cap')],[['cc0:sweep-long','kid',.8],['cc0:dry-thud','jet',.6]],hit='jet'),
 sh('seven',DK,mv(c(0,420,0,1500,10,4),c(0,420,0,1150,-2,0),1.3),[RAY,JT(0,-420,1.2),N([[0,0],['million',7000000]],'#',165,'bad')],[['cc0:stinger-serious-low','million',.6]],hit='million'),
])
S.append([
 sh(None,HO,mv([0,520,1500,0,600,0,1250,-3],[0,520,1200,0,620,0,1250,1],.9),[P('kd',-280,'cheer','happy',s=.8),P('f1',0,'cover','happy'),P('f2',290,'cheer','happy',flip=1)],[['crowd','laughs',.7]],hit='laughs'),
 sh('john',RN,mv(c(-40,920,0,900,-14,2),c(0,950,0,560,0,0),1.7),[P('st',0,[[0,'think'],['math','up']],[[0,'focus'],['math','smug']])],[['cc0:calculator-keys','does',.9]],hit='math'),
 sh("that's",ST,mv([-420,300,1500,0,520,0,1250,-4],[0,560,1900,0,900,0,1250,1],2),[['soda',{'x':(i%7)*150-450,'y':-(i//7)*208,'s':.8,'at':f"that's+{(i//7)*.16:.2f}",'drop':1,'dz':-(i//7)*4}] for i in range(49)]+[P('st',-330,'omg','shock',dz=130,s=.8)]+[N([[0,0],['million',16800000]],'#',150,'cap')],[['cc0:drop-item',"that's",.7],['cc0:drop-item',"that's+.3",.7],['cc0:drop-item',"that's+.6",.7],['cc0:impact-soft-2','cans',.8]],hit='cans'),
 sh('but',RN,mv([320,460,1200,0,640,0,1250,4],[0,480,900,0,660,0,1250,-2],1.8),[P('st',0,[[0,'read'],['buy','eyes']],[[0,'focus'],['buy','shock']],hold=['paper',{'s':.5,'head':'RULES','px':90,'rows':4},'both'])],[['cc0:page-turn','but',.7],['cc0:bell-ding','buy',.9]],hit='points'),
 sh('for',DK,mv(c(0,430,0,1200,-18,3),c(0,430,0,820,2,0),1.2),[RAY,['coin',{'x':0,'y':-430,'s':2.6,'a':'10¢'}]],[['cc0:coin-drop','ten',.9]],hit='cents'),
])
S.append([
 sh(None,DK,mv(c(0,480,0,1500,-20,5),c(0,480,0,1100,6,0),2),[RAY,JT(0,-560,1.15),['sign',{'x':0,'y':-140,'s':'$700,000','px':150,'post':0,'dz':60,'at':'seven','pop':1}]],[['cc0:cash-register-cha-ching','thousand',.7]],hit='thousand'),
 sh('a',DK,mv(c(0,480,0,1200,14,4),c(0,480,0,1000,-2,0),1.4),[RAY,JT(0,-560,1.25),['stamp',{'x':0,'y':-200,'s':'$30,000,000','px':92,'at':'thirty','dz':60}]],[['cc0:stamp-thud','thirty',1]],hit='million'),
 sh('he',OFF,mv([0,1100,1600,0,460,0,1250,-4],[0,560,1300,0,560,0,1250,2],1.5),[P(n,x,[[0,'stand'],['investors','hold']],[[0,'flat'],['investors','smug']],dz=z,s=.92,flip=int(x>0),hold=['moneybag',{'s':.4,'at':'investors'},'F']) for n,x,z in (('i1',-420,-60),('i2',-210,20),('i3',0,60),('i4',210,20),('i5',420,-60))],[['cc0:coins-handful-1','investors',.8]],hit='investors'),
 sh('and',RN,mv([360,440,1250,0,620,0,1250,4],[20,460,960,0,640,0,1250,-2],2.4),[P('st',0,[[0,'phone']],[[0,'smug'],['allowed','shy']])],[['cc0:key-press','even',.6],['cc0:question','own',.7]],hit='own'),
 sh('yes',{'place':'office','time':'day'},mv(c(30,930,0,820,12,0),c(0,955,0,470,0,0),1.4),[P('ge',0,'phone',[[0,'flat'],['without','angry']])],[['cc0:switch-1',.03,.6],['cc0:stinger-serious-low','weapons',.5]],hit='weapons'),
])
S.append([
 sh(None,ST,mv([-360,300,1400,0,560,0,1250,-4],[20,300,1150,0,600,0,1250,2],1.2),[P('st',-100,[[0,'hold'],['sends','throw']],'happy'),['envelope',{'x':[[0,40],['sends',60],['check+.3',900]],'y':[[0,-560],['sends',-640],['check+.3',-980]],'z':1.3,'s':1.3,'dz':40}]],[['cc0:send-whoosh-up','sends',.9]],hit='check'),
 sh('and',ST,mv([360,300,1300,0,620,0,1250,4],[0,300,1050,0,640,0,1250,-2],1.3),[P('st',60,[[0,'eyes'],['back','omg']],[[0,'happy'],['back','shock']]),['envelope',{'x':[[0,1000],['back',-170]],'y':[[0,-1050],['back',-760]],'z':1.3,'s':1.3,'dz':50,'r':[[0,0],['back',-200]]}],TX('RETURN','sends#2' if 0 else 'it',200,'bad')],[['cc0:whoosh-reverse-1s','pepsi',.7],['cc0:stamp-thud','back',.8]],hit='back'),
 sh('it',OFF,mv(c(-20,930,0,760,-10,0),c(0,955,0,440,0,0),1),[P('bs',0,'cheer','happy')],[['cc0:stinger-sax-short','joke',.6]],hit='joke'),
 sh('here',ST,mv([-300,300,1300,0,560,0,1250,-4],[0,300,1050,0,600,0,1250,2],1.6),[P('st',-170,[[0,'stand'],['soda','shrug']],'flat')]+[['soda',{'x':x,'y':y,'s':.85,'at':f'free+{i*.1:.1f}','drop':1,'dz':40}] for i,(x,y) in enumerate(((90,0),(230,0),(370,0),(160,-222),(300,-222),(230,-444)))],[['cc0:drop-item','free',.8],['cc0:drop-item','soda',.8]],hit='soda'),
])
S.append([
 sh(None,OFF,mv([360,320,1250,0,620,0,1250,4],[0,320,1000,0,640,0,1250,-2],1.4),[P('bs',-190,[[0,'stand'],['money','hold']],'smug',hold=['moneybag',{'s':.6},'F']),P('st',210,'cross','flat',flip=1)],[['cc0:coins-handful-2','money',.8]],hit='money'),
 sh('no',OFF,mv(c(20,930,0,820,12,0),c(0,955,0,430,0,0),1.7),[P('st',0,[[0,'cross'],['plane','arms']],[[0,'flat'],['plane','yell']]),TX('A PLANE!','plane',210,'cap')],[['cc0:error-buzz-soft','no',.6],['boom','plane',.7]],hit='plane'),
 sh('so',CT,mv([-420,420,1500,0,640,0,1250,-4],[0,420,1200,0,660,0,1250,2],1.4),[P('st',-260,'cross','angry'),P('bs',260,'cross','angry',flip=1)],[['cc0:impact-wood-light','court',.9]],hit='court'),
 sh('for',DK,mv(c(0,640,0,1300,0,0,1450,-9),c(0,640,0,950,0,0,1450,2),.9),[RAY,['calendar',{'x':0,'y':-640,'s':1.6,'big':3,'top':'YEARS'}]],[['cc0:page-turn',.05,.8]],hit='years'),
])
S.append([
 sh(None,CT,mv([320,420,1350,0,640,0,1250,4],[0,420,1000,0,660,0,1250,-2],2),[P('ju',0,[[0,'think'],['write','read']],[[0,'focus'],['seriously','flat']],hold=['paper',{'s':.5,'head':'VERY SERIOUS','px':64,'rows':4},'both'])],[['cc0:pencil-write','write',.9]],hit='seriously'),
 sh('no',ST,mv([-420,300,1700,0,600,0,1250,-4],[0,300,1400,0,620,0,1250,2],2.8),[['sign',{'x':-250,'y':-420,'s':'NO|JETS','px':120,'post':420,'at':'no','drop':1}],['bike',{'x':60,'y':0,'s':.8}],JT(230,-330,.85,on=0),['patch',{'x':230,'y':-10,'w':330,'h':40,'col':'#F4F6FB'}] if 0 else ['bike',{'x':-90,'y':0,'s':.8,'dz':-60}]],[['cc0:stamp-thud','no',.8],['cc0:question','jet',.6]],hit='jet'),
 sh('he#2' if 0 else 'he',CT,mv(c(-30,900,0,820,-10,0),c(0,935,0,460,0,0),.9),[P('st',0,[[0,'stand'],['loses','sad']],[[0,'shock'],['loses','sad']])],[['cc0:impact-wood-light','loses',1]],hit='loses'),
])
S.append([
 sh(None,OFF,mv([360,320,1250,0,620,0,1250,4],[0,320,1000,0,640,0,1250,-2],1.2),[P('bs',0,[[0,'think'],['changes','up']],[[0,'worry'],['changes','smug']])],[['cc0:bell-ding','changes',.7]],hit='ad'),
 sh('now',DK,mv(c(0,480,0,1550,-16,4),c(0,480,0,1200,2,0),2.6),[RAY,JT(0,-480,1.25),N([['seven',7000000],['hundred',7000000],['million',700000000]],'#',118,'bad',hold=1)],[['cc0:calculator-keys','costs',.6],['cc0:stinger-hit-short','million',.8]],hit='million'),
 sh('and#2',LVR,mv([0,560,1150,0,600,0,1250,2],[0,560,800,0,610,0,1250,0],2),[['tv',{'x':0,'y':-630,'s':.95,'show':'off'}],['table',{'x':0,'y':0,'w':680,'h':250}],JT(0,-640,.62,dz=30)],[['cc0:tick-soft','words',.8]],hit='words'),
 sh('just',DK,mv(c(0,500,0,1000,0,0),c(0,500,0,820,0,0),1.4),[RAY,['text',{'s':'JUST|KIDDING','x':0,'y':-620,'px':190,'col':'cap','at':.03,'pop':1}]],[['cc0:stinger-sax-short',.05,.8]],hit='kidding'),
])
cast=castof('bo-jet-s2')
cast.update({'st':{**cast['st'],'s':1,'hv':3},'bs':{**cast['bs'],'s':1,'hv':4},'ju':{**cast['ju'],'s':1,'hv':6,'glasses':1},'kd':{**cast['kd'],'hv':2},'f1':{'base':'man','c1':'#FF8A3A','skin':3,'hairc':0,'hv':1},'f2':{'base':'woman','c1':'#C2186B','skin':0,'hairc':2,'long':2,'hv':0},'ge':{'base':'suit','c1':'#4A5A3A','tie':'#26232F','hairc':5,'skin':1,'hv':1,'stache':1},
 **{f'i{i}':{'base':'suit','c1':c1,'tie':t,'skin':sk,'hairc':h,'hv':v} for i,(c1,t,sk,h,v) in enumerate((('#26305E','#D8262E',0,1,2),('#5A3A5E','#FFD23A',3,0,1),('#2F5E4A','#F4F6FB',0,3,5),('#6B4326','#E8B93A',1,0,4),('#3A3E4E','#3FC1A5',0,5,6)),1)}})
done('bo-jet-s2',S,cast,'drive')
