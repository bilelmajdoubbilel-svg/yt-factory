import json,sys; sys.path.insert(0,'/tmp/w/d8'); from head import F
E={'bo-jet-s2':[["st",{"x":-150,"s":.94,"pose":"arms","face":"yell"}],["jet",{"x":175,"y":-330,"s":.62}]],
'bo-hoover-s2':[["fa",{"x":-170,"s":.94,"pose":"cross","face":"smug"}],["trailer",{"x":170,"y":-210,"s":.6}]],
'mr-turk-s2':[["automaton",{"x":175,"y":0,"s":.92}],["na",{"x":-190,"s":.94,"pose":"omg","face":"shock"}]],
'mr-sisters-s2':[["la",{"x":-170,"s":.94,"pose":"point","face":"smug"}],["s1",{"x":190,"s":.94,"pose":"arms","face":"yell"}]],
'bc-nopass-s2':[["jo",{"x":-150,"s":.94,"pose":"arms","face":"yell"}],["ball",{"x":185,"y":-400,"size":95,"kind":"football"}],["cross",{"x":185,"y":-400,"size":130}]],
'bc-clown-s2':[["mv",{"x":-150,"s":.94,"pose":"omg","face":"yell"}],["monitor",{"x":185,"y":-250,"s":.8,"show":"lose"}]]}
for i,v in E.items():
    p='/home/user/yt-factory/content/'+F[i]+'2.json'; d=json.load(open(p)); d['thumbnail']['items']=v; json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
