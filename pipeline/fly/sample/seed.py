import json,sys; sys.path.insert(0,'/tmp/w/smp'); from text import N
d=json.load(open('/home/user/yt-factory/content/hockey/first-goalie-mask/ti-plante-s1.json'))
d['id']='ti-coward-s1'; d['title']='Everyone Called Him a Coward. Then They Copied Him #shorts'; d.pop('recording',None)
d['scenes']=[{'type':'toon','narration':n,'shots':[{'bg':'rink','items':[]}]} for n in N]
import os; p=sys.argv[1]; os.makedirs(os.path.dirname(p),exist_ok=True); json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
import re; print(sum(len(re.sub(r'\{[^|]*\|([^}]*)\}',r'\1',n).split()) for n in N))
