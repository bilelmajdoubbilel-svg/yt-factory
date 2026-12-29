import json,sys; sys.path.insert(0,'/tmp/directed'); from head import F
E={'bo-coke-s2':[["w1",{"x":-150,"s":.94,"pose":"phone","face":"angry"}],["bottle",{"x":185,"y":-255,"z":1.2,"label":"#FFE28A","s":"NEW"}]],
'bo-google-s2':[["gb",{"x":-140,"s":.94,"pose":"cross","face":"smug"}],["monitor",{"x":185,"y":-330,"s":.8,"show":"off","cols":["#F4F6FB","#DCE8F8"]}],["text",{"x":190,"y":-560,"s":"FOR|SALE","px":92,"col":"bad"}]],
'mr-chair-s2':[["xray",{"x":150,"y":-480,"s":.62,"loop":0}],["sp",{"x":-170,"s":.94,"pose":"omg","face":"shock"}]],
'mr-jeans-s2':[["mc",{"x":-140,"s":.94,"pose":"omg","face":"yell"}],["jeans",{"x":175,"y":-275,"s":.9}]],
'bc-job-s2':[["an",{"x":-140,"s":.94,"pose":"arms","face":"yell"}],["trophy",{"x":185,"y":-255,"s":.85}]],
'bc-quit-s2':[["bw",{"x":-140,"s":.94,"pose":"omg","face":"yell"}],["wheel",{"x":185,"y":-500,"s":.8}]]}
for i,v in E.items():
    p='/home/user/yt-factory/content/'+F[i]+'2.json'; d=json.load(open(p)); d['thumbnail']['items']=v; json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
