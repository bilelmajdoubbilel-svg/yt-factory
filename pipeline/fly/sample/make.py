import json,math,sys,re; sys.path.insert(0,'/tmp/w/smp'); from text import N
P='/home/user/yt-factory/content/hockey/coward/ti-coward-s1.json'
H=735
def c(x,y,z,d,yaw=0,pitch=5,f=1450,roll=0):
    if y>=860 and d<=1200: y=round(H+(y-930)*.4-250*d/f)
    a,b=math.radians(yaw),math.radians(pitch); return [round(x+math.sin(a)*math.cos(b)*d),round(y+math.sin(b)*d),round(z+math.cos(a)*math.cos(b)*d),x,y,z,f,roll]
def mv(a,b,t=2.4,e=None): return [[0,a],[t,b]+([e] if e else [])]
def sh(at,bg,eye,items,snd=(),hit=None,**k):
    d={'bg':bg,'eye':eye,'items':items,**k}
    if at: d['at']=at
    if snd: d['snd']=[list(s) for s in snd]
    if hit: d['hit']=hit
    return d
CO={'reach':0}
RINK={'place':'rink','time':'night'}; ROOM={'place':'room','wall':'#7FA8A0','floor':'#5E7F74'}; LOCK={'place':'room','wall':'#8A93B8','floor':'#6B5B6E','lockers':'#2F4FA8'}
OFF={'place':'office','wall':'#C9A06A'}; FAC={'place':'factory'}; NY={'place':'street','time':'night'}; DEN={'place':'room','wall':'#D0A060','floor':'#7A4E32','panels':1}; OFFI={'place':'office','wall':'#C98A5A'}; LOCKG={'place':'room','wall':'#A9B89A','floor':'#6E6A58','lockers':'#2F7A50'}
goal=lambda x=0,z=-420,w=1000,h=760:['goal',{'x':x,'y':0,'dz':z,'w':w,'h':h}]
W='whoosh-short'
S=[]
# 1 the face, the shots, the hair
S.append([
 sh(None,RINK,mv(c(20,960,0,430,-16,-4),c(20,930,0,900,14,2),2.6),[['pla',{'x':0,'s':1,'marks':'stitches','pose':[[0,'stand'],['stitches','hips']],'face':[[0,'smug'],['stitches','happy']]}],['ball',{'kind':'puck','size':40,'dz':160,'fly':[0.2,0.7,[-900,-1200],[900,-820],30]}],['ball',{'kind':'puck','size':40,'dz':120,'fly':[1.3,1.8,[900,-1150],[-900,-900],30]}]],[['cc0:whoosh-short',.15,.5],['cc0:whoosh-short',1.25,.5],['cc0:stinger-pizzicato-short',.02,.5]],hit='150'),
 sh('because',RINK,mv(c(0,560,-200,2300,-38,16,1450,-3),c(0,620,-200,1700,-24,9,1450,2),2.6),[goal(),['pla',{'x':0,'dz':-60,'s':1,'marks':'stitches','pose':'goalie','face':'focus'}]]+[['ball',{'kind':'puck','size':46,'trail':1,'dz':200,'to':.62+i*.5+.04,'fly':[.25+i*.5,.62+i*.5,[-1500+i*700,-60],[[-330,-880],[380,-700],[40,-620]][i],60]}] for i in range(3)],[['puck',.25+i*.5,.6] for i in range(3)]+[['cc0:dry-thud',.6+i*.5,.6] for i in range(3)]),
 sh('wear',{'place':'pitch','time':'day','snow':1} if 0 else RINK,mv([-1100,860,820,-420,640,0,1250,4],[500,820,900,300,650,0,1250,-3],1.7),[['b1',{'x':-560,'dz':-40,'s':1,'marks':'plaster','pose':'hips','face':'worry','fx':'sweat'}],['pla',{'x':0,'s':1,'marks':'stitches','pose':'cross','face':'smug'}],['b2',{'x':560,'dz':-40,'s':1,'marks':'stitches+nose','pose':'omg','face':'shock'}],['ball',{'kind':'puck','size':44,'dz':190,'fly':[.25,.75,[-1500,-900],[1500,-1000],60]}]],[['cc0:whoosh-short',.2,.6],['cc0:pop-1',.7,.5]]),
 sh('just',RINK,mv(c(10,1010,0,620,20,4),c(10,1010,0,520,8,2),1.2),[['pla',{'x':0,'s':1,'marks':'stitches','pose':'up','face':'smug'}]],[['cc0:success-bell','hair',.4]],hit='hair'),
])
# 2 the mask
S.append([
 sh(None,FAC,mv(c(0,430,0,1250,-34,-6),c(0,690,0,1150,16,0),2.6),[['fan',{'x':-60,'s':1,'pose':[[0,'grab'],['mask','lift']],'face':[[0,'focus'],['mask','happy']]}],['gmask',{'x':95,'y':-860,'z':1.75,'dz':20,'at':'mask','pop':1}],['bolt',{'x':240,'y':-420,'z':.5,'dz':30,'to':.01}]],[['cc0:pencil-write',.1,.5],['cc0:success-chime','mask',.5]],hit='mask'),
 sh('his',ROOM,mv(c(30,860,0,760,22,-3),c(30,900,0,560,14,-2),1.2),[['coa',{'x':0,'s':1,'pose':'yell','face':'yell','fx':[[0,'red'],['hates','steam']]}]],[['cc0:error-buzz-soft',.05,.4],['cc0:whoosh-long-2s','hates',.6]],hit='hates'),
 sh('in',RINK,mv(c(-60,560,-100,1750,-30,8),c(-60,600,-100,1500,-14,6),1.4),[goal(-120),['plam',{'x':-160,'s':1,'pose':'goalie'}],['coa',{'x':230,'dz':60,'s':1,'flip':1,'pose':'shrug','face':'flat'}],['ball',{'kind':'puck','size':46,'trail':1,'dz':120,'fly':[.1,.42,[-1500,-300],[-150,-940],40]}],['ball',{'kind':'puck','size':46,'dz':120,'fly':[.42,1.0,[-150,-940],[-700,-1500],120]}]],[['puck',.1,.6],['cc0:impact-wood-light',.42,.7],['cc0:check-mark','fine',.5]]),
 sh('in#2',RINK,mv(c(0,900,0,1050,-20,-6),c(0,960,0,430,-6,-2),1.3),[['coa',{'x':0,'s':1,'pose':'point','face':'yell','fx':[[0,'red'],['never','steam']]}]],[['cc0:stinger-hit-short','never',.6]],hit='never'),
])
# 3 the shot
S.append([
 sh(None,NY,mv([-1500,2900,1700,0,900,-1800,1300,-6],[-300,1500,1500,300,900,-2300,1300,2],1.4),[['car',{'x':[[0,-900],[1.6,900]],'y':0,'s':.9,'dz':-700}]],[['cc0:whoosh-long-2s',0,.5]]),
 sh('a',RINK,mv([420,110,980,-40,560,-60,1250,5],[260,90,820,-40,640,-60,1250,-3],2.2),[['ran',{'x':-60,'s':1,'pose':[[0,'skate'],['aims','slap']],'hold':['stick'],'face':'angry','fx':[[0,''],['aims','red']]}],['ball',{'kind':'puck','x':230,'y':-30,'size':60,'dz':420}]],[['skate',.05,.6],['cc0:riser-short-2s',.2,.5]]),
 sh('on',RINK,mv(c(0,900,0,820,24,3),c(0,930,0,520,10,1),.9),[['pla',{'x':0,'s':1,'marks':'stitches','pose':'omg','face':'shock','fx':'sweat'}]],[['cc0:question',.05,.4]],hit='purpose'),
 sh('and',RINK,mv(c(80,620,0,1500,-26,6,1450,4),c(140,760,0,1150,-8,6,1450,-5),1.5),[goal(200),['pla',{'x':160,'s':1,'flip':1,'marks':'stitches','pose':[[0,'goalie'],['miss','omg']],'face':[[0,'shock'],['miss','hurt']],'fx':[[0,''],['miss+.15','stars']],'r':[[0,0],['miss',0],['miss+.3',-14]]}],['ball',{'kind':'puck','size':60,'trail':1,'dz':90,'to':'miss+.04','fly':['and','miss',[-1300,-80],[90,-760],60]}],['burst',{'x':90,'y':-760,'z':1.3,'dz':140,'at':'miss','to':'miss+.35'}]],[['puck','and',.8],['cc0:dry-thud','miss',1],['crowd','miss+.1',.6]],hit='miss'),
 sh('seven',ROOM,mv(c(-40,760,0,1150,28,8),c(-80,800,0,900,12,5),1.4),[['pla',{'x':-150,'s':1,'marks':'stitches+nose','pose':'sit','face':'hurt','fx':'stars'}],['doc',{'x':200,'s':1,'flip':1,'dz':30,'pose':'grab','face':'focus'}]],[['cc0:paper-rip','seven',.4],['cc0:tick-soft','stitches',.6]]),
])
# 4 only with my mask
S.append([
 sh(None,LOCK,mv([-330,860,1080,10,600,0,1300,3],[-250,880,960,40,620,0,1300,-2],2),[['coa',{'x':240,'s':1,'flip':1,'pose':[[0,'yell'],['back','point']],'face':'yell','fx':'red'}],['pla',{'x':-400,'dz':250,'s':1,'marks':'stitches+nose','pose':'sad','face':'sad'}]],[['whistle',.05,.4],['cc0:impact-soft-2','back',.6]],hit='back'),
 sh('jacques',LOCK,mv(c(-20,880,0,900,-26,-5),c(0,940,0,560,-8,-2),2.4),[['pla',{'x':0,'s':1,'marks':'stitches+nose','pose':'cross','face':'angry','to':'with'}],['plam',{'x':0,'s':1,'at':'with','pop':1,'pose':'hips'}]],[['cc0:drag-item','with',.5],['cc0:stinger-win-brass','mask',.35]],hit='with'),
 sh('and',{'place':'hall'},mv(c(0,640,0,1250,34,10),c(0,680,0,820,20,6),2),[['coa',{'x':0,'s':1,'pose':'think','face':[[0,'worry'],['building','shock']],'fx':[[0,''],['spare','sweat']]}]],[['cc0:clock-tick',.1,.6],['cc0:clock-tick',.7,.6],['cc0:clock-tick',1.3,.6]]),
 sh('a',RINK,mv(c(0,330,0,900,-24,-4),c(0,860,0,1150,14,3),1.5),[['tvg',{'x':0,'s':1,'pose':[[0,'wave'],['kids','cheer']],'face':'happy'}],['camera',{'x':360,'y':-420,'z':.8,'dz':-60}]],[['cc0:stinger-pizzicato-short',.02,.7],['cc0:pop-2','tv',.6]],hit='tv'),
])
# 5 the face nobody had seen
S.append([
 sh(None,LOCK,mv(c(0,820,0,900,18,6),c(0,760,0,1100,26,12),1.2),[['coa',{'x':0,'s':1,'pose':'sad','face':'tired','fx':'gloom'}]],[['cc0:disappear',.1,.5]]),
 sh('15,000',RINK,mv([700,130,1500,0,500,0,1250,6],[-420,240,1000,0,560,0,1250,-3],2.6),[goal(0,-700),['plam',{'x':0,'s':1,'pose':[[0,'skate'],['face','stand'],['freeze','hips']]}]],[['cc0:stinger-serious-low',.05,.6],['skate',.1,.5],['cc0:reverse-cymbal-2s','see',.4]],hit='freeze'),
 sh('and',RINK,mv([-700,1500,-1650,-300,1180,-3300,1200,-3],[300,1420,-1750,200,1200,-3300,1200,3],1.1),[],[['cc0:disappear',.02,.7]],hit='freeze'),
 sh('people#2',RINK,mv([-60,1000,1320,60,560,-260,1300,-3],[60,960,1200,110,600,-260,1300,3],1.8),[['plam',{'x':-190,'dz':560,'s':1,'pose':'stand'}],['f1',{'x':80,'dz':-160,'s':.95,'flip':1,'pose':'point','face':'yell'}],['f2',{'x':400,'dz':-260,'s':.95,'flip':1,'pose':'yell','face':'yell'}],['f3',{'x':-230,'dz':-300,'s':.95,'pose':'point','face':'smug'}]],[['crowd',.05,.7],['cc0:error-3','coward',.5]],hit='coward'),
 sh('another',DEN,mv(c(0,900,0,980,-22,-3),c(10,960,0,470,-4,0),2.2),[['wor',{'x':0,'s':1,'marks':'plaster','pose':[[0,'hips'],['my','think']],'face':[[0,'smug'],['my','happy']]}]],[['cc0:pop-1',.05,.5],['cc0:stinger-sax-short','mask',.45]],hit='mask'),
])
# 6 he wins
S.append([
 sh(None,RINK,mv(c(0,640,0,1500,30,3,1450,-4),c(0,700,0,1200,14,2,1450,4),1.2),[goal(60),['plam',{'x':0,'s':1,'pose':[[0,'goalie'],['wins','kick']]}],['ball',{'kind':'puck','size':56,'trail':1,'dz':140,'fly':[.05,.5,[1300,-200],[60,-920],50]}],['ball',{'kind':'puck','size':56,'dz':140,'fly':[.5,1.3,[60,-920],[1000,-1500],150]}]],[['puck',.05,.7],['cc0:impact-wood-light',.5,.9]],hit=.5),
 sh('and',RINK,mv(c(0,900,0,900,-22,-4),c(0,900,0,1000,-10,-2),1),[['plam',{'x':0,'s':1,'pose':'cheer'}]],[['crowd',0,.6],['cc0:success-1',.05,.5]]),
 sh('and#2',RINK,mv([0,2100,760,0,300,-120,1300,-9],[60,1850,820,0,420,-120,1300,9],1),[['plam',{'x':0,'s':1,'pose':'arms'}],['m1',{'x':-420,'dz':60,'s':.95,'pose':'cheer','face':'happy'}],['m2',{'x':420,'dz':60,'s':.95,'flip':1,'pose':'cheer','face':'happy'}]],[['crowd',0,.8],['cc0:success-2',.05,.5]]),
 sh('eleven',RINK,mv(c(0,820,0,1350,20,-7),c(0,900,0,1100,-14,-7),2),[['plam',{'x':0,'s':1,'pose':'arms'}],['m1',{'x':-430,'dz':-120,'s':.95,'pose':'cheer','face':'happy'}],['m2',{'x':430,'dz':-120,'s':.95,'flip':1,'pose':'cheer','face':'happy'}],['confetti',{}],['num',{'v':[[0,3],['no',11]],'fmt':'# GAMES','y':-1110,'px':180,'col':'cap'}]],[['cc0:stinger-fanfare-short',.05,.5]],hit='losses'),
 sh('then',OFFI,mv(c(0,860,0,1100,26,3),c(60,900,0,760,14,2),2.4),[['plam',{'x':-180,'s':1,'pose':[[0,'stand'],['without','omg']],'to':'try'}],['pla',{'x':-180,'s':1,'marks':'stitches+nose','at':'try','pose':'omg','face':'shock'}],['coa',{'x':230,'s':1,'flip':1,'dz':40,'pose':[[0,'think'],['try','up']],'face':'smug'}],['gmask',{'x':[['try',-150],['without',25]],'y':[['try',-720],['without',-520]],'z':1.4,'dz':70,'at':'try'}]],[['cc0:slide-1','try',.6]]),
 sh('they',RINK,mv(c(0,620,0,1700,-28,14,1450,4),c(0,560,0,1450,-14,10,1450,-4),1.6),[goal(),['pla',{'x':0,'s':1,'marks':'stitches+nose','pose':[[0,'goalie'],['three','cover']],'face':'hurt'}]]+[['ball',{'kind':'puck','size':50,'trail':1,'dz':60,'to':.36+i*.36+.04,'fly':[.1+i*.36,.36+i*.36,[-1400,-100],[[-300,-560],[330,-420],[0,-1000]][i],50]}] for i in range(3)]+[['num',{'v':[[0,0],[.36,1],[.72,2],[1.08,3]],'hold':1,'fmt':'0 : #','y':-1110,'px':210,'col':'bad'}]],[['puck',.1+i*.36,.7] for i in range(3)]+[['cc0:error-3',.36+i*.36,.4] for i in range(3)]),
])
# 7 the payoff
mk=lambda n,x,z:[n,{'x':x,'dz':z,'s':1,'pose':'hips'}]
S.append([
 sh(None,RINK,mv(c(0,930,0,1000,-20,4),c(0,960,0,460,-4,0),1.4),[['plam',{'x':0,'s':1,'pose':[[0,'stand'],['back','hips']]}]],[['cc0:stamp-thud','back',.8],['cc0:shimmer','back',.0]][:1],hit='back'),
 sh('forever',RINK,mv([-900,700,1100,-350,780,0,1250,3],[500,700,1100,250,780,0,1250,-2],1.4),[mk('k1',-900,-40),mk('plam',-450,20),mk('k2',0,-20),mk('k3',450,20),mk('k4',900,-40)],[['cc0:impact-soft-1',.02,.7],['cc0:impact-soft-2',.3,.7],['cc0:impact-soft-3',.6,.7]]),
 sh('and',DEN,mv(c(0,820,0,1500,36,9),c(0,860,0,1200,24,6),1.4),[['wor',{'x':0,'s':1,'marks':'plaster','pose':'cross','face':'smug'}]],[['cc0:question',.05,.5]]),
 sh('the#2',DEN,mv(c(10,940,0,640,-10,0),c(10,970,0,430,-4,0),2.2),[['wor',{'x':0,'s':1,'marks':'plaster','pose':'think','face':[[0,'happy'],['mask','smug']]}]],[['cc0:stinger-sax-short','my',.4]],hit='mask'),
 sh('years',LOCKG,mv(c(0,700,0,1300,26,10),c(0,860,0,900,8,4),1.3),[['wold',{'x':0,'s':1,'marks':'plaster+stitches','pose':'think','face':'worry','fx':'sweat'}]],[['cc0:clock-tick',.05,.6],['cc0:clock-tick',.45,.6],['cc0:clock-tick',.85,.6]]),
 sh('guess',RINK,mv(c(0,900,0,1100,-24,-6),c(0,960,0,420,-3,0),1.6),[['wold',{'x':0,'s':1,'marks':'plaster+stitches','pose':'omg','face':'shy','to':'puts'}],['wolm',{'x':0,'s':1,'at':'puts','pop':1,'pose':'hips'}]],[['cc0:riser-short-2s',0,.4],['cc0:stamp-thud','puts',.9],['cc0:stinger-win-brass','puts+.1',.5]],hit='puts'),
])
G={'base':'goalie-red'}
cast={'pla':{'base':'goalie-red','num':'1','skin':0,'hairc':1,'hv':1},'plam':{'base':'goalie-red','num':'1','hat':'mask','skin':0},
 'coa':{'base':'suit-brown','hairc':5,'fat':1,'hat':'fedora','hatc':'#3A2E24'},'ran':{'base':'hk-blue','num':'9','skin':0,'hairc':3,'hv':4},'doc':{'base':'doctor'},
 'fan':{'base':'worker','glasses':1,'skin':0,'hairc':2},'tvg':{'base':'man','c1':'#F2A33A','glasses':1,'fat':1,'padsLeg':'#C99A5E','gloveN':'mitt','hat':'headset','hairc':6},
 'f1':{'base':'man','c1':'#7A4A9A','hairc':3},'f2':{'base':'woman','c1':'#2F8A6A','long':2,'hv':0},'f3':{'base':'man2','hat':'flat'},
 'wor':{'base':'goalie-red','c1':'#1D4FA3','num':'30','skin':0,'hairc':3,'fat':1,'hv':0},'wold':{'base':'goalie-red','c1':'#1E7A4A','num':'30','skin':0,'hairc':5,'fat':1,'hv':0},'wolm':{'base':'goalie-red','c1':'#1E7A4A','num':'30','skin':0,'hairc':5,'fat':1,'hat':'mask'},
 'b1':{'base':'goalie-red','c1':'#F2B632','num':'31','skin':1,'hairc':4,'hv':2},'b2':{'base':'goalie-red','c1':'#1D4FA3','num':'30','skin':0,'hairc':6,'hv':4},'m1':{'base':'hk-red','num':'4','hairc':0},'m2':{'base':'hk-red','num':'9','hairc':4},
 'k1':{'base':'goalie-red','c1':'#1E7A4A','num':'35','hat':'mask'},'k2':{'base':'goalie-red','c1':'#F2B632','num':'31','hat':'mask'},'k3':{'base':'goalie-red','c1':'#26232F','num':'29','hat':'mask'},'k4':{'base':'goalie-red','c1':'#1D4FA3','num':'33','hat':'mask'}}
