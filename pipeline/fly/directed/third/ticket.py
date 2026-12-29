from lib import *
SKY={'place':'plain','cols':['#3FA0E8','#CDEBFA']}; CAB={'place':'room','wall':'#EDE6D6','floor':'#34406E'}; DEL={'place':'room','wall':'#C98E4A','floor':'#6B3A24','window':-300,'time':'day'}; OFF={'place':'office'}; OFN={'place':'office','time':'night'}; AP={'place':'hall'}; DK={'place':'dark'}; ST={'place':'street','time':'day'}; SEA={'place':'sea','time':'day'}
P=lambda n,x,pose,face,**k:[n,{'x':x,'s':1,'pose':pose,'face':face,**k}]
CB=lambda **k:['cabin',{'x':0,'y':0,'dz':-260,**k}]
SE=lambda x,**k:['fseat',{'x':x,'y':0,'dz':-40,**k}]
SIT=lambda n,x,face,**k:[n,{'x':x+20,'y':-52,'s':1,'pose':'sit','face':face,**k}]
B=lambda s,x,y,**k:['bubble',{'s':s,'x':x,'y':y,'px':92,**k}]
N=lambda v,fmt='#',px=170,c='bad',y=300,**k:['num',{'v':v,'fmt':fmt,'ui':1,'x':540,'y':y,'px':px,'col':c,**k}]
PLN=lambda x,y=-700,s=1,**k:['plane',{'x':x,'y':y,'s':s,'col':'#2E9E6B',**k}]
S=[]
S.append([
 sh(None,CAB,mv([-300,760,1500,0,560,0,1250,-6],[40,640,1150,0,560,0,1250,2],2),[CB(),SE(0),SIT('st',0,[[0,'happy'],['sandwich','yell']],hold=['sandwich',{'s':.55,'at':'sandwich','pop':1},'both'])],[['cc0:whoosh-long-2s',.02,.6],['cc0:pop-2','sandwich',.8]],hit='sandwich'),
 sh('then',SEA,mv([0,420,1700,0,640,0,1250,-4],[0,520,1450,0,640,0,1250,3],1.5),[PLN([[0,-520],[1.6,330]],-640,1.0),['sandwich',{'x':[[0,-980],[1.6,-130]],'y':-540,'s':.6}]],[['cc0:'+W,.05,.8]],hit='home'),
 sh('and',CAB,mv(c(-60,560,0,900,-14,2),c(0,600,0,520,-2,0),1.4),[CB(),SE(0),SIT('st',0,'smug'),N([[0,999],['nothing',0]],'$#',250,'good')],[['cc0:cash-register-cha-ching','nothing',.7]],hit='nothing'),
])
S.append([
 sh(None,OFN,mv([-260,300,1160,0,660,0,1250,-5],[-40,300,980,0,700,0,1250,2],1.7),[P('va',0,[[0,'omg'],['money','shrug']],[[0,'worry'],['money','sad']]),['moneybag',{'x':300,'y':0,'s':[[0,1.2],['money',.35]],'dz':40}]],[['cc0:downlifter-2s','money',.5]],hit='money'),
 sh('so',DK,mv(c(0,640,0,1300,0,0,1450,8),c(0,640,0,930,0,0,1450,-3),1),[['rays',{}],['paper',{'x':0,'y':-640,'w':760,'h':430,'head':'TICKET','px':150,'rows':2}]],[['cc0:page-turn','ticket',.8]],hit='ticket'),
 sh('first',CAB,mv([420,560,1400,140,560,0,1250,4],[-160,560,1250,-60,560,0,1250,-2],1.4),[CB(),SE(0),SE(520),['crown',{'x':0,'y':0,'s':0}] if 0 else ['bottle',{'x':250,'y':-300,'s':.6,'dz':30}]],[['cc0:success-bell','class',.6]],hit='class'),
 sh('anywhere',DK,mv(c(0,420,0,1350,-20,4),c(0,420,0,1000,14,-2),1),[['rays',{}],['globe',{'x':0,'y':-420,'s':1.5}],PLN([[0,-420],[1.1,420]],[[0,-800],[.55,-930],[1.1,-760]],.55,dz=60)],[['cc0:'+W,.05,.8]],hit='anywhere'),
 sh('for',OFF,mv(c(40,930,0,900,16,2),c(0,960,0,430,2,-2),1.4),[P('va',0,[[0,'up'],['life','arms']],[[0,'smug'],['life','yell']])],[['cc0:stinger-win-brass','life',.7]],hit='life'),
])
S.append([
 sh(None,DK,mv(c(0,640,0,1300,0,0,1450,0),c(0,640,0,1050,0,0,1450,0),1.6),[['rays',{}],['moneybag',{'x':-260,'y':0,'s':1.25}],['moneybag',{'x':260,'y':0,'s':1.25}],['moneybag',{'x':0,'y':0,'s':1.6,'dz':60}],N([[0,0],['dollars',250000]],'$#',190,'good')],[['cc0:coins-handful-1',.1,.5],['cc0:cash-register-cha-ching','fifty',.6]],hit='fifty'),
 sh('and',OFF,mv([-420,300,1250,0,640,0,1250,-4],[-80,300,1000,0,680,0,1250,2],1.3),[['st',{'x':[[0,-420],[.8,-120]],'s':1,'pose':[[0,'walk'],[.8,'hips']],'face':'smug','hold':['moneybag',{'s':.5},'F']}],P('va',270,'cross','flat',flip=1)],[['cc0:bell-ding','steve',.6]],hit='steve'),
 sh("i'll",OFF,mv(c(-30,930,0,760,-14,0),c(0,960,0,400,-2,0),1),[P('st',0,[[0,'stand'],['take','point']],[[0,'smug'],['take','yell']])],[['cc0:stamp-thud','take',.9]],hit='take'),
])
S.append([
 sh(None,SKY,mv([-200,620,1500,0,620,0,1250,-7],[120,620,1250,0,620,0,1250,4],1),[PLN([[0,-330],[1,260]],-620,1.15)],[['cc0:'+W,.03,.9]],hit='flies'),
 sh('a',ST,mv([0,200,1500,0,640,0,1250,3],[0,200,1250,0,720,0,1250,-1],1.5),[PLN([[0,-900],[.7,900],[.75,-900],[1.5,900]],-980,.8,dz=-200),P('st',0,'run','happy',hold=['suitcase',{'s':.45},'F']),N([[0,0],['york',1000]],'#×',240,'cap')],[['cc0:whoosh-short',.1,.8],['cc0:whoosh-short',.75,.8]],hit='york'),
 sh('five',{'place':'street','time':'day'},mv([300,240,1500,0,640,0,1250,-3],[60,240,1250,0,720,0,1250,1],1.4),[['rain',{}],['flag',{'x':-300,'y':0,'s':.8,'kind':'gb','dz':-80}],P('st',60,[[0,'run'],['london','shiver']],[[0,'happy'],['london','worry']]),N([[0,0],['london',500]],'#×',240,'cap')],[['cc0:whoosh-short',.1,.8]],hit='london'),
 sh("that's",{'place':'room','wall':'#7F6BB5','floor':'#3A2E5A'},mv(c(40,900,0,1200,-14,2),c(60,900,0,860,2,0),1.8),[P('st',-150,[[0,'stand'],['shampoo','up']],[[0,'smug'],['shampoo','yell']]),['group',{'x':230,'y':-320,'s':1.3,'at':'shampoo','pop':1,'dz':60,'items':[['bottle',{'x':0,'y':0,'s':'SHAMPOO','col':'#3FC1A5'}]]}],['table',{'x':250,'y':0,'w':340,'h':310,'dz':30}]],[['cc0:pop-large' if 0 else 'cc0:pop-1','shampoo',.9]],hit='shampoo'),
])
S.append([
 sh(None,CAB,mv([-460,600,1400,-260,560,0,1250,-3],[260,600,1300,220,560,0,1250,2],1.6),[CB(),SE(-290),SE(290),SIT('st',-290,'smug'),['arrow',{'a':[330,-1000],'b':[290,-760],'at':'second','dz':40}]],[['cc0:pop-1','second',.6]],hit='second'),
 sh('for',CAB,mv(c(0,560,0,1250,14,3),c(0,580,0,1050,4,0),1),[CB(),SE(-290),SE(290),SIT('st',-290,'happy'),SIT('fr',290,'yell')],[['cc0:success-1','friend',.6]],hit='friend'),
 sh('and',CAB,mv([260,560,1100,200,560,0,1250,0],[260,560,800,240,540,0,1250,0],1.3),[CB(),SE(-290),SE(290),SIT('st',-290,'flat'),['cobweb',{'x':1080,'y':0,'s':1.5,'ui':1,'at':'no'}]],[['cc0:question','no',.7]],hit='friend#2'),
 sh('he#2',AP,mv([-360,300,1250,0,640,0,1250,-4],[60,300,1000,0,680,0,1250,2],1.8),[P('st',-220,[[0,'wave'],['stranger','point']],'happy'),P('sg',230,[[0,'stand'],['stranger','omg']],[[0,'flat'],['stranger','shock']],flip=1,fx=[[0,None],['stranger','shockline']]),['suitcase',{'x':420,'y':0,'s':.7}],B('PARIS?',-60,-1040,at='stranger',pop=1)],[['cc0:pop-2','stranger',.8]],hit='stranger'),
])
S.append([
 sh(None,DK,mv(c(0,640,0,1350,0,0,1450,-10),c(0,640,0,900,0,0,1450,2),1),[['rays',{}],['calendar',{'x':0,'y':-640,'s':1.6,'big':20,'top':'YEARS'}]],[['cc0:page-turn',.05,.8]],hit='later'),
 sh('somebody',OFN,mv([300,320,1160,0,660,0,1250,4],[60,320,950,0,680,0,1250,-2],1.7),[P('bs',-60,[[0,'think'],['math','omg']],[[0,'focus'],['math','shock']]),['table',{'x':200,'y':0,'w':420,'h':300,'dz':50}],['paper',{'x':200,'y':-420,'w':300,'h':230,'head':'BILL','px':90,'rows':2,'dz':70}]],[['cc0:calculator-keys','does',.8]],hit='math'),
 sh('this',OFN,mv(c(-60,930,0,820,-14,0),c(0,960,0,420,-2,0),2),[P('bs',0,[[0,'omg'],['million','yell']],[[0,'worry'],['million','scream']]),N([[0,0],['dollars',1000000]],'-$#',150)],[['cc0:downlifter-2s','million',.6],['cc0:cash-register-cha-ching','dollars',.4]],hit='million'),
 sh('every',DK,mv([-620,640,1200,-360,640,0,1250,0],[620,640,1200,360,640,0,1250,0],.8),[['rays',{}]]+[['moneybag',{'x':x,'y':-60,'s':1.1,'seed':i}] for i,x in enumerate((-700,-350,0,350,700))],[['cc0:coins-clink-sequence','every',.7]],hit='year'),
 sh('so',OFN,mv(c(60,900,0,900,18,3),c(0,940,0,640,4,0),1.7),[P('bs',-80,'eyes','focus'),P('cl',240,'read','focus',flip=1,hold=['paper',{'s':.42,'head':'SEATS','px':90},'both'])],[['cc0:paper-shuffle','check',.8]],hit='seat'),
])
S.append([
 sh(None,CAB,mv([-420,600,1350,-160,560,0,1250,-4],[240,600,1050,230,520,0,1250,2],2.2),[CB(),SE(-290),SE(290),SIT('st',-290,'smug'),['group',{'x':270,'y':-262,'s':1,'dz':10,'items':[['suitcase',{'x':0,'y':0,'s':1.15,'to':'x'}] if 0 else ['suitcase',{'x':0,'y':0,'s':1.15}],['shades',{'x':0,'y':-180,'s':2.1}]]}]],[['cc0:stinger-serious-low',.05,.6],['cc0:question','him',.6]],hit='strange'),
 sh('his',CAB,mv(c(270,560,0,900,-10,2),c(270,520,0,520,0,0),2),[CB(),SE(290),['group',{'x':270,'y':-262,'s':1,'dz':10,'items':[['suitcase',{'x':0,'y':0,'s':1.15}],['shades',{'x':0,'y':-180,'s':2.1}]]}],['text',{'s':'BAG','ui':1,'x':540,'y':330,'px':300,'col':'cap','pop':1,'at':'bag'}]],[['cc0:stamp-thud','bag',.8],['cc0:stamp-thud','bag#2',.8]],hit='rothstein'),
 sh("it's",OFN,mv(c(0,930,0,800,14,0),c(0,960,0,400,2,0),1),[P('bs',0,'omg',[[0,'shock'],['bag','scream']])],[['boom','bag#3',.8]],hit='bag#3'),
 sh('his#3',{'place':'room','wall':'#4F7F6B','floor':'#5A3E26','window':-300,'time':'day'},mv([-260,420,1300,0,600,0,1250,-3],[60,420,1050,0,640,0,1250,2],2),[P('wf',-170,[[0,'cross'],['years','shrug']],[[0,'flat'],['years','smug']]),P('dg',230,'cross','smug',flip=1,s=.82)],[['cc0:stinger-sax-short','years',.6]],hit='years'),
])
S.append([
 sh(None,AP,mv([420,320,1350,60,640,0,1250,4],[100,320,1050,0,660,0,1250,-2],2),[['st',{'x':[[0,-420],['airport',-140]],'s':1,'pose':[[0,'walk'],['airport','stand'],['stop','omg']],'face':[[0,'happy'],['stop','shock']],'hold':['suitcase',{'s':.45},'F']}],P('cl',240,[[0,'stand'],['stop','push']],[[0,'flat'],['stop','angry']],flip=1)],[['boom','stop',.8]],hit='stop'),
 sh('the#2',DK,mv(c(0,640,0,1200,0,0,1450,6),c(0,640,0,880,0,0,1450,-3),1.4),[['rays',{}],['paper',{'x':0,'y':-640,'w':760,'h':430,'head':'TICKET','px':150,'rows':2}],['stamp',{'x':0,'y':-600,'s':'OVER','px':210,'at':'over','r':-10,'dz':30}]],[['cc0:stamp-thud','over',1]],hit='over'),
 sh('and',{'place':'hall'},mv([0,240,1200,0,680,0,1250,-3],[0,240,980,0,720,0,1250,1],1.4),[['stage',{'x':0,'y':0,'w':760,'h':300,'col':'#6B3E20','dz':60}],P('jd',0,[[0,'stand'],['sides','up']],'flat',y=-160,dz=-20),['gavel',{'x':250,'y':-300,'s':.9,'hit':'sides','dz':80}]],[['cc0:impact-wood-light','sides',1]],hit='sides'),
 sh('ten',DK,mv(c(0,420,0,1400,-24,6),c(0,420,0,950,20,-2),1.2),[['rays',{}],['globe',{'x':0,'y':-420,'s':1.5}]]+[PLN([[0,-640],[1.4,640]],y,.42,dz=z) for y,z in ((-860,90),(-560,150),(-240,120))]+[N([[0,0],['flights',10000]],'#',230,'cap')],[['cc0:whoosh-long-2s',.03,.8]],hit='flights'),
 sh('and#2',SKY,mv([-260,620,1300,-60,680,0,1250,-4],[-60,620,980,0,720,0,1250,1],1.4),[P('st',0,[[0,'cross'],['says','think']],[[0,'flat'],['says','sad']])],[['cc0:swell-soft-3s','says',.5]]),
 sh('i',SKY,mv(c(0,930,0,700,-10,0),c(0,960,0,370,0,0),1.6),[P('st',0,[[0,'sad'],['never','cover'],['thing','shrug']],[[0,'sad'],['never','scream'],['thing','sad']],fx=[[0,None],['never','gloom']])],[['cc0:stinger-hit-short','never',.7]],hit='thing'),
])
o=json.load(open(R+F['bo-ticket-s2']+'1.json')); cast=o['cast']
cast.update({'st':{**cast['st'],'s':1.0,'hv':4},'va':{**cast['va'],'s':1.0,'hv':1},'bs':{**cast['bs'],'s':1.0,'hv':5,'c1':'#3A3E4E'},'cl':{**cast['cl'],'hv':0},'fr':{'base':'man','c1':'#E0A92E','skin':3,'hairc':1,'hv':2},'sg':{'base':'man','c1':'#8E6BFF','skin':0,'hairc':4,'hv':6,'top':'hoodie'},
 'wf':{'base':'woman','c1':'#C2322B','skin':0,'hairc':1,'long':2,'hv':0},'dg':{'base':'woman','c1':'#2F6FD0','skin':0,'hairc':6,'long':2,'hv':0},'jd':{'base':'suit','c1':'#17131F','tie':'#F4F6FB','hairc':5,'skin':4,'hv':0,'hat':'bald'}})
D={'mood':'bright','cast':cast,'draw':{'nohook':1}}
if __name__=='__main__': print(save('bo-ticket-s2',S,**D),sum(map(len,S)),'shots')
