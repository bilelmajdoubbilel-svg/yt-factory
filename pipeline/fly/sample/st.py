"""st.py out.png cols t,t,t  [id]: build once, shoot with 3 browsers"""
import sys,os,io,subprocess
OUT,COLS,ts=sys.argv[1],int(sys.argv[2]),[float(x) for x in sys.argv[3].split(',')]; ID=sys.argv[4] if len(sys.argv)>4 else 'ti-coward-s1'
src=open('/tmp/w/one.py').read().split('with ThreadPoolExecutor(4)')[0]; a=sys.argv; sys.argv=['one.py','x','1']; exec(src); sys.argv=a
from PIL import Image,ImageDraw
b=None
if os.environ.get('KEEP')!='1':
    r=build(glob.glob(f'{R}/content/*/*/{ID}.json')[0]); assert r; print('total',r[1]['total'])
b=os.environ.get('B') or f'/tmp/fast/{ID}'; W=int(os.environ.get('W',230))
def go(part):
    fr=[]
    with sync_playwright() as p:
        br=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=["--allow-file-access-from-files","--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"]); pg=br.new_page(viewport={'width':1080,'height':1920}); pg.on('pageerror',lambda e:print('ERR',str(e)[:300]))
        pg.goto('file://'+b+'/index.html'); pg.evaluate("Promise.all([...document.fonts].map(f => f.load()))")
        for t in part:
            r=pg.evaluate("t => { try { HOOPS.draw(t); return 1; } catch (e) { return String(e.stack).slice(0,300); } }",t)
            if r!=1: print(t,r)
            im=Image.open(io.BytesIO(pg.screenshot(type='jpeg',quality=90))).resize((W,W*16//9),Image.LANCZOS); ImageDraw.Draw(im).text((4,3),str(t),fill='#fff'); fr.append((t,im))
        br.close()
    return fr
with ThreadPoolExecutor(3) as p: fr=sorted([f for x in p.map(go,[ts[i::3] for i in range(3)]) for f in x],key=lambda x:x[0])
w,h=fr[0][1].size; rows=-(-len(fr)//COLS); c=Image.new('RGB',(COLS*(w+6),rows*(h+6)),'#888')
for n,(t,f) in enumerate(fr): c.paste(f,((n%COLS)*(w+6),(n//COLS)*(h+6)))
c.save(OUT)
