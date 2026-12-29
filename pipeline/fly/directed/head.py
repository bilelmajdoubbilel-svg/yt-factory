import json,sys; sys.path.insert(0,'pipeline/fly/directed'); from texts import T
R='/home/user/yt-factory/content/'
F={'hb-dunk-s2':'basketball/dunk-was-illegal/hb-dunk-s','fs-fridge-s2':'football/refrigerator-ring/fs-fridge-s','st-juve-s2':'soccer/juventus-were-pink/st-juve-s','ni-ashburn-s2':'baseball/same-fan-twice/ni-ashburn-s'}
TITLE={'fs-fridge-s2':'The Bears Gave the Ball to a REFRIGERATOR #shorts','st-juve-s2':'You Know This PINK Team. Just Not Like This #shorts'}
SRC={'hb-dunk-s2':['Two days after the final, the official reasons, the hook shot (MEL Magazine): https://melmagazine.com/en-us/story/why-was-the-slam-dunk-banned','The Lew Alcindor rule, what coach Wooden told him (Mental Floss): https://www.mentalfloss.com/sports/basketball/brief-history-slam-dunk'],
'fs-fridge-s2':['The elevator, 200 pounds in sixth grade (Clemson Tigers): https://clemsontigers.com/clemson-vault-william-the-refrigerator-perry/','The one-yard touchdown and Walter Payton (AJC): https://www.ajc.com/sports/football/priceless-super-bowl-moments-give-the-big-man-the-ball/dDmZOPzcgqRzv1HcqdF8fP'],
'st-juve-s2':['Short of money, their mother made the first shirts (LeftLion, see above). Most Italian titles of any club (Wikipedia): https://en.wikipedia.org/wiki/List_of_Juventus_FC_records_and_statistics'],'ni-ashburn-s2':['The stretcher, the free game, the clubhouse, what the grandchild asked (Now I Know): https://nowiknow.com/baseballs-unluckiest-fan/']}
TEMPO={'fs-fridge-s2':1.15,'hb-dunk-s2':1.08}
SUM={'st-juve-s2':'Juventus began in Turin in 1897 and played in pink shirts with a black tie. The shirts wore out and faded, so an English teammate, Savage, wrote home to Nottingham for new ones. A box of black and white stripes came back, as the story is told.','fs-fridge-s2':"William 'The Refrigerator' Perry got his name in an elevator at Clemson. One of his own coaches in Chicago called him a wasted draft pick. Then he scored in Super Bowl XX, the heaviest player ever to do it, and got a size 25 ring.",'hb-dunk-s2':'College basketball banned the dunk after the 1966-67 season, when Lew Alcindor had just gone 30-0 with UCLA. The bosses spoke of danger and of skill, the newspapers of the Lew Alcindor rule. It came back for 1976-77. By then he was Kareem Abdul-Jabbar.','ni-ashburn-s2':'On 17 August 1957 a foul ball by Philadelphia\'s Richie Ashburn broke Alice Roth\'s nose. She was on the stretcher when he fouled off the next pitch and hit her again. He visited her and they became friends.'}
def save(id,scenes,**k):
    d=json.load(open(R+F[id]+'1.json')); p=R+F[id]+'2.json'
    try: old=json.load(open(p))
    except Exception: old={}
    for x in ('recording','shape'): d.pop(x,None)
    d['id']=id; d['title']=TITLE.get(id,d['title']); d['sources']+=SRC[id]; d['summary']=SUM[id]; d['test']='directed-january'; d['shape']=8; d['keep_recording']=True
    for x in ('recording','shape'):
        if x in old: d[x]=old[x]
    if id in TEMPO and 'recording' in d: d['recording']['tempo']=TEMPO[id]
    d.update(k); d['scenes']=[{'type':'toon','narration':n,'shots':s} for n,s in zip(T[id],scenes)]
    assert len(scenes)==len(T[id]); json.dump(d,open(p,'w'),indent=1,ensure_ascii=False); return p
