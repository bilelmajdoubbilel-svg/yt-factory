import json,sys; sys.path.insert(0,'/tmp/directed'); from texts import T
R='/home/user/yt-factory/content/'
F={'bo-coke-s2':'business/eight-thousand-angry-calls-a-day/bo-coke-s','bo-google-s2':'business/he-could-buy-google/bo-google-s','mr-chair-s2':'chess/two-dead-flies-in-the-lamp/mr-chair-s','mr-jeans-s2':'chess/thrown-out-for-his-trousers/mr-jeans-s','bc-job-s2':'sportsgames/he-sent-his-game-results-to-a-real-club/bc-job-s','bc-quit-s2':'sportsgames/he-rage-quit-and-lost-his-sponsor/bc-quit-s'}
TITLE={}
SRC={'bo-coke-s2':["The bank vault, 'I've never been as confident', Pepsi's day off, the sewer drains, the news in the middle of TV shows (HISTORY, see above)","The letter to 'Chief Dodo', the autograph, 1,000 dollars of old Coke, 900 bottles (The Coca-Cola Company, see above)"],
'bo-google-s2':["Weeks of tests side by side, 'couldn't see much difference', three or four people, hundreds of engineers, 'the green light to invest' (Internet History Podcast, George Bell himself): https://www.internethistorypodcast.com/?p=947","Six friends in a burrito shop, bankrupt in 2001 (Wikipedia, see above)"],
'mr-chair-s2':["The juice tested by the KGB, the X-ray with a small loop that was gone in the second one, the engineer and the two flies (ChessBase): https://en.chessbase.com/newsroom/post/50-years-ago-secret-weapons"],
'mr-jeans-s2':["The lunch meeting, the shoes, 'I'll change tomorrow', the nicer weather (ESPN, see above)","The final at 3.5 to 3.5 and his idea to share the title (NZ Herald): https://nzherald.co.nz/sport/magnus-carlsen-what-the-worlds-greatest-chess-player-did-next/ZWONNA4SFBECLDRSQZ3IIXEBVQ","The first shared world title, jeans on every remaining day (Chess.com): https://www.chess.com/news/view/2024-fide-world-rapid-blitz-chess-championship-13-things-we-learned"],
'bc-job-s2':["His work in a hospital, the call after 15 minutes, the invitation for Saturday (Index.hr): https://www.index.hr/clanak.aspx?id=2140854","Five wins in six games, from 13th to sixth, the first sponsor, the day at the post office, the owners' answer, the medical school (GiveMeSport): https://www.givemesport.com/87971154-football-manager-meet-the-man-given-a-job-at-the-club-he-managed-on-the-game"],
'bc-quit-s2':["Nearly a million viewers, the sponsor in his living room, 'I ain't paying him a cent', 'Where'd your car go, dad?' (Hagerty): https://hagerty.com/media/?p=45549"]}
SUM={'bo-coke-s2':"In 1985 Coca-Cola replaced its old recipe because a new one won the taste tests. After 8,000 angry calls a day and 79 days the old Coke came back.",
'bo-google-s2':"In 1999 George Bell of Excite could have bought Google for 750,000 dollars. He said no, and he still explains why he thinks it was a good decision.",
'mr-chair-s2':"At the world championship of 1972 the chairs of Boris Spassky and Bobby Fischer were X-rayed and the lamps opened. All that was found: two flies.",
'mr-jeans-s2':"In December 2024 Magnus Carlsen left the world championship because he would not change his jeans at once. Two days later the rule was changed, and he came back in jeans.",
'bc-job-s2':"Andrej Pavlovi\u0107 won ten titles with FK Be\u017eanija in Football Manager and wrote to the real club. Fifteen minutes later his phone rang.",
'bc-quit-s2':"In April 2020 NASCAR driver Bubba Wallace quit a virtual race on live TV. The company on the hood of his car dropped him right away."}
def save(id,scenes,**k):
    d=json.load(open(R+F[id]+'1.json')); p=R+F[id]+'2.json'
    try: old=json.load(open(p))
    except Exception: old={}
    d.pop('recording',None)
    d['id']=id; d['title']=TITLE.get(id,d['title']); d['sources']=d['sources']+SRC[id]; d['summary']=SUM[id]; d['shape']=8; d['directed']=True
    if 'recording' in old: d['recording']=old['recording']
    d.update(k); d['scenes']=[{'type':'toon','narration':n,'shots':s} for n,s in zip(T[id],scenes)]
    assert len(scenes)==len(T[id]); json.dump(d,open(p,'w'),indent=1,ensure_ascii=False); return p
