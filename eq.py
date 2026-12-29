import sys,os,base64,io
sys.path.insert(0,os.getcwd()); import lab
from playwright.sync_api import sync_playwright
from PIL import Image, ImageChops
W=lab.W; G=lab.G
V={'now':W+G,'noaccel':W+G+["--disable-accelerated-2d-canvas"],'norast':W+G+["--disable-accelerated-2d-canvas","--disable-gpu-rasterization","--disable-gpu-compositing"],'nogpu':W+["--disable-gpu"],'nogpu_sw':W+["--disable-gpu","--enable-unsafe-swiftshader"],'old':W+["--disable-gpu","--use-angle=swiftshader","--enable-unsafe-swiftshader"]}
ref={}
for n,a in V.items():
    with sync_playwright() as p:
        b=p.chromium.launch(args=a,**({'executable_path':'/opt/pw-browsers/chromium'} if os.path.exists('/opt/pw-browsers/chromium') else {})); pg=b.new_page(viewport={'width':1080,'height':1920}); er=[]; pg.on('pageerror',lambda e:er.append(str(e)[:80])); pg.goto('file://'+os.path.abspath(sys.argv[1])+'/index.html')
        pg.evaluate("Promise.all([...document.fonts].map(f => f.load()).concat(document.getElementById('host').decode()))"); out=[]
        for t in (3,8,14,20,31):
            d=pg.evaluate("async t=>{await HOOPS.prep(t);HOOPS.draw(t);return document.getElementById('stage').toDataURL('image/png')}",t); im=Image.open(io.BytesIO(base64.b64decode(d[22:]))).convert('RGB')
            if n=='now': ref[t]=im; continue
            df=ImageChops.difference(im,ref[t]).convert('L'); h=df.histogram(); out.append((t,max(i for i,v in enumerate(h) if v),round(sum(h[13:])/(1080*1920)*100,2)))
        print(n,out,er[:2],flush=True); b.close()
