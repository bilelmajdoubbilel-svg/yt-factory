import subprocess as s,json,sys; sys.path.insert(0,'/tmp/directed'); from head import *
r='/home/user/yt-factory'; g=lambda *a:s.run(['git','-C',r,*a],capture_output=True)
g('fetch','-q','origin','+voice-five:refs/remotes/origin/voice-five')
for id in T:
    p='content/'+F[id]+'2.json'; b=json.loads(g('show','origin/voice-five:'+p).stdout); rec=b.get('recording')
    if not rec: print(id,'no recording yet'); continue
    d=p.rsplit('/',1)[0]
    for k in ('audio','words'): open(f'{r}/{d}/{rec[k]}','wb').write(g('show',f'origin/voice-five:{d}/{rec[k]}').stdout)
    x=json.load(open(r+'/'+p)); x['recording']=rec
    if id in TEMPO: rec['tempo']=TEMPO[id]
    json.dump(x,open(r+'/'+p,'w'),indent=1,ensure_ascii=False)
    print(id,rec, s.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f"{r}/{d}/{rec['audio']}"],capture_output=True,text=True).stdout.strip())
