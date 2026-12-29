"""many.py out.png n <script.json>...: real voice + new look (/tmp/w/ch-<channel>.json), n stills per video, one row each"""
import sys,os,io,json,subprocess,shutil
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw; from playwright.sync_api import sync_playwright
R='/home/user/yt-factory'; os.chdir(R); os.environ['PLAYWRIGHT_BROWSERS_PATH']='/tmp/pwb'
OUT,N,F=sys.argv[1],int(sys.argv[2]),sys.argv[3:]; W=int(os.environ.get('W',150))
def build(f):
    d=json.load(open(f)); b='/tmp/many/'+d['id']; shutil.rmtree(b,ignore_errors=True); os.makedirs(b)
    for c in(['pipeline/voice.py',f,b],['pipeline/look_hoops.py',f,b,f"/tmp/w/ch-{d['channel']}.json"]):
        r=subprocess.run([sys.executable,*c],capture_output=True,text=True)
        if r.returncode: print(f,'FAIL',r.stderr[-300:]); return None
    return b,json.load(open(b+'/timeline.json'))['total'],d['format']!='short'
def shoot(f):
    x=build(f)
    if not x: return []
    b,T,wide=x; size=(1920,1080) if wide else (1080,1920); w=W*3 if wide else W; fr=[]
    with sync_playwright() as p:
        br=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=["--allow-file-access-from-files","--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"]); pg=br.new_page(viewport={'width':size[0],'height':size[1]}); pg.on('pageerror',lambda e:print('ERR',f,str(e)[:300]))
        pg.goto('file://'+b+'/index.html'); pg.evaluate("Promise.all([...document.fonts].map(f => f.load()))")
        for i in range(N):
            t=.25+(T-.5)*i/(N-1); r=pg.evaluate("t => { try { HOOPS.draw(t); return 1; } catch (e) { return String(e.stack).slice(0,300); } }",t)
            if r!=1: print(b,t,r)
            im=Image.open(io.BytesIO(pg.screenshot(type='jpeg',quality=85))).resize((w,w*size[1]//size[0]),Image.LANCZOS); ImageDraw.Draw(im).text((3,2),f'{t:.1f}',fill='#fff'); fr.append(im)
        br.close()
    return fr
with ThreadPoolExecutor(4) as p: rows=list(p.map(shoot,F))
rows=[r for r in rows if r]; C=int(os.environ.get('COLS',N)); rows=[r[i:i+C] for r in rows for i in range(0,len(r),C)]
w,h=rows[0][0].size; c=Image.new('RGB',(max(map(len,rows))*(w+4),len(rows)*(h+4)),'#888')
for j,r in enumerate(rows):
    for i,f in enumerate(r): c.paste(f,(i*(w+4),j*(h+4)))
c.save(OUT); print(c.size)
