from common import *
HA={'place':'chesshall'}; GR={'place':'room','wall':'#4A6E8E','floor':'#3A2E28','window':-400,'time':'day'}
CR=lambda x,w=560,h=300,**k:['fence',{'x':x,'y':0,'w':w,'h':h,'dz':110,**k}]
CM=lambda x,y_,s,kd,col,**k:['chessman',{'x':x,'y':y_,'s':s,'kind':kd,'col':col,**k}]
CK=lambda x,y,s=1,**k:['clock',{'x':x,'y':y,'s':s,**k}]
WH='#F4EBD6'; BL='#3A3F52'
S=[]
S.append([
 sh(None,HA,mv([-400,460,1400,0,520,0,1250,-5],[30,480,1100,20,560,0,1250,2],2.6),[P('of',60,[[0,'sit'],['babysat','cover']],[[0,'flat'],['babysat','sad']],s=.86,y=-40),P('o2',330,[[0,'sit'],['babysat','arms']],[[0,'flat'],['babysat','yell']],s=.86,y=-40,flip=1),CR(200,640),P('mc',-310,[[0,'point'],['babysat','yell']],[[0,'angry'],['babysat','yell']],dz=40),B('WAAAH!',230,-1000,px=120,at='babysat',pop=1)],[['cc0:stinger-pizzicato-short','tells',.6],['cc0:pop-2','babysat',.9]],hit='babysat'),
 sh('every',HA,mv(c(-20,930,0,800,-12,0),c(0,955,0,430,0,0),.8),[P('mc',0,'arms','yell'),TX('EVERY TIME!','single',122,'bad')],[['boom','single',.6]],hit='single'),
])
S.append([
 sh(None,HA,mv([380,420,1700,0,620,0,1250,5],[0,440,1250,0,600,0,1250,-1],2.4),[['wcup' if 0 else 'trophy',{'x':0,'y':-300,'s':1.15}],['table',{'x':0,'y':0,'w':420,'h':300}],CK(-310,-760,1.15,min=[[0,0],['chess',5]]),CK(310,-760,1.15,min=[[0,0],['chess',6]]),TX('BLITZ','blitz',240,'cap')],[['cc0:clock-tick','blitz',.9]],hit='blitz'),
 sh('semifinal',HA,mv([-380,460,1400,0,560,0,1250,-4],[0,480,1100,0,580,0,1250,1],1.7),[P('mc',-300,[[0,'sit'],['carlsen','lean' if 0 else 'think']],'focus',y=-40),P('yu',300,[[0,'sit'],['against','think']],'focus',flip=1,y=-40),['table',{'x':0,'y':0,'w':520,'h':330,'dz':60}],CM(-90,-330,.42,'k',WH,dz=70),CM(90,-330,.42,'k',BL,dz=70)],[['cc0:chess-move' if 0 else 'cc0:pop-1','carlsen',.7],['cc0:pop-1','against',.7]],hit='against'),
 sh('four',DK,mv(c(-200,480,0,1300,-14,3),c(0,480,0,980,0,0),1.1),[RAY]+[['sign',{'x':x,'y':y,'s':'DRAW','px':84,'post':0,'at':f'four#2+{i*.13:.2f}' if i else 'four+.1','pop':1}] for i,(x,y) in enumerate(((-160,-650),(160,-650),(-160,-410),(160,-410)))]+[TX('4 DRAWS!','draws',165,'bad')],[['cc0:stamp-thud','four',.7],['cc0:stamp-thud','four#2',.8],['cc0:stamp-thud','draws',.8]],hit='draws'),
 sh('so',HA,mv(c(0,900,0,1000,12,2),c(0,940,0,560,0,0),1.6),[P('mc',-190,'cross','focus'),P('yu',200,'cross','focus',flip=1)],[['cc0:riser-short-2s','one',.5]],hit='decides'),
 sh('they',DK,mv(c(0,300,0,1500,-10,8,1450,-6),c(0,420,0,1000,0,2,1450,2),1.5),[RAY,['fire',{'x':-300,'y':0,'w':420,'h':560,'v':1}],['fire',{'x':300,'y':0,'w':420,'h':560,'v':1}],CM(0,0,1.35,'k',BL,dz=40),TX('ARMAGEDDON','armageddon',118,'bad')],[['boom','armageddon',.9]],hit='armageddon'),
])
S.append([
 sh(None,DK,mv(c(-260,420,0,1350,-16,3),c(0,460,0,980,0,0),1.7),[RAY,CM(-230,0,1,'k',WH,r=[[0,0],['black',-70]]),CM(190,0,1.25,'k',BL,y=[[0,0],['wins',-60],['wins+.25',0]]),['crown' if 0 else 'text',{'s':'WINS!','x':190,'y':-800,'px':150,'col':'good','at':'wins','pop':1}]],[['cc0:dry-thud','black',.8],['cc0:success-bell','wins',.8]],hit='wins'),
 sh('so',DK,mv(c(240,460,0,1350,14,3),c(0,480,0,1000,0,0),1.2),[RAY,CM(-190,0,.8,'k',WH),CM(190,0,.8,'k',BL),CK(-190,-760,1.1,min=.1),CK(190,-760,[[0,1.1],['less',.6]],min=.1)],[['cc0:downlifter-2s','less',.7]],hit='less'),
 sh('how',HA,mv([0,460,1500,0,600,0,1250,-3],[0,480,1150,0,620,0,1250,1],2.5),[P('mc',-270,[[0,'think'],['write','read']],[[0,'smug'],['write','focus']],hold=['paper',{'s':.34,'rows':0},'F']),P('yu',270,[[0,'think'],['write','read']],[[0,'worry'],['write','focus']],flip=1,hold=['paper',{'s':.34,'rows':0},'F']),['stage',{'x':0,'y':0,'w':36,'h':1060,'col':'#8A5A34','dz':-20}],B('SHHH',0,-1160,px=110,at='secret',pop=1)],[['cc0:pencil-write' if 0 else 'cc0:page-turn','write',.8],['cc0:question','how',.5]],hit='secret'),
 sh('writes',HA,mv(c(20,900,0,850,10,0),c(0,930,0,600,0,0),.8),[P('yu',-190,'hold','worry'),['sign',{'x':90,'y':-620,'s':'2:59','px':112,'post':0,'pop':1,'at':'writes','dz':60}]],[['cc0:pop-1',.05,.8]],hit='2:59'),
 sh('carlsen',HA,mv(c(-20,900,0,850,-10,0),c(0,930,0,600,0,0),.9),[P('mc',200,'up','smug',flip=1),['sign',{'x':-80,'y':-620,'s':'2:28','px':112,'post':0,'pop':1,'at':'2:28','dz':60}]],[['cc0:pop-2','2:28',.9]],hit='2:28'),
 sh('the',HA,mv([-320,480,1200,0,640,0,1250,-4],[0,500,950,0,660,0,1250,1],1.3),[P('mc',-60,[[0,'stand'],['black','cheer']],[[0,'focus'],['black','happy']]),CM([[0,900],['gets',250]],0,1,'k',BL,dz=50)],[['cc0:whoosh-medium-1s','gets',.7],['cc0:dry-thud','black',.8]],hit='black'),
])
S.append([
 sh(None,HA,mv(c(-20,900,0,1000,-14,0),c(0,950,0,460,0,0),1.3),[P('mc',0,[[0,'cross'],['furious','arms']],[[0,'flat'],['furious','angry']],fx=[[0,0],['furious','steam+red']])],[['cc0:stinger-serious-low','furious',.8]],hit='furious'),
 sh('after',DK,mv(c(200,560,0,1350,12,2),c(0,580,0,950,0,0),1.7),[RAY,CK(0,-470,1.75,min=.3),['text',{'s':'+2 SEC','x':0,'y':-900,'px':140,'col':'good','at':'two','pop':1,'dz':60}]],[['cc0:clock-tick','move',.8],['cc0:bell-ding','two',.8],['cc0:bell-ding','seconds',.6]],hit='two'),
 sh('he',HA,mv([300,420,1150,0,640,0,1250,5],[0,440,820,0,680,0,1250,-2],1),[P('mc',-60,[[0,'point'],['insane','omg']],'yell'),B('INSANE!',150,-1150,px=140,at='insane',pop=1),P('of',330,'eyes','worry',flip=1,dz=-120)],[['boom','insane',.7]],hit='insane'),
 sh('that',DK,mv(c(-200,420,0,1300,-10,3),c(0,440,0,1000,0,0),1.4),[RAY,['scales',{'x':0,'y':0,'s':1.2,'tilt':[[0,0],['helps',14]]}],CM(-240,-300,.4,'k',WH,y=[[0,-360],['helps',-420]],dz=40),CM(240,-300,.45,'k',BL,y=[[0,-360],['helps',-300]],dz=40)],[['cc0:downlifter-2s','helps',.6]],hit='too'),
 sh('the',HA,mv(c(20,900,0,950,12,0),c(0,940,0,520,0,0),1.5),[P('of',0,[[0,'stand'],['announced','shrug']],[[0,'flat'],['announced','smug']])],[['cc0:page-turn','official',.6],['cc0:pop-1','announced',.8]],hit='announced'),
])
S.append([
 sh(None,HA,mv([0,1500,500,0,520,0,1250,-6],[0,1100,500,0,520,0,1250,3],2.2),[P('mc',-330,'grab','focus',dz=0) if 0 else ['chessboard',{'x':0,'y':-560,'s':1.35,'pos':{'e1':'K','d1':'Q','f3':'N','e4':'P','d4':'P','g8':'k','d8':'q','f6':'n','e5':'p','c5':'p'},'move':[['plays','c5','d4'],['black','f3','d4'],['41','e5','d4']]}],N([['41',0],['moves',41]],'# MOVES',180,'cap')],[['cc0:pop-1','plays',.8],['cc0:pop-1','black',.8],['cc0:pop-1','41',.8],['cc0:pop-2','moves',.8]],hit='moves'),
 sh('and',HA,mv([-340,420,1300,0,620,0,1250,-4],[0,440,1000,0,680,0,1250,2],2),[P('mc',-170,[[0,'stand'],['wins','cheer']],[[0,'focus'],['wins','yell']]),P('yu',300,[[0,'think'],['wins','sad']],[[0,'worry'],['wins','sad']],flip=1,dz=-80),TX('0:23','23',260,'good')],[['cc0:stinger-energetic-hit','wins',.8],['cc0:clock-tick','23',.8]],hit='wins'),
])
S.append([
 sh(None,GR,mv([340,420,1400,0,620,0,1250,4],[0,440,1100,0,640,0,1250,-1],2.5),[P('te',-310,[[0,'point'],['started','up']],'focus'),['board',{'x':110,'y':-700,'w':520,'h':400,'label':'HIS CLOCK','v':[[0,'---'],['148','148']],'col':'good'}]],[['cc0:calculator-keys','math',.8],['cc0:pop-1','148',.8]],hit='148'),
 sh('and',GR,mv(c(140,600,0,1050,8,0),c(120,600,0,820,0,0),1.5),[['board',{'x':120,'y':-900,'w':500,'h':340,'label':'HIS CLOCK','v':'148','col':'good'}],['board',{'x':120,'y':-520,'w':500,'h':340,'label':'HE USED','v':[[0,'---'],['207','207']],'col':'bad','hang':0,'dz':30}]],[['cc0:pop-2','207',.9]],hit='207'),
 sh('so',HA,mv(c(-20,930,0,800,-10,0),c(0,955,0,470,0,0),1.3),[P('mc',0,[[0,'think'],['hates','eyes']],[[0,'flat'],['hates','shock']])],[['cc0:question','hates',.7]],hit='hates'),
 sh('his',DK,mv(c(0,560,0,1350,0,3,1450,-5),c(0,560,0,850,0,0,1450,2),1.3),[RAY,CK(0,-450,1.75,min=1,hour=12,shake=['zero',26,4]),['text',{'s':'0:00','x':0,'y':-890,'px':190,'col':'bad','at':'zero','pop':1,'dz':60}]],[['ring' if 0 else 'cc0:error-buzz-soft','zero',1]],hit='zero'),
])
S.append([
 sh(None,HA,mv([-380,380,1500,0,600,0,1250,-4],[0,400,1100,0,660,0,1250,1],2.7),[P('mc',0,[[0,'cheer'],['champion','hips']],[[0,'yell'],['champion','smug']],dz=-40),['trophy',{'x':300,'y':0,'s':1.1,'dz':50}],N([['tenth',10]],'x#',300,'cap') if 0 else TX('x10','tenth',300,'cap'),['confetti',{'at':'champion'}]],[['cc0:stinger-win-brass','wins',.8],['crowd','champion',.7]],hit='tenth'),
 sh('and',HO,mv([360,520,1500,0,520,0,1250,4],[0,540,1200,0,540,0,1250,-1],2),[P('of',-330,[[0,'stand'],['rules','point']],'flat'),['board',{'x':-40,'y':-920,'w':440,'h':300,'label':'MEETING','v':'RULES'}]]+[['chair',{'x':x,'y':0,'s':.8,'dz':z}] for x,z in ((100,60),(330,60))]+[P('yu',100,'sit','focus',s=.8,y=-20,dz=70,flip=1)],[['cc0:page-turn','meeting',.7]],hit='rules'),
 sh('he#2',HO,mv(c(100,420,0,1150,16,2),c(0,460,0,780,0,0),1),[['chair',{'x':0,'y':0,'s':1.15}],COB("wasn't"),['sign',{'x':0,'y':-760,'s':'CARLSEN','px':84,'post':0}]],[['cc0:downlifter-2s',"wasn't",.7]],hit="wasn't"),
 sh('so#1' if 0 else 'who',HA,mv([-360,440,1300,0,520,0,1250,-4],[20,460,1000,0,560,0,1250,2],1.5),[P('mc',150,[[0,'sit'],['babysitter','shrug']],[[0,'flat'],['babysitter','shy']],s=.9,y=-40),CR(150,520),P('bb',-290,[[0,'hips'],['babysitter','point']],[[0,'smug'],['babysitter','happy']],dz=40)],[['cc0:stinger-sax-short','babysitter',.9]],hit='babysitter'),
])
cast={'mc':{'base':'suit','c1':'#4A5A7A','tie':'','hairc':2,'skin':0,'hv':4,'s':1},'yu':{'base':'suit','c1':'#26232F','tie':'#D8262E','hairc':0,'skin':1,'hv':1,'glasses':1},
'of':{'base':'suit','c1':'#6B5A3A','tie':'#2F6FD0','hairc':5,'skin':0,'hv':1},'o2':{'base':'suit','c1':'#6B5A3A','tie':'#2F6FD0','hairc':0,'skin':3,'hv':5,'stache':1},
'te':{'base':'man','c1':'#3FC1A5','skin':0,'hairc':1,'hv':2,'glasses':1},'bb':{'base':'woman','c1':'#E86AA6','skin':1,'hairc':1,'long':2,'hv':0,'apron':1}}
done('mr-sitter-s1',S,cast,'vintage')
