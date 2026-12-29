"""one.py script.json out.png t [t...]: single large stills"""
import sys,os; sys.argv,A=[sys.argv[0],'/tmp/x.png','1'],sys.argv[1:]
src=open('/tmp/w/d8/see.py').read().split("def shoot(f):")[0]; exec(src)
from PIL import Image; b,T,wide=build(A[0]); I=[]
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=["--allow-file-access-from-files","--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"]); pg=br.new_page(viewport={'width':1080,'height':1920}); pg.goto('file://'+b+'/index.html'); pg.evaluate("Promise.all([...document.fonts].map(f => f.load()))")
    for t in A[2:]:
        pg.evaluate(f"HOOPS.draw({t})"); I.append(Image.open(io.BytesIO(pg.screenshot())).convert('RGB').resize((432,768)))
c=Image.new('RGB',(440*len(I),768)); [c.paste(i,(440*k,0)) for k,i in enumerate(I)]; c.save(A[1]); print(c.size)
