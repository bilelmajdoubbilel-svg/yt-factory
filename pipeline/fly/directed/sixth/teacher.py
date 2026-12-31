from common import *
ES={'place':'esport'}; HM={'place':'room','wall':'#8A5A3A','floor':'#5A3A26','window':-380,'time':'day'}; HN={'place':'room','wall':'#3E4A6E','floor':'#2A2E46','window':-380,'time':'night'}
desk=lambda x,show,s=1.05,dz=-60,**k:[['table',{'x':x,'y':0,'w':420,'h':330,'dz':dz-10}],['monitor',{'x':x,'y':-330,'s':s,'show':show,'dz':dz,**k}]]
ST5=[('s4',-420,-90),('s2',-215,-20),('s1',0,40),('s3',215,-20),('s5',420,-90)]
S=[]
S.append([
 sh(None,ES,mv([-420,460,1350,0,600,0,1250,-5],[20,500,1000,0,640,0,1250,2],1.5),[P('te',230,[[0,'cross'],['teacher','omg']],[[0,'smug'],['teacher','scream']],flip=1),P('s1',-200,[[0,'push'],['teacher','arms']],[[0,'focus'],['teacher','yell']],s=.9),['crowd',{'x':0,'y':0,'n':11,'dz':-320}]],[['crack','teacher',.7],['crowd','teacher',.7]],hit='teacher'),
 sh('in',ES,mv([0,900,2200,0,760,0,1250,4],[0,560,1500,0,620,0,1250,-1],1.3),[P(n,x,'cheer','yell',s=.8,dz=z+60) for n,x,z in ST5]+[['crowd',{'x':0,'y':0,'n':13,'dz':-300}],['flap' if 0 else 'confetti',{'at':'world'}]],[['crowd','world',.9]],hit='world'),
 sh('and',DK,mv(c(0,330,0,1450,0,7),c(0,340,0,1130,0,0),1.6),[RAY]+[['moneybag',{'x':x,'y':0,'s':.95,'at':f'eighteen+{i*.12:.2f}','drop':1,'dz':z}] for i,(x,z) in enumerate(((0,60),(-330,0),(330,0),(-170,-120),(170,-120)))]+[N(18000000,'$#',150,'cap')],[['cc0:cash-register-cha-ching','eighteen',.9]],hit='million'),
])
S.append([
 sh(None,HO,mv([360,200,1500,0,760,0,1250,4],[0,200,1200,0,800,0,1250,-1],2.2),[P('te',0,[[0,'cross'],['giant','hips']],'smug',s=1.35),P('m1',-330,'eyes','omg' if 0 else 'shock',s=.6,dz=60),P('m2',330,'eyes','shock',s=.6,dz=60,flip=1),TX('2014','2014',240,'cap')],[['cc0:page-turn',.05,.6],['boom','giant',.6]],hit='giant'),
 sh('and',HM,mv([-380,520,1350,0,460,0,1250,-4],[0,540,1050,0,500,0,1250,1],1.7),[['table',{'x':0,'y':0,'w':820,'h':200,'dz':110}],P('s1',-250,'sit' if 0 else 'hold','happy',s=.72),P('s2',0,'hold','shy',s=.72),P('s3',250,'hold','happy',s=.72)],[['cc0:pop-2','youth',.7]],hit='youth'),
 sh('the',HM,mv([0,1100,1500,0,300,0,1250,3],[0,700,1250,0,420,0,1250,-1],1),[['table',{'x':0,'y':0,'w':820,'h':200,'dz':110}],P('s1',-250,'shrug','flat',s=.72),P('s2',0,'shrug','flat',s=.72),P('s3',250,'shrug','flat',s=.72),['sign',{'x':0,'y':-930,'s':"KIDS' TABLE",'px':110,'post':0,'dz':-60,'at':"kids'",'pop':1}]],[['cc0:stinger-pizzicato-short',"kids'",.7]],hit='table'),
 sh('but',ST,mv([-420,340,1600,0,520,0,1250,-4],[60,340,1300,40,560,0,1250,1],2),[P('s1',[[0,-60],['move',-60],['out',420]],[[0,'stand'],['move','walk']],[[0,'focus'],['move','happy']],hold=['suitcase',{'s':.45},'F']),P('s2',[[0,-330],['move',-330],['out',150]],[[0,'stand'],['move','walk']],'happy',dz=-60),['door',{'x':-390,'y':0,'dz':-200,'open':.9,'in':'#FFE7A8'}],TX('6 MONTHS','six',160,'cap')],[['cc0:slide-1','move',.8]],hit='move'),
])
S.append([
 sh(None,DK,mv(c(0,400,0,1500,-14,5),c(0,420,0,1100,0,0),1.5),[RAY,['trophy',{'x':0,'y':0,'s':1.7}],TX('2015','2015',250,'cap')],[['cc0:stinger-fanfare-short','world',.7]],hit='championship'),
 sh('the#2',HO,mv([360,520,1200,0,640,0,1250,4],[0,540,950,0,680,0,1250,-1],1.3),[P('te',0,[[0,'read'],['invitation','cheer']],[[0,'focus'],['invitation','yell']]),['envelope',{'x':210,'y':-760,'s':1.1,'r':10,'at':'gets','pop':1,'dz':60}]],[['cc0:success-chime','invitation',.8]],hit='invitation'),
 sh('and',HN,mv([-360,480,1250,0,520,0,1250,-4],[0,500,980,0,540,0,1250,1],1.4),[P('s1',0,[[0,'wave'],['nothing','shrug']],[[0,'happy'],['nothing','sad']],s=.92),P('s2',-290,'stand','sad',s=.88,dz=-60),P('s3',290,'stand','sad',s=.88,dz=-60,flip=1),COB('nothing')],[['cc0:error-buzz-soft','nothing',.8]],hit='nothing'),
])
S.append([
 sh(None,ES,mv([420,480,1300,0,560,0,1250,5],[-20,500,1050,0,600,0,1250,-1],1.3),desk(-240,'map',1.1)+[P('s1',130,[[0,'stand'],['qualify','hold']],[[0,'worry'],['qualify','focus']],s=.95)],[['cc0:keyboard-typing-1s','qualify',.8]],hit='qualify'),
 sh('they#2',ES,mv(c(0,560,0,1500,0,5),c(0,600,0,1150,0,0),1.7),[P('s1',0,'arms','yell',s=.92),P('s2',-300,'cheer','yell',s=.88,dz=-60),P('s3',300,'cheer','yell',s=.88,dz=-60,flip=1),TX('6 : 0','all',300,'good')],[['cc0:success-1','win',.6],['cc0:success-2','six#1',.7],['crowd','six#2',.7]],hit='six#2'),
 sh('and',HN,mv(c(0,900,0,950,12,2),c(0,955,0,430,0,0),1.7),[P('s1',0,[[0,'up'] if 0 else [0,'stand'],['ticket','cover']],[[0,'happy'],['still','worry'],['ticket','scream']]),TX('NO TICKET','ticket',160,'bad')],[['cc0:error-buzz-soft','ticket',.9]],hit='ticket'),
])
S.append([
 sh(None,SN,mv([380,420,1500,0,520,0,1250,4],[0,440,1100,0,540,0,1250,-1],1.6),[['door',{'x':140,'y':0,'dz':-60,'open':.25,'in':'#FFE7A8','s':1.1}],P('s1',-220,[[0,'think'],['door','point']],[[0,'worry'],['door','focus']],s=.95),['sign',{'x':140,'y':-1010,'s':'BACK DOOR','px':84,'post':0,'dz':-20}]],[['cc0:switch-1','back',.8]],hit='door'),
 sh('the#2',DK,mv(c(0,640,0,1300,12,3),c(0,640,0,920,0,0),1),[RAY,['paper',{'x':0,'y':-640,'w':700,'h':480,'head':'WILD CARD','px':112,'rows':2}]],[['cc0:page-turn','wild',.8]],hit='card'),
 sh('four',ST,mv([-400,360,1700,0,480,0,1250,-4],[0,380,1450,0,520,0,1250,1],1.4),[['gchair',{'x':-130,'y':0,'s':.9,'col':'#F2C230','dz':60}],['gchair',{'x':130,'y':0,'s':.9,'col':'#F2C230','dz':60}],P('p1',-400,'run','yell',dz=-80),P('p2',-170,'run','yell',dz=-120),P('s1',120,'run','focus',dz=-120),P('p3',380,'run','yell',dz=-80,flip=1),TX('4 TEAMS, 2 SPOTS','two',104,'cap')],[['cc0:whoosh-medium-1s','four',.7]],hit='two'),
 sh('and',SN,mv([0,520,1300,140,560,0,1250,3],[0,540,900,140,600,0,1250,-1],1.2),[['door',{'x':140,'y':0,'dz':-60,'open':.35,'in':'#FFE7A8','s':1.1}],P('s1',[[0,-120],['squeeze',60],['through',150]],[[0,'push'],['through','arms']],[[0,'worry'],['through','yell']],s=.95)],[['cc0:slide-2','squeeze',.9],['cc0:success-bell','through',.8]],hit='through'),
])
S.append([
 sh(None,ES,mv([-420,340,1500,0,560,0,1250,-4],[0,360,1200,0,600,0,1250,1],1.4),[P('s1',[[0,-420],['stop',0]],'run','yell'),P('s2',[[0,-680],['stop',-270]],'run','yell',s=.92,dz=-60),P('s3',[[0,-900],['stop',290]] if 0 else [[0,-150],['stop',270]],'run','yell',s=.92,dz=-60),['fire',{'x':0,'y':0,'s':1.2,'dz':-180,'at':'nobody'}] if 0 else ['crowd',{'x':0,'y':0,'n':11,'dz':-320}]],[['cc0:whoosh-long-2s','suddenly',.7]],hit='stop'),
 sh('cloud',ES,mv(c(0,700,0,1100,-10,1),c(0,760,0,760,0,0),1),[P('p1',0,[[0,'cross'],['beaten','omg']],[[0,'smug'],['beaten','scream']]),['cross',{'x':0,'y':-420,'size':190,'at':'beaten','dz':80}]],[['crack','beaten',.8]],hit='beaten'),
 sh('and#2',ES,mv(c(60,300,0,1500,16,-4),c(0,955,0,470,0,0),2.2),[P('te',0,[[0,'stand'],['teacher','cross']],[[0,'flat'],['teacher','angry']],fx=[[0,None],['teacher','steam']])],[['cc0:riser-short-2s','standing',.6],['boom','teacher',.8]],hit='teacher'),
 sh('two',ES,mv([360,460,1350,0,600,0,1250,4],[0,480,1050,0,640,0,1250,-1],1),[P('s1',-190,'arms','yell',s=.95),P('te',210,'omg','scream',flip=1),TX('2 : 0','two',320,'good')],[['crowd','nothing',.9]],hit='nothing'),
 sh('thirty-five',ES,mv(c(0,955,0,600,-10,0),c(0,955,0,400,0,0),1.7),[P('te',0,[[0,'stand'],['over','cover']],[[0,'worry'],['over','sad']]),['clock',{'x':-330,'y':-1020,'s':.7,'dz':-220}]],[['cc0:clock-tick','minutes',.8],['cc0:downlifter-2s','over',.6]],hit='over'),
])
S.append([
 sh(None,ES,mv([-400,400,1500,0,560,0,1250,-4],[0,420,1250,0,600,0,1250,1],1.7),[['flag',{'x':-370,'y':0,'s':1.1,'kind':'us','dz':-120}],P('e1',-90,'cross','smug'),P('e2',190,'hips','smug',flip=1,dz=-40)],[['cc0:stinger-intro-bells','americans',.5]],hit='geniuses'),
 sh('two',ES,mv([340,480,1250,0,600,0,1250,4],[0,500,950,0,640,0,1250,-1],1.1),[P('s1',-190,'cheer','yell',s=.95),P('e1',200,'omg','shock',flip=1),TX('2 : 0','two',320,'good')],[['crowd','nothing',.9]],hit='nothing'),
 sh('no',DK,mv(c(0,640,0,1400,-12,4),c(0,660,0,1250,0,0),2.4),[RAY,['stage',{'x':0,'y':-380,'w':620,'h':90,'col':'#E0A92E','s':'FINAL'}],P('s1',0,[[0,'climb' if 0 else 'grab'],['final','arms']],[[0,'focus'],['final','yell']],s=.8,y=[[0,0],['before' if 0 else 'final',0],['final+.35',-470]])],[['cc0:riser-short-2s','ever',.5],['cc0:stinger-win-brass','final+.3',.7]],hit='final'),
])
S.append([
 sh(None,ES,mv([400,440,1400,0,580,0,1250,4],[0,460,1100,0,620,0,1250,-1],2),[P('e1',-190,[[0,'push'],['revenge','arms']],[[0,'angry'],['revenge','yell']]),P('s1',210,[[0,'stand'],['revenge','cover']],[[0,'worry'],['revenge','sad']],s=.95,flip=1),TX('3 : 1','three',300,'bad')],[['boom','revenge',.6],['cc0:error-buzz-soft','three',.6]],hit='three'),
 sh('but',ST,mv([-420,340,1600,0,460,0,1250,-4],[0,360,1300,0,520,0,1250,1],2),[P('s1',0,'cheer','yell',s=.95),P('s2',-280,'arms','happy',s=.9,dz=-60),P('s3',280,'arms','happy',s=.9,dz=-60,flip=1)]+[['moneybag',{'x':x,'y':0,'s':.7,'at':f'eight+{i*.12:.2f}','drop':1,'dz':110}] for i,x in enumerate((-330,-110,110,330))]+[N(2800000,'$#',165,'cap')],[['cc0:cash-register-cha-ching','eight',.9]],hit='eight'),
 sh('and',ES,mv(c(0,760,0,2100,8,2),c(0,740,0,1500,0,0),2.6),[['stage',{'x':x,'y':0,'w':300,'h':h,'col':k,'s':n}] for x,h,k,n in ((0,400,'#E0A92E','1'),(-310,270,'#B8C4D2','2'),(310,140,'#B5713A','3'))]+[P('e1',0,'arms','smug',s=.72,y=-400,dz=10),P('s1',-310,[[0,'stand'],['students','cheer']],[[0,'happy'],['students','smug']],s=.72,y=-270,dz=10),P('te',310,[[0,'cross'],['below','cover']],[[0,'flat'],['below','sad']],s=.72,y=-140,dz=10)],[['cc0:pop-1','third',.7],['cc0:stinger-sax-short','below',.7]],hit='third'),
])
W4={'leg':'#26232F','hat':'headset'}
cast={'te':{'base':'suit','c1':'#B3262E','tie':'#FFD23A','hairc':0,'skin':0,'hv':4,'glasses':1,'s':1},
's1':{'base':'man','c1':'#2FA8A0','skin':0,'hairc':0,'hv':2,**W4},'s2':{'base':'man','c1':'#2FA8A0','skin':0,'hairc':0,'hv':5,'glasses':1,**W4},'s3':{'base':'man','c1':'#2FA8A0','skin':0,'hairc':1,'hv':3,**W4},'s4':{'base':'man','c1':'#2FA8A0','skin':0,'hairc':0,'hv':6,**W4},'s5':{'base':'man','c1':'#2FA8A0','skin':0,'hairc':0,'hv':1,**W4},
'e1':{'base':'man','c1':'#2F4FA8','skin':2,'hairc':0,'hv':1,**W4},'e2':{'base':'man','c1':'#2F4FA8','skin':0,'hairc':2,'hv':4,**W4},'p1':{'base':'man','c1':'#7FB8E8','skin':0,'hairc':3,'hv':3,**W4},'p2':{'base':'man','c1':'#FF8A3A','skin':1,'hairc':0,'hv':2,**W4},'p3':{'base':'man','c1':'#8E4FA0','skin':0,'hairc':1,'hv':5,**W4},
'm1':{'base':'man','c1':'#5A7A4A','skin':0,'hairc':1,'hv':2},'m2':{'base':'man','c1':'#C98E4A','skin':1,'hairc':0,'hv':1}}
done('bg-teacher-s1',S,cast,'drive')
