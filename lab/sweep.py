"""sweep.py list.txt from to: builds every script with the live channel settings and draws a frame of every shot; prints only errors"""
import sys,os,json,subprocess,shutil
from concurrent.futures import ThreadPoolExecutor
from playwright.sync_api import sync_playwright
R=os.environ.get('GITHUB_WORKSPACE') or '/home/user/yt-factory'; os.chdir(R); 0
F=open(sys.argv[1]).read().split('\n')[int(sys.argv[2])::int(sys.argv[3])]
def one(f):
    if not os.path.exists(f): return f'{f} MISSING'
    d=json.load(open(f)); b='/tmp/sweep/'+d['id']; shutil.rmtree(b,ignore_errors=True); os.makedirs(b); rec=(d.get('recording') or {}).get('audio')
    if not rec or not os.path.exists(os.path.join(os.path.dirname(f),rec)): return f"{d['id']} WAIT no recording yet"
    try:
        for c in(['pipeline/voice.py',f,b],['pipeline/look_hoops.py',f,b,f"channels/{d['channel']}.json"]):
            r=subprocess.run([sys.executable,*c],capture_output=True,text=True,timeout=90)
            if r.returncode: return f"{d['id']} BUILD {(r.stderr.strip().splitlines() or ['?'])[-1][:200]}"
        T=json.load(open(b+'/timeline.json'))['total']; wide=d['format']!='short'; size=(1920,1080) if wide else (1080,1920); bad=[]; N=40 if wide else 14
        with sync_playwright() as p:
            br=p.chromium.launch(args=["--allow-file-access-from-files","--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"]); pg=br.new_page(viewport={'width':size[0],'height':size[1]})
            pg.goto('file://'+b+'/index.html'); pg.evaluate("Promise.all([...document.fonts].map(f => f.load()))")
            for i in range(N):
                t=.3+(T-.6)*i/(N-1); r=pg.evaluate("t => { try { HOOPS.draw(t); return 1; } catch (e) { return String(e.stack).slice(0,200); } }",t)
                if r!=1: bad.append((round(t,1),r))
            br.close()
        return f"{d['id']} ERROR {bad[:2]}" if bad else 'ok'
    except Exception as e: return f"{d['id']} FAIL {str(e)[:200]}"
    finally: shutil.rmtree(b,ignore_errors=True)
from collections import Counter
with ThreadPoolExecutor(4) as p: out=list(p.map(one,F))
print(Counter(o if o=='ok' else o.split()[1] for o in out)); [print(o) for o in out if o!='ok']
