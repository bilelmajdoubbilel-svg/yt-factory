import json,sys; sys.path.insert(0,'/tmp/w/d8'); from texts import T
R='/home/user/yt-factory/content/'
F={'bo-jet-s2':'business/the-student-who-wanted-his-fighter-jet/bo-jet-s','bo-hoover-s2':'business/the-vacuum-with-two-free-flights/bo-hoover-s','mr-turk-s2':'chess/the-robot-that-beat-napoleon/mr-turk-s','mr-sisters-s2':'chess/he-planned-three-geniuses/mr-sisters-s','bc-nopass-s2':'sportsgames/the-champion-who-never-threw/bc-nopass-s','bc-clown-s2':'sportsgames/the-world-champion-and-the-clown-show/bc-clown-s'}
TITLE={}
SRC={'bo-jet-s2':["16.8 million cans, five investors, the check that came back with a coupon for free soda, 'I just want a plane' (Mental Floss): https://www.mentalfloss.com/history/law/pepsi-harrier-jet-lawsuit-history","The question to the Pentagon, 'it was meant to be a joke' (Salon): https://www.salon.com/2022/11/19/pepsi-wheres-my-jet-netflix-pepsi-point-scandal","A settlement he turned down, 'Just Kidding' (Netflix): https://www.netflix.com/tudum/articles/leonard-v-pepsico"],
'bo-hoover-s2':["'You must be an idiot', the trailer full of manure in front of the van (Now I Know): https://nowiknow.com/the-marketing-stunt-that-vacuumed-up-a-whole-company","'It made no logical sense', the cheapest vacuum bought and sold again, 220,000 flew, 13 days, 'at least I don't have to walk home' (Today I Found Out, see above)"],
'mr-turk-s2':["The doors, the gears that did nothing, the sliding seat, the candle, 'check' out of the fire (HISTORY, see above)","The smoke through the turban, the hot day in Baltimore in 1827, the two boys on a roof, the newspaper nobody believed (Wikipedia, see above)"],
'mr-sisters-s2':["'Not about love but about the pedagogical experiment' (Deseret News): https://www.deseret.com/1992/12/25/19023258/father-of-3-prodigies-says-chess-genius-can-be-taught","The drawer and 'Let's play!' (The Chronicle of Higher Education): https://www.chronicle.com/article/Bringing-Up-Genius/234061","The pillow in the chess club, 400 great minds studied, the win over Kasparov (Everything Everywhere): https://everything-everywhere.com/the-incredible-polgar-sisters/","'I had a headache', 'never won against a healthy man', Kasparov's words about women (All That's Interesting, see above)"],
'bc-nopass-s2':["The cheapest left-handed player, two real passes in his career, better numbers than Tom Brady (Washington Commanders): https://www.commanders.com/news/tress-way-quarterback-madden-bowl-title-raidel-joke-brito","The belt with more than 700 crystals (ESPN): https://www.espn.com/esports/story/_/id/29184866"],
'bc-clown-s2':["'Amazingly bad luck', 'they can't even control their own game', uninstalling the game to free up space, the win of the other car (PC Gamer): https://pcgamer.com/f1-champ-max-verstappen-ragequits-virtual-le-mans-race-calls-it-a-clown-show","Seven cars at 5.30 in the morning, the rule of four, 'if I go to Vegas and go to the casino' (Motor Sport Magazine, see above)"]}
SUM={'bo-jet-s2':"In 1996 a Pepsi ad showed a fighter jet for seven million points. A student found out that points cost ten cents, sent a check for 700,000 dollars, and ended up in court.",
'bo-hoover-s2':"In 1992 Hoover gave two free flights to America to everybody who spent 100 pounds. 300,000 people came, and one angry customer kept a Hoover van for 13 days.",
'mr-turk-s2':"The Mechanical Turk beat Napoleon and Benjamin Franklin at chess. A real player sat inside, in the dark, with a candle. How the most famous robot of its time worked.",
'mr-sisters-s2':"L\u00e1szl\u00f3 Polg\u00e1r wanted to prove that geniuses are made, not born. His three daughters became some of the best chess players in history.",
'bc-nopass-s2':"Raidel 'Joke' Brito won the Madden Bowl of 2020 with a punter as his quarterback and without one single pass in the whole tournament.",
'bc-clown-s2':"In January 2023 Max Verstappen led the virtual 24 Hours of Le Mans until his car was disconnected. He called it a clown show, quit, and his own team won with the other car."}
def save(id,scenes,**k):
    d=json.load(open(R+F[id]+'1.json')); p=R+F[id]+'2.json'
    try: old=json.load(open(p))
    except Exception: old={}
    d.pop('recording',None)
    d['id']=id; d['title']=TITLE.get(id,d['title']); d['sources']=d['sources']+SRC[id]; d['summary']=SUM[id]; d['shape']=8; d['directed']=True
    if 'recording' in old: d['recording']=old['recording']
    d.update(k); d['scenes']=[{'type':'toon','narration':n,'shots':s} for n,s in zip(T[id],scenes)]
    assert len(scenes)==len(T[id]); json.dump(d,open(p,'w'),indent=1,ensure_ascii=False); return p
