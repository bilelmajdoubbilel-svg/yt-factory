"""silent stand-in recordings (200 words a minute) so the pictures can be checked before the real voice arrives"""
import sys,json,re,subprocess; sys.path.insert(0,'/tmp/directed'); from head import *
r='/home/user/yt-factory/content/'
for id in sys.argv[1:]:
    p=r+F[id]+'2.json'; d=p.rsplit('/',1)[0]; x=json.load(open(p)); t=0; W=[]
    for s in T[id]:
        for w in re.sub(r'\{[^|}]*\|([^}]*)\}',r'\1',s).split():
            W.append([round(t,2),w]); t+=.13+.032*len(w)+(.12 if w[-1] in '.!?' else .05 if w[-1] in ',:' else 0)
        t+=.1
    a=f'{id}.fake.mp3'; subprocess.run(['ffmpeg','-v','error','-y','-f','lavfi','-i','sine=frequency=220:sample_rate=24000','-t',str(t+.3),'-af','volume=0.3',f'{d}/{a}'],stdin=subprocess.DEVNULL)
    json.dump(W,open(f'{d}/{id}.fake.words.json','w')); x['recording']={'audio':a,'words':f'{id}.fake.words.json','tempo':1.0}; json.dump(x,open(p,'w'),indent=1,ensure_ascii=False); print(id,round(t,1),len(W))
