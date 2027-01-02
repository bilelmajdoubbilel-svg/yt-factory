import json,sys,os; sys.path.insert(0,'/tmp/w/d10'); from texts import T
R='/home/user/yt-factory/content/'
F={'bo-pluto-s1':'business/news-pluto-free/bo-pluto-s1','mr-sitter-s1':'chess/news-carlsen-babysitter/mr-sitter-s1','bc-gta-s1':'sportsgames/news-verstappen-gta/bc-gta-s1'}
META={'bo-pluto-s1':dict(channel='business',title="Disney Just LOST Its Dog. On New Year's Day! #shorts",
 summary="On 1 January 2027 the 1931 cartoon in which Pluto got his name became free for everybody in the United States. What that means, why it took 95 years, and the trap that stays: the brand. As of 2 January 2027.",
 tags=["disney","pluto","public domain","public domain day 2027","copyright","business story","mickey mouse","business shorts"],
 sources=["'The Moose Hunt', the cartoon that first names Pluto, in the public domain since 1 January 2027, anyone may reuse it for financial gain (CBS News): https://www.cbsnews.com/news/notable-works-public-domain-list-2027/",
 "He speaks in that cartoon, 'Kiss me!' (Wikipedia): https://en.wikipedia.org/wiki/The_Moose_Hunt",
 "Only the 1931 version is free, later versions stay protected, Disney keeps the trademarks (The Disney Scoop): https://thedisneyscoop.com/moose-hunt-pluto-first-cartoon-public-domain-january-1",
 "95 years, the 20 years added in 1998, a trademark can last forever and stops only what misleads buyers (Copyright Lately): https://copyrightlately.com/public-domain-2027/",
 "Disney was a prominent supporter of the longer term, and the nickname 'Mickey Mouse Protection Act' (Duke University): https://cspd.law.duke.edu/mickey/",
 "The trailer of a horror film with the 1928 Mickey on 1 January 2024 (Entertainment Weekly on Yahoo): https://au.news.yahoo.com/mickey-mouse-unveiled-masked-killer-191107803.html",
 "The first Goofy, from 1932, follows in 2028 (Diverse Tech Geek): https://www.diversetechgeek.com/10-major-cartoon-characters-public-domain-2024-2034/",
 "75 years after 1931 would have been 1 January 2007: our own math."],
 thumbnail={"words":[["DISNEY LOST","white"],["ITS DOG!","yellow"]],"colors":["#2F6FD0","#0A1636"],"items":[["bs",{"x":-190,"s":.94,"pose":"omg","face":"scream"}],["dog",{"x":105,"y":-250,"s":.8,"col":"#F4F6FB"}]]}),
'mr-sitter-s1':dict(channel='chess',title="Magnus Carlsen Told the Officials They Need a BABYSITTER #shorts",
 summary="World Blitz Championship in Istanbul, 30 December 2026: Magnus Carlsen was furious about two extra seconds a move in the deciding game, and won it thanks to them. Then he took his tenth blitz title.",
 tags=["chess","magnus carlsen","world blitz championship","armageddon chess","blitz chess","chess story","chess news","yu yangyi"],
 sources=["'You guys have to be babysat', 'This is insane!', four draws, 2:28 against 2:59, 41 moves, 23 seconds left, 82 extra seconds, the technical meeting before the tournament that he should have attended, the tenth title (World Chess): https://worldchess.com/news/carlsen-wins-world-blitz-2026-babysitter",
 "'You guys have to be babysat every single time', the semifinal and the final (ChessBase): https://en.chessbase.com/post/world-rapid-blitz-2026-open-5",
 "'It was announced, it was published', the extra time helps Black too much (Chess Herald): https://chessherald.com/articles/carlsen-wins-tenth-world-blitz-as-faulty-draw-claim-mars-bodhana-final/",
 "The tenth blitz title, 2.5-0.5 in the final (FIDE): https://www.fide.com/fide-world-blitz-championship-2026-magnus-carlsen-makes-it-ten-as-bodhana-sivanandan-reaches-the-womens-world-blitz-final-at-just-11/",
 "2:28 is 148 seconds, plus 82 extra seconds, minus the 23 left, makes 207 used: our own math."],
 thumbnail={"words":[["GET A","white"],["BABYSITTER!","yellow"]],"place":"chesshall","colors":["#8A4B22","#1E0D05"],"items":[["mc",{"x":-150,"s":.94,"pose":"point","face":"yell"}],["of",{"x":200,"s":.86,"pose":"omg","face":"shock","flip":1}]]}),
'bc-gta-s1':dict(channel='sportsgames',title="He Played GTA 6 for 40 HOURS. Then He Won an F1 Race! #shorts",
 summary="Max Verstappen said he played GTA VI for about 40 hours over the Las Vegas Grand Prix weekend in November 2026, and won the race from first place on the grid.",
 tags=["max verstappen","gta 6","formula 1","las vegas grand prix","lando norris","sim racing","gaming story","f1 shorts"],
 sources=["40 hours during the race weekend, 'in the evening and in the morning', 'I can't go out anyways', from first on the grid to the win (Crash.net): https://www.crash.net/f1/news/1110876/1/max-verstappen-played-gta-6-40-hours-and-still-won-las-vegas-gp",
 "The game came out on the Thursday before the race (OutKick, Fox News): https://www.foxnews.com/outkick-sports/max-verstappen-played-obscene-amount-gta-vi-still-won-las-vegas-grand-prix",
 "He skips most story scenes, 'too boring', Lando Norris second (GTA BOOM): https://www.gtaboom.com/max-verstappen-played-40-hours-of-gta-6-and-still-won-the-las-vegas-grand-prix-35e2",
 "35 lead changes, 'I remember winning one like this when I was playing on Mario Kart', Norris second (ESPN): https://www.espn.co.uk/racing/story/_/id/50560262/max-verstappen-wins-las-vegas-grand-prix-3rd-4-years",
 "The computer race until 3 a.m. before the Hungarian Grand Prix of 2024, the collision with Lewis Hamilton, Helmut Marko on no more races that late; Verstappen says it was never a ban (Motorsport.com): https://www.motorsport.com/f1/news/verstappen-not-banned-from-late-night-sim-racing/10638671/",
 "Norris was not allowed to play it when he was younger (PlayGTA6): https://playgta6.co.uk/lando-norris-gta-6/"],
 thumbnail={"words":[["40 HOURS","yellow"],["OF GTA 6?!","white"]],"colors":["#7A2FC2","#14052E"],"items":[["vr",{"x":-150,"s":.94,"pose":"omg","face":"tired"}],["gamepad",{"x":170,"y":-420,"s":.8}]]})}
def save(id,scenes,**k):
    p=R+F[id]+'.json'; os.makedirs(os.path.dirname(p),exist_ok=True)
    try: old=json.load(open(p))
    except Exception: old={}
    d={'format':'short','id':id,**META[id],'shape':8,'directed':True}
    if 'recording' in old: d['recording']=old['recording']
    d.update(k); d['scenes']=[{'type':'toon','narration':n,'shots':s} for n,s in zip(T[id],scenes)]
    assert len(scenes)==len(T[id]),(len(scenes),len(T[id])); json.dump(d,open(p,'w'),indent=1,ensure_ascii=False); return p
