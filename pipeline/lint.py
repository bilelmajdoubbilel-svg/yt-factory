"""python3 pipeline/lint.py [script.json ...]: checks story scripts before anything is recorded or filmed (no script = every one).

Finds what would stop a film or draw nonsense: a pose, face, hat, thing, mood or sound that does not exist, a cue that is not a
word of its scene, shots that are not in the order of the words, an arrow without ends, a throw without two points. Prints one
line per script that has a problem and ends with exit code 1."""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
JS = (ROOT / "assets/hoops/toon.js").read_text()
CUE = re.compile(r"^(.*?)(?:#(\d+))?([+-][\d.]+)?$")
norm = lambda s: "".join(c for c in str(s).lower() if c.isalnum() or c == "%")   # as in look_hoops.py


def keys(name):
    """The names a drawing table of toon.js holds, for example every pose of POSE."""
    i = JS.index(f"const {name} = {{"); j = k = JS.index("{", i); depth = 0
    while True:
        depth += (JS[k] == "{") - (JS[k] == "}")
        if not depth: break
        k += 1
    out, depth = set(), 0
    for m in re.finditer(r"[{}\[\]()]|(?<![\w$.'\-])([A-Za-z_]\w*|'[^']*')\s*(?=[:(])|'(?:[^'\\]|\\.)*'|`(?:[^`\\]|\\.)*`", JS[j + 1:k]):
        s = m[0]
        if s in "{[(": depth += 1
        elif s in "}])": depth -= 1
        elif depth == 0 and m[1]: out.add(m[1].strip("' "))
    return out


POSE, FACE, HAT, PROP, FX, MOOD = (keys(n) for n in ("POSE", "FACE", "HAT", "PROP", "FX", "MOOD"))
CAST = set(json.loads((ROOT / "assets/hoops/cast.json").read_text()))
SOUND = {"cc0:" + p.stem for p in (ROOT / "assets/sfx-cc0").glob("*.wav")} | {"kit:" + p.stem for p in (ROOT / "assets/sfx-kit").glob("*.wav")} \
    | set("crowd whistle kick crack boom ring puck clank swish skate bounce".split())


def keyed(v):
    return isinstance(v, list) and v and all(isinstance(x, list) and len(x) >= 2 and isinstance(x[0], (int, float, str)) for x in v) and v[0][0] == 0


def values(v):
    return [x[1] for x in v] if keyed(v) else [v]


def check(d):
    bad = set(); cast = d.get("cast") or {}; people = set(cast) | CAST | {"man"}

    def cue(v, words, what):
        if not isinstance(v, str): return None
        if norm(v) in words: return words.index(norm(v))
        name, n, _ = CUE.match(v).groups()
        if name in ("end", "start"): return None
        hits = [i for i, w in enumerate(words) if w == norm(name)]
        if len(hits) < int(n or 1): bad.add(f"cue '{v}' ({what})"); return None
        return hits[int(n or 1) - 1]

    def look(o):
        for k, known in (("pose", POSE), ("face", FACE), ("hat", HAT)):
            bad.update(f"{k} {x}" for x in values(o.get(k)) if x and isinstance(x, str) and x not in known)
        for x in values(o.get("fx")):
            if isinstance(x, str): bad.update(f"mood {y}" for y in x.split("+") if y and y not in MOOD)

    def walk(items, words):
        for it in items:
            k, o = it[0], (it[1] if len(it) > 1 else {})
            if k in people: look(o)
            elif k not in PROP and k not in FX and k not in ("group", "hoop"): bad.add(f"thing {k}")
            if k == "arrow" and not ("a" in o and "b" in o): bad.add("arrow without a and b")
            if k == "glow" and str(o.get("col", "")).startswith("#"): bad.add("glow colour must be 'r,g,b'")
            fly = o.get("fly")
            for g in ([] if not fly else fly if isinstance(fly[0], list) else [fly]):
                if len(g) < 4 or not isinstance(g[2], list) or not isinstance(g[3], list): bad.add(f"fly {g}")
            if words is not None:
                cue(o.get("at"), words, k)
                for v in o.values():
                    if keyed(v): [cue(x[0], words, k) for x in v]
            for kk in ("a", "b", "v", "view"):
                if isinstance(o.get(kk), dict) and "items" in o[kk]: walk(o[kk]["items"], None)
            if k == "group": walk(o.get("items", []), words)

    for key, c in cast.items():
        if not isinstance(c, dict): continue
        look(c)
        if c.get("base") != key and any(isinstance(w, dict) and w.get("base") == key for x, w in cast.items() if x != key): bad.add(f"cast '{key}' hides the person of that name")
    for n, s in enumerate(d["scenes"], 1):
        if "shots" not in s: continue
        words = [norm(w) for w in re.sub(r"\{([^|}]*)\|[^}]*\}", lambda m: m[1].replace(" ", ""), s["narration"]).split()]   # {shown|spoken} is one word
        order = [i for v in s["shots"] if (i := cue(v.get("at"), words, f"shot in scene {n}")) is not None]
        if order != sorted(order): bad.add(f"scene {n}: shots are not in the order of the words")
        for v in s["shots"]:
            if isinstance(v.get("bg"), dict) and v["bg"].get("time", "day") not in ("day", "night", "dusk", "grey", "morning"): bad.add(f"time {v['bg']['time']}")
            walk(v["items"], words); cue(v.get("hit"), words, "hit")
            for q in v.get("snd") or []:
                if q[0] not in SOUND: bad.add(f"sound {q[0]}")
                cue(q[1] if len(q) > 1 else None, words, q[0])
    return sorted(bad)


if __name__ == "__main__":
    files = sys.argv[1:] or [str(p) for p in sorted((ROOT / "content").glob("*/*/*.json")) if not p.name.endswith(".words.json")]
    n = wrong = 0
    for f in files:
        d = json.loads(Path(f).read_text())
        if not isinstance(d, dict) or not any("shots" in s for s in d.get("scenes", [])): continue
        n += 1
        if bad := check(d): wrong += 1; print(f"{d['id']}: {'; '.join(bad)}")
    print(f"{n} scripts checked, {wrong} with a problem"); sys.exit(bool(wrong))
