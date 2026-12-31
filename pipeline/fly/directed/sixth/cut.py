import sys; from PIL import Image
im=Image.open(sys.argv[1]); per=int(sys.argv[3]) if len(sys.argv)>3 else 13; h=270; n=im.size[1]//h; W=im.size[0]
rows=-(-n//per); o=Image.new('RGB',(per*W,rows*h),'#888')
for i in range(n): o.paste(im.crop((0,i*h,W,i*h+h)),((i%per)*W,(i//per)*h))
k=int(sys.argv[4]) if len(sys.argv)>4 else 3
for a in range(0,rows,k): o.crop((0,a*h,per*W,min(rows,a+k)*h)).save(f'{sys.argv[2]}{a//k+1}.png'); print(f'{sys.argv[2]}{a//k+1}.png')
