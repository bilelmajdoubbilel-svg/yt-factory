"""After the owner's yes: python3 /tmp/w/golive.py all|sports [folder]
Writes the new look into the channel files. Then: look at git diff, commit, push, start keep-banks."""
import json, sys, shutil, glob, os
os.chdir(sys.argv[2] if len(sys.argv) > 2 else '/home/user/yt-factory')
sports = ['basketball','hockey','football','soccer','baseball']
new = ['celebrity','politics','business','chess','fortnite','lol','cs2','valorant','sportsgames','dota2']
LOOK = {'free': 1, 'hs': 1.5, 'body': .93, 'cap': [2, 13, 1.1], 'eyes': 1.25, 'hard': 1, 'mood': 1}
OWN = {'hockey': {'hs': 1.62, 'body': .92, 'limb': .8, 'eyes': 1.3}}
for c in sports + (new if sys.argv[1] == 'all' else []):
    p = f'channels/{c}.json'; raw = open(p).read(); d = json.loads(raw)
    d['toon'].update({'kit': 1, 'real': 1, 'draw': {**LOOK, **OWN.get(c, {})}}, **({} if c == 'politics' else {'fly': 1}))
    ind = len(raw.split('\n')[1]) - len(raw.split('\n')[1].lstrip())
    open(p, 'w').write(json.dumps(d, indent=ind, ensure_ascii=False) + ('\n' if raw.endswith('\n') else ''))
d = 'content/soccer/the-white-horse/'
s = json.load(open('/tmp/sample/st-horse-s2.json')); s['id'] = 'st-horse-s1'; s.pop('kit', None)
s['recording'] = {'audio': 'st-horse-s1.terrace.mp3', 'words': 'st-horse-s1.terrace.words.json', 'tempo': 1.0}
json.dump(s, open(d + 'st-horse-s1.json', 'w'), indent=1, ensure_ascii=False)
shutil.copy('/tmp/sample/st-horse-s2.terrace.mp3', d + 'st-horse-s1.terrace.mp3'); shutil.copy('/tmp/sample/st-horse-s2.terrace.words.json', d + 'st-horse-s1.terrace.words.json')
for x in glob.glob(d + '*.narrator.*'): os.remove(x)
