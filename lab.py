import sys,time,os,base64,subprocess,json
from multiprocessing import get_context
W=["--allow-file-access-from-files"]; G=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"]
SETS={'now':W+G,'noaccel':W+G+["--disable-accelerated-2d-canvas"],'nogpu':W+["--disable-gpu"],'nogpu_noaccel':W+["--disable-gpu","--disable-accelerated-2d-canvas"],
      'nogpu_sw':W+["--disable-gpu","--use-angle=swiftshader","--enable-unsafe-swiftshader"],'sw_inproc':W+["--disable-gpu","--use-angle=swiftshader","--enable-unsafe-swiftshader","--in-process-gpu"],
      'inproc':W+["--disable-gpu","--disable-accelerated-2d-canvas","--in-process-gpu"]}
def launch(p,a):
    try: return p.chromium.launch(args=a)
    except Exception: return p.chromium.launch(args=a,executable_path='/opt/pw-browsers/chromium')
def one(j):
    name,k,n,enc=j
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b=launch(p,SETS[name]); pg=b.new_page(viewport={'width':1080,'height':1920}); pg.goto('file://'+os.path.abspath('b')+'/index.html')
        pg.evaluate("Promise.all([...document.fonts].map(f => f.load()).concat(document.getElementById('host').decode()))")
        ff=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","mjpeg","-framerate","30","-i","-","-c:v","libx264","-preset","veryfast","-crf","17","-threads","2",f"/tmp/l{k}.mp4"],stdin=subprocess.PIPE)
        t0=2+k*9; pg.evaluate("async t=>{await HOOPS.prep(t);HOOPS.draw(t)}",t0); s=time.time(); D=J=0
        for i in range(n):
            d,j2,u=pg.evaluate("async t=>{await HOOPS.prep(t);const a=performance.now();HOOPS.draw(t);const b=performance.now();const u=document.getElementById('stage').toDataURL('image/jpeg',.95);return [b-a,performance.now()-b,u]}",t0+i/30); D+=d; J+=j2
            if enc: ff.stdin.write(base64.b64decode(u[23:]))
        ff.stdin.close(); ff.wait(); s=time.time()-s; b.close(); return s,D/n,J/n
if __name__=='__main__':
    if len(sys.argv)<2: sys.exit()
    print(os.cpu_count(),'cpus',subprocess.run("lscpu | grep -E 'Model name|MHz|Flags' | cut -c1-900",shell=True,capture_output=True,text=True).stdout[:200])
    for name,jobs,n in [x.split(':') for x in sys.argv[1:]]:
        jobs,n=int(jobs),int(n)
        with get_context('spawn').Pool(jobs) as pool: r=pool.map(one,[(name,k%4,n,1) for k in range(jobs)],1)
        print(f"{name:14s} jobs {jobs}: {jobs*n/max(x[0] for x in r):.1f} frames/s   draw {sum(x[1] for x in r)/len(r):.0f} ms   jpeg {sum(x[2] for x in r)/len(r):.0f} ms",flush=True)
