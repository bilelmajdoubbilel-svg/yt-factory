import json,sys; sys.path.insert(0,'/tmp/directed'); from texts import T
R='/home/user/yt-factory/content/'
F={'hb-lin-s2':'basketball/couch-beats-kobe/hb-lin-s','fs-allen-s2':'football/one-thousand-emails/fs-allen-s','st-volcano-s2':'soccer/volcano-transfer/st-volcano-s','ni-mitchell-s2':'baseball/girl-struck-out-ruth/ni-mitchell-s','ti-kane-s2':'hockey/goal-nobody-saw/ti-kane-s'}
TITLE={}
SRC={'hb-lin-s2':["Security asking whether he was a trainer, Kobe's 'I have no idea what you guys are talking about', Houston's 'We should have kept him', the numbers ironed on by hand, still on his brother's couch when the article was written (Sports Illustrated Vault, see above)"],
'fs-allen-s2':["The college nearby, two inches and 58 pounds, '6-1, 170?' and 'Yeah, we got our guy. Good luck.' (ESPN, see above)"],
'st-volcano-s2':["Eight goals by all Blackburn forwards, the chairman's doubt about Polish scorers, the friend at Dortmund, 'my first choice' (Sky Sports, see above)","Five goals in nine minutes after coming off the bench (ESPN): https://www.espn.com/soccer/bayern-munich/story/2625497/bayern-robert-lewandowski-scores-five-in-nine-minutes"],
'ni-mitchell-s2':["'Too delicate', each pitch, the ball the umpire had to check, 'better hitters than them couldn't hit me', and the doubts (Smithsonian Magazine): https://www.smithsonianmag.com/history/the-woman-who-maybe-struck-out-babe-ruth-and-lou-gehrig-4759182/"],
'ti-kane-s2':["The reward and the FBI's offer to help (CBS News Chicago): https://www.cbsnews.com/chicago/news/search-for-stanley-cup-winning-puck-gets-help-from-fbi","The puck still missing in 2020 (Yahoo Sports): https://sports.yahoo.com/ever-wonder-where-puck-patrick-155830605.html"]}
SUM={'hb-lin-s2':"In February 2012 Jeremy Lin, let go by two teams in December, slept on couches in New York. A week after his first big game he scored 38 points against Kobe Bryant's Lakers, and went back to his brother's couch.",
'fs-allen-s2':"Josh Allen left school without one offer, grew at a tiny college and wrote to more than 1,000 coaches. Two schools offered, one took it back, Wyoming stayed. He was the NFL's Most Valuable Player for 2024.",
'st-volcano-s2':"In 2010 Blackburn had invited a young striker from Poland. The ash of an Icelandic volcano cancelled his flight, he signed for Dortmund instead, and became FIFA's best player of the year, twice.",
'ni-mitchell-s2':"On 2 April 1931 Jackie Mitchell, 17, struck out Babe Ruth and Lou Gehrig one after the other in Chattanooga. Some still call it a show. She never did.",
'ti-kane-s2':"In 2010 Patrick Kane scored the goal that won the Stanley Cup, and almost nobody saw the puck go in. The video proved him right. The puck itself has been missing ever since."}
VOICE={'hb-lin-s2':'narrator','fs-allen-s2':'sideline','st-volcano-s2':'terrace','ni-mitchell-s2':'bleacher','ti-kane-s2':'rinkside'}
TEMPO={'hb-lin-s2':1.08,'fs-allen-s2':1.08}
def save(id,scenes,**k):
    d=json.load(open(R+F[id]+'1.json')); p=R+F[id]+'2.json'
    try: old=json.load(open(p))
    except Exception: old={}
    d.pop('recording',None)
    d['id']=id; d['title']=TITLE.get(id,d['title']); d['sources']+=SRC[id]; d['summary']=SUM[id]; d['test']='directed-january'; d['shape']=8; d['keep_recording']=True
    if 'recording' in old: d['recording']=old['recording']
    if id in TEMPO and 'recording' in d: d['recording']['tempo']=TEMPO[id]
    d.update(k); d['scenes']=[{'type':'toon','narration':n,'shots':s} for n,s in zip(T[id],scenes)]
    assert len(scenes)==len(T[id]); json.dump(d,open(p,'w'),indent=1,ensure_ascii=False); return p
