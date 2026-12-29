import json,sys; sys.path.insert(0,'/tmp/w/d6'); from texts import T
R='/home/user/yt-factory/content/'
F={'bo-crab-s2':'business/the-crab-that-almost-ate-a-company/bo-crab-s','bo-ticket-s2':'business/one-ticket-for-ten-thousand-flights/bo-ticket-s','mr-deepblue-s2':'chess/the-computer-bug-that-scared-kasparov/mr-deepblue-s','mr-toilet-s2':'chess/locked-out-of-his-own-toilet/mr-toilet-s','bc-final-s2':'sportsgames/the-screen-that-showed-his-penalties/bc-final-s','bc-gran-s2':'sportsgames/from-the-bedroom-to-le-mans/bc-gran-s'}
TITLE={'mr-deepblue-s2':'The Chess Move Nobody Understood for 15 YEARS #shorts','bc-gran-s2':'His Race Car Was Made of WOOD. Then He Drove a Real One. #shorts'}
SRC={'bo-crab-s2':["20 percent expected and up to 40 percent more guests, the shrimp as a permanent offer in 2023, 'I'm going to stop eating lobster' (ABC7 / CNN, see above)"],
'bo-ticket-s2':["1,000 trips to New York, 500 to 600 to London, the shampoo (ABC News): https://abcnews.com/blogs/headlines/2012/05/extreme-frequent-fliers-sue-american-airlines-over-loss-of-unlimited-lifetime-ticket","The passenger 'Bag Rothstein', and that the names were tolerated for years (The Points Guy, see above)","'I wish I'd never bought the thing', the stranger at the airport (The Hustle, see above)","The price he paid, stopped at the airport in December 2008, the ruling of 2011 and the later settlement (Wikipedia): https://en.wikipedia.org/wiki/AAirpass"],
'mr-deepblue-s2':[],
'mr-toilet-s2':["The committee found the number exaggerated and closed the bathrooms anyway, the hour on the clock, the playoff, no proof of cheating (Wikipedia, see above)"],
'bc-final-s2':["2-0 in the first game, the raised hand nobody noticed, EA: the players knew the screen could show it (SPORTbible, see above)","His only message and the zipped mouth on his profile (VGC, see above)"],
'bc-gran-s2':["The wooden cockpit in his room, the neighbors' PlayStation, the store, five hours a day, the best lap on the last night, the 'press start' jokes (The Ringer): https://www.theringer.com/2023/08/24/movies/jann-mardenborough-career-true-story-gran-turismo-movie"]}
SUM={'bo-crab-s2':"In 2003 Red Lobster offered endless crab and lost 3.3 million dollars in seven weeks. Twenty years later it made endless shrimp permanent, and an owner lost another 11 million.",
'bo-ticket-s2':"In the 1980s American Airlines sold unlimited first-class tickets for life. Steve Rothstein used his more than 10,000 times, once for a sandwich, until the airline took it back in 2008.",
'mr-deepblue-s2':"In 1997 the computer Deep Blue moved a rook for no reason, and it bothered Garry Kasparov for the rest of the match. Fifteen years later one of its builders explained that move.",
'mr-toilet-s2':"At the world championship of 2006 the bathrooms were locked after a complaint about Vladimir Kramnik. He refused to play, lost a game without a move, and still won the title.",
'bc-final-s2':"In the FIFA eWorld Cup final of 2023 Mark11's controller was visible on the big screen during the penalty shootout. He lost, and the result stood.",
'bc-gran-s2':"Jann Mardenborough practised in a race car he built from wood in his room. In 2011 he beat over 90,000 players in GT Academy, and two years later finished third in his class at Le Mans."}
VOICE={'bo-crab-s2':'boardroom','bo-ticket-s2':'boardroom','mr-deepblue-s2':'gambit','mr-toilet-s2':'gambit','bc-final-s2':'couch','bc-gran-s2':'couch'}
TEMPO={'bo-ticket-s2':1.08,'bo-crab-s2':1.07,'mr-deepblue-s2':1.12,'bc-final-s2':1.04}
def save(id,scenes,**k):
    d=json.load(open(R+F[id]+'1.json')); p=R+F[id]+'2.json'
    try: old=json.load(open(p))
    except Exception: old={}
    d.pop('recording',None)
    if id=='bc-gran-s2': d['sources'][0]=d['sources'][0].replace('the 2013 Le Mans podium','third in class at Le Mans 2013').replace('never on a racetrack before, ','')
    d['id']=id; d['title']=TITLE.get(id,d['title']); d['sources']=d['sources']+SRC[id]; d['summary']=SUM[id]; d['shape']=8; d['keep_recording']=True; d['directed']=True
    if 'recording' in old: d['recording']=old['recording']
    if id in TEMPO and 'recording' in d: d['recording']['tempo']=TEMPO[id]
    d.update(k); d['scenes']=[{'type':'toon','narration':n,'shots':s} for n,s in zip(T[id],scenes)]
    assert len(scenes)==len(T[id]); json.dump(d,open(p,'w'),indent=1,ensure_ascii=False); return p
