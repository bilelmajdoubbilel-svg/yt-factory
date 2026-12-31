import json,sys,os; sys.path.insert(0,'/tmp/w/d9'); from texts import T
R='/home/user/yt-factory/content/'
F={'sc-butter-s1':'fortnite/the-man-who-tested-the-computers/sc-butter-s1','bg-teacher-s1':'dota2/the-students-who-beat-their-teacher/bg-teacher-s1'}
META={'sc-butter-s1':dict(channel='fortnite',title="He Tested the COMPUTERS. Then He Had to Play the Pros. #shorts",
 summary="Robert 'Butter' Van Lingen was a local volunteer who tested the computers for Epic's Secret Skirmish in February 2019. A pro dropped out, Epic called him, and he played with the best.",
 tags=["fortnite","fortnite story","secret skirmish","butter fortnite","esports stories","gaming stories","fortnite competitive","underdog"],
 sources=["The call for local players, four days of rehearsals, the free meals and the hotel, faking sleep, the email read in the middle of the night, the call at 11 a.m., the first duel, one point and 46th place, more than a third of the lobby without a point (ESPN): https://africa.espn.com/esports/story/_/id/26050063/from-stand-skirmish-butter-slides-fortnite-lore",
 "A volunteer who had been testing the computers, invited to fill an empty spot (Hotspawn): https://www.hotspawn.com/fortnite/news/fortnite-secret-skirmish-event-recap",
 "The prize pool of 500,000 dollars (Dexerto): https://www.dexerto.com/fortnite-battle-royale/epic-games-announce-last-minute-changes-fortnite-secret-skirmish-schedule-prize-poo-360733/"],
 thumbnail={"words":[["TESTER","white"],["VS. PROS","yellow"]],"colors":["#7A3FC2","#180632"],"items":[["bu",{"x":-150,"s":.94,"pose":"omg","face":"shock"}],["monitor",{"x":190,"y":-250,"s":.85,"show":"aim"}]]}),
'bg-teacher-s1':dict(channel='dota2',title="They Beat Their Own TEACHER. At the World Championship. #shorts",
 summary="CDEC started as the youth team of LGD. In 2015 it reached The International through the wild card, beat LGD 2-0 and came second, one place above its old teacher.",
 tags=["dota 2","cdec","lgd gaming","the international 2015","ti5","underdog","esports stories","gaming stories"],
 sources=["The youth team of LGD, the split in October 2014, 6-0 in the qualifier's group stage and still no ticket, the wild card, the 2-0 against Evil Geniuses, the lost final (Wikipedia, CDEC Gaming): https://en.wikipedia.org/wiki/CDEC_Gaming",
 "Students against teachers, 2-0 in about 35 minutes a game (GosuGamers): https://www.gosugamers.net/dota2/news/32098-cdec-and-eg-secure-top-three-at-ti5",
 "The first wild card team in a grand final (PC Gamer): https://www.pcgamer.com/the-international-2015-the-best-of-day-five",
 "Cloud9, LGD and Evil Geniuses in the upper bracket, the final 3-1 (AFK Gaming): https://afkgaming.com/archive/articles/ti5-upsets-wildcards-and-a-6-million-dollar-echo-slam-as-na-dota-finally-comes-of-age",
 "The pot of 18.4 million dollars, 2,856,590 dollars for second place, LGD third, four teams for two wild card spots (Wikipedia): https://en.wikipedia.org/wiki/The_International_2015",
 "The ten invited teams, LGD among them (Inquirer Esports): https://esports.inquirer.net/6762/the-international-5-invites-are-here"],
 thumbnail={"words":[["STUDENTS","white"],["BEAT TEACHER!","yellow"]],"colors":["#2F6FD0","#07193C"],"items":[["s1",{"x":-170,"s":.94,"pose":"arms","face":"yell"}],["te",{"x":190,"s":.94,"pose":"omg","face":"shock"}]]})}
def save(id,scenes,**k):
    p=R+F[id]+'.json'; os.makedirs(os.path.dirname(p),exist_ok=True)
    try: old=json.load(open(p))
    except Exception: old={}
    d={'format':'short','id':id,**META[id],'shape':8,'directed':True}
    if 'recording' in old: d['recording']=old['recording']
    d.update(k); d['scenes']=[{'type':'toon','narration':n,'shots':s} for n,s in zip(T[id],scenes)]
    assert len(scenes)==len(T[id]),(len(scenes),len(T[id])); json.dump(d,open(p,'w'),indent=1,ensure_ascii=False); return p
