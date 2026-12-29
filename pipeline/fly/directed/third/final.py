from lib import *
ES={'place':'esport'}; DK={'place':'dark'}; OF={'place':'office'}; OFN={'place':'office','time':'night'}; PI={'place':'pitch','time':'night'}; RM={'place':'room','wall':'#2F4A7A','floor':'#1E2236','window':-300,'time':'night'}; HO={'place':'hall'}
P=lambda n,x,pose,face,**k:[n,{'x':x,'s':1,'pose':pose,'face':face,**k}]
B=lambda s,x,y,**k:['bubble',{'s':s,'x':x,'y':y,'px':92,**k}]
N=lambda v,fmt='#',px=170,c='bad',y=300,**k:['num',{'v':v,'fmt':fmt,'ui':1,'x':540,'y':y,'px':px,'col':c,**k}]
TX=lambda s,at,px=250,col='cap',y=330,**k:['text',{'s':s,'ui':1,'x':540,'y':y,'px':px,'col':col,'pop':1,'at':at,**k}]
PAD={'hold':['gamepad',{'s':.4,'buzz':1},'both']}
SCR=lambda y=-1000,w=900,h=500,left=None,s=1.25,**k:[['screen',{'x':0,'y':y,'w':w,'h':h,'dz':-160,**k}],['gamepad',{'x':0,'y':y+10,'s':s,'buzz':1,'dz':-140}]]+([['patch',{'x':-106*s,'y':y+10-24*s,'w':74,'h':74,'col':'#FF3B4E','at':left,'pop':1,'dz':-135}]] if left is not None else [])
S=[]
S.append([
 sh(None,ES,mv([-300,460,1450,0,800,0,1250,-6],[60,460,1230,0,820,0,1250,2],2),SCR(left='button')+[P('mk',0,[[0,'hold'],['whole','stand']],[[0,'focus'],['whole','shock']],**PAD)],[['cc0:stinger-serious-low',.03,.7],['crowd','arena',.6]],hit='arena'),
 sh('which',ES,mv([200,760,1150,0,930,-160,1250,4],[-60,860,760,-40,920,-160,1250,-2],1.4),SCR(left='button'),[['cc0:select-1','button',.9]],hit='button'),
])
S.append([
 sh(None,ES,mv([-360,320,1250,0,640,0,1250,-4],[-60,320,1050,0,680,0,1250,2],1.4),[P('mk',0,[[0,'stand'],['australia','wave']],[[0,'focus'],['australia','happy']]),['flag',{'kind':'au','x':150,'y':-560,'s':.6,'pole':0,'dz':-120}]],[['cc0:bell-ding','australia',.6]],hit='australia'),
 sh('first',DK,mv(c(0,640,0,1300,0,0,1450,8),c(0,640,0,1000,0,0,1450,-2),1.7),[['rays',{}],['moneybag',{'x':-280,'y':0,'s':1.2}],['moneybag',{'x':280,'y':0,'s':1.2}],['trophy',{'x':0,'y':0,'s':1.9,'dz':50}],N([[0,0],['dollars',300000]],'$#',190,'good')],[['cc0:cash-register-cha-ching','three',.7]],hit='dollars'),
 sh('and',ES,mv(c(40,930,0,900,16,2),c(0,960,0,520,2,0),1.6),[P('mk',0,[[0,'hold'],['two','arms']],[[0,'focus'],['two','yell']]),TX('2 : 0','two',300,'good')],[['crowd','two',.8],['cc0:success-1','two',.5]],hit='two'),
])
S.append([
 sh(None,ES,mv(c(-40,930,0,900,-16,2),c(0,960,0,560,-2,0),1.7),[P('mb',0,[[0,'hold'],['second','cheer']],[[0,'focus'],['second','yell']]),TX('1 : 1','second',300)],[['crowd','second',.7]],hit='second'),
 sh('so',ES,mv([0,320,1500,0,600,0,1250,5],[0,320,1150,0,620,0,1250,-1],1.1),[P('mk',-260,'hold','worry',**PAD),P('mb',260,'hold','worry',flip=1,**PAD)],[['whistle','penalties',.8]],hit='penalties'),
 sh('and',PI,mv([0,560,1500,0,460,0,1250,-3],[0,560,1200,0,440,0,1250,2],1.8),[['goal',{'x':0,'y':-140,'s':1.2,'dz':-120}],P('gk',0,'goalie','focus',dz=-60,s=.85),['ball',{'kind':'soccer','size':60,'x':-60,'y':-60,'dz':200}],['arrow',{'a':[-60,-160],'b':[-330,-560],'at':'corner','dz':60}]],[['cc0:pop-1','corner',.7]],hit='corner'),
 sh('and#2',PI,mv(c(0,900,0,900,14,0),c(0,940,0,480,0,0),1.4),[P('gk',0,[[0,'goalie'],['guess','shrug']],[[0,'focus'],['guess','worry']],fx=[[0,None],['guess','sweat']])],[['cc0:question','guess',.8]],hit='guess'),
])
S.append([
 sh(None,ES,mv(c(20,900,0,860,14,0),c(0,960,0,440,0,-10),1.4),[P('mk',0,'hold',[[0,'focus'],['up','shock']],look=[[0,[.35,.3]],['up',[.2,-.9]]] if 0 else None,**PAD) if 0 else P('mk',0,[[0,'hold'],['up','stand']],[[0,'focus'],['up','shock']],**PAD)],[['cc0:swell-soft-3s','looks',.5]],hit='up'),
 sh('and',ES,mv([-160,160,1300,0,880,-160,1250,-5],[60,160,1000,0,920,-160,1250,2],2),SCR(),[['cc0:riser-short-2s',.05,.6],['boom','controller',.7]],hit='controller'),
 sh('live',ES,mv(c(-30,930,0,820,-12,0),c(0,960,0,340,0,0),.9),[P('mk',0,'omg','scream',fx='shockline')],[['cc0:stinger-hit-short','live',.8]],hit='live'),
 sh('he',ES,mv([-200,800,1050,-40,930,-160,1250,-4],[-120,880,640,-90,930,-160,1250,2],1.1),SCR(left='left'),[['cc0:select-1','left',1]],hit='left'),
 sh('and#2',ES,mv([0,1500,1500,0,480,0,1250,5],[0,700,1300,0,620,0,1250,-2],1.6),SCR(left=0)+[['crowd',{'x':0,'y':0,'dz':0,'n':9,'pose':'point','face':'yell'}],B('LEFT!',-240,-1010,at='left#2',pop=1,dz=60),B('LEFT!',260,-880,at='left#2',pop=1,tail=1,dz=70)],[['crowd','everybody',.8],['boom','left#2',.7]],hit='left#2'),
])
S.append([
 sh(None,ES,mv([300,320,1250,0,640,0,1250,4],[40,320,1050,0,680,0,1250,-2],1.1),[P('mk',0,[[0,'stand'],['raises','wave']],[[0,'worry'],['raises','yell']])],[['cc0:pop-1','raises',.7]],hit='hand'),
 sh('nobody',ES,mv([0,500,1100,0,600,0,1250,0],[0,900,2300,0,560,0,1250,0],1),[P('mk',0,'wave','worry'),['cobweb',{'x':1080,'y':0,'s':1.5,'ui':1}]],[['cc0:clock-tick','nobody',.8]],hit='comes'),
 sh('he#2',ES,mv(c(0,930,0,840,14,0),c(0,960,0,460,0,0),1),[P('mk',0,'cheer','yell',act=3)],[['cc0:pop-1','raises#2',.7]],hit='again'),
 sh('nobody#2',ES,mv([200,340,1150,0,620,0,1250,2],[60,340,1050,0,640,0,1250,-2],1),[P('rf',0,'cross','smug'),['cobweb',{'x':1080,'y':0,'s':1.5,'ui':1}]],[['cc0:error-4','nobody#2',.8]],hit='comes#2'),
 sh('and',DK,mv(c(0,640,0,1250,0,0,1450,8),c(0,640,0,850,0,0,1450,-2),1.6),[['rays',{}],['clock',{'x':0,'y':-640,'s':1.9}],['stamp',{'x':0,'y':-600,'s':'NO PAUSE','px':150,'at':'pause','dz':40}]],[['cc0:stamp-thud','pause',.9]],hit='shootout'),
])
S.append([
 sh(None,ES,mv([300,460,1400,0,800,0,1250,5],[-60,460,1230,0,820,0,1250,-2],1.4),SCR(left='shooting')+[P('mk',0,'hold','worry',fx='sweat',**PAD)],[['cc0:select-1','shooting',.8]],hit='shooting'),
 sh('sudden',PI,mv([-260,300,1300,0,420,0,1250,4],[200,300,1000,40,440,0,1250,-2],1.2),[['goal',{'x':0,'y':-140,'s':1.2,'dz':-160}],P('gk',60,[[0,'goalie'],['death','keeper']],'yell',dz=-90),['ball',{'kind':'soccer','size':58,'x':[[0,0],['death',0],['and',120]],'y':[[0,-60],['death',-60],['and',-430]],'dz':60}]],[['whistle',.05,.7],['kick','death',.9]],hit='death'),
 sh('and',ES,mv(c(0,930,0,520,0,0),c(0,960,0,900,8,0),1.6),[P('mk',0,[[0,'stand'],['loses','cover']],[[0,'shock'],['loses','sad']],fx=[[0,None],['loses','gloom']])],[['cc0:downlifter-2s','loses',.7],['crowd','loses',.6]],hit='loses'),
])
S.append([
 sh(None,ES,mv(c(-40,930,0,860,-14,0),c(0,960,0,440,0,0),2),[P('mb',0,[[0,'stand'],['never','shrug']],[[0,'flat'],['never','happy']])],[['cc0:pop-1','never',.6]],hit='looked'),
 sh('the#2',OF,mv([360,320,1250,60,640,0,1250,4],[60,320,1050,0,660,0,1250,-2],1.7),[P('rf',-210,'think','focus'),['table',{'x':200,'y':0,'w':460,'h':300}],['monitor',{'x':200,'y':-300,'s':.95,'show':'pitch','dz':20}]],[['cc0:keyboard-typing-1s',.2,.6]],hit='video'),
 sh('they',OF,mv(c(20,930,0,860,12,0),c(0,960,0,520,0,0),2),[P('rf',0,[[0,'stand'],['knew','hips']],[[0,'flat'],['knew','smug']])],[['cc0:bell-ding','knew',.5]],hit='that'),
 sh('the#4',DK,mv(c(0,640,0,1250,0,0,1450,-6),c(0,640,0,880,0,0,1450,2),1),[['rays',{}],['paper',{'x':0,'y':-640,'w':700,'h':520,'head':'RESULT','px':140,'rows':3}],['stamp',{'x':0,'y':-560,'s':'STANDS','px':170,'at':'stands','dz':40}]],[['cc0:stamp-thud','stands',1]],hit='stands'),
 sh('his',HO,mv([-300,300,1200,0,680,0,1250,-4],[-40,300,950,0,720,0,1250,2],1.8),[P('tm',0,[[0,'stand'],['disgrace','arms']],'angry',fx=[[0,None],['disgrace','steam']])],[['boom','disgrace',.7]],hit='disgrace'),
])
S.append([
 sh(None,RM,mv([300,420,1250,0,560,0,1250,4],[40,420,1050,0,600,0,1250,-2],1.7),[['sofa',{'x':-60,'y':-20,'s':1.1,'col':'#5B4A7A'}],P('mk',-90,'sit','sad',y=-150,s=.95,dz=20),['smart',{'x':270,'y':-560,'s':.62,'at':'message','pop':1,'dz':60}]],[['cc0:notification-1','message',.8]],hit='message'),
 sh('top',DK,mv(c(0,640,0,1300,0,0,1450,-5),c(0,640,0,1050,0,0,1450,2),1.4),[['rays',{}],['smart',{'x':0,'y':-640,'s':1.75,'s2':0}],B('TOP 2 IN|THE WORLD',0,-760,at='top',pop=1,dz=40)],[['cc0:send-whoosh-up','top',.8]],hit='world'),
 sh('and#2',RM,mv(c(40,900,0,860,14,0),c(0,940,0,560,0,0),1.6),[P('mk',0,[[0,'phone'],['little','read']],[[0,'flat'],['little','smug']])],[['cc0:keyboard-key-1','profile',.7],['cc0:keyboard-key-2','puts',.7]],hit='face'),
 sh('with',DK,mv(c(0,600,0,1500,-10,4),c(0,600,0,1000,0,0),1.6),[['rays',{}],['zipface',{'x':0,'y':-620,'s':1.25,'at':'zipped','dur':.45}]],[['cc0:slide-1','zipped',1],['cc0:switch-1','shut',.9]],hit='shut'),
])
for s in S:
    for h in s: h['items']=[[k,{a:b for a,b in v.items() if a!='s2'}] for k,v in h['items']]
o=json.load(open(R+F['bc-final-s2']+'1.json')); cast=o['cast']
cast.update({'mk':{**cast['mk'],'s':1.0,'hv':0},'mb':{**cast['mb'],'s':1.0,'hv':0},'rf':{**cast['rf'],'s':1.0,'hv':4},'tm':{**cast['tm'],'s':1.0,'hv':3},'gk':{'base':'man','c1':'#3FAE5A','num':'1','numc':'#F4F6FB','leg':'#26232F','skin':1,'hairc':3,'hv':3}})
D={'mood':'drive','cast':cast,'draw':{'nohook':1}}
if __name__=='__main__': print(save('bc-final-s2',S,**D),sum(map(len,S)),'shots')