try: rec=json.load(open(P)).get('recording')
except Exception: rec=None
d={'format':'short','channel':'hockey','mood':'bright','id':'ti-coward-s1','title':'Everyone Called Him a Coward. Then They Copied Him #shorts',
 'summary':'On 1 November 1959 Jacques Plante refused to go back on the ice without a mask. His coach did not want it, people called him a coward, and he went unbeaten in the 11 games that followed.','tags':['jacques plante','goalie mask','gump worsley','nhl','hockey history','hockey stories','goalie'],
 'sources':['The shot, seven stitches, the spare goalie from TV, 15,000 people, 10-0-1, the loss without it (NHL.com): https://www.nhl.com/news/jacques-plante-becomes-first-goalie-to-wear-mask-290431748','150 stitches, the fiberglass mask, called a coward, "My face is my mask", the 3-0 loss, Worsley in a mask in 1973-74 (The Canadian Encyclopedia): https://thecanadianencyclopedia.ca/en/article/goaltender-masks'],
 'draw':{'free':1,'hs':1.62,'body':.92,'limb':.8,'cap':[2,13,1.12],'eyes':1.3,'hard':1,'nohook':1},'cast':cast,'thumbnail':{'words':[['COWARD','white'],['?!','red']],'colors':['#3E8FD0','#0A1A3A'],'items':[['plam',{'x':0,'pose':'hips'}]]}}
if rec: d['recording']=rec
d['scenes']=[{'type':'toon','narration':n,'shots':s} for n,s in zip(N,S)]
json.dump(d,open(P,'w'),indent=1,ensure_ascii=False); print(sum(map(len,S)),'shots')
