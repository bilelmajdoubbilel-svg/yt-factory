"""Give the queued Shorts different shapes, so that no channel shows the same number of scenes again and again.

    python3 pipeline/shape.py <channel> [--from 2027-01-01] [--write]

Two neighbouring scenes can become one (a hard cut instead of a change of scene), and a scene with a second shot at the
start of a sentence can become two. Not a word of the narration changes, so recordings stay good, and every picture still
comes on the same word: that is checked for each cue before anything is written. Without --write it only shows the plan. A script gets its shape once ("shape" in the file), after its recording is there;
--all takes the unrecorded ones too."""
import copy, json, random, re, sys
from pathlib import Path

R = Path(__file__).resolve().parent.parent
CUE = re.compile(r"^(.*?)(?:#(\d+))?([+-][\d.]+)?$")
TEXTS = {"s", "label", "top", "head", "col", "place", "cols", "big", "a", "c1", "c2", "kind", "font", "hat", "base", "time", "wall", "floor", "skin", "pos", "name"}
norm = lambda w: "".join(c for c in w.lower() if c.isalnum() or c == "%")


def tokens(text):
    """[(raw piece, [shown words])]: the pieces between blanks, a {shown|spoken} group kept whole."""
    out = []
    for m in re.finditer(r"(?:\{[^}]*\}|[^\s{])+", text):
        out.append((m[0], re.sub(r"\{([^|}]*)\|[^}]*\}", r"\1", m[0]).split()))
    return out


def words(text):
    return [norm(w) for _, ws in tokens(text) for w in ws]


def cues(o, f, key=None):
    """Run f over every cue in a shot (a string that names a word); the answer takes its place."""
    if isinstance(o, dict):
        for k, v in o.items():
            if k in ("at", "to", "hit") and isinstance(v, str):
                o[k] = f(v)
            elif k == "fly" and isinstance(v, list):
                for x in (v if isinstance(v[0], list) and isinstance(v[0][-1], (int, list)) and len(v[0]) > 2 else [v]):
                    x[:2] = [f(y) if isinstance(y, str) else y for y in x[:2]]          # a ball: thrown at, arrives at
            elif isinstance(v, (dict, list)) and not (k in TEXTS and not (isinstance(v, list) and v and isinstance(v[0], list))):
                cues(v, f, k)
    elif isinstance(o, list):
        if key == "snd":
            for x in (o if o and isinstance(o[0], list) else []):
                if len(x) > 1 and isinstance(x[1], str):
                    x[1] = f(x[1])
        elif key != "items" and o and all(isinstance(x, list) and len(x) > 1 for x in o):
            for x in o:
                if isinstance(x[0], str):
                    x[0] = f(x[0])
        else:
            for x in o:
                cues(x, f)


def place(c, ws):
    """Which word of the scene a cue means: (number of the word, what is left of the cue), or None for start and end."""
    whole = [i for i, w in enumerate(ws) if w == norm(c)] if not re.search(r"[+-][\d.]+$", c) else []
    if whole:
        return whole[0], ""
    name, n, off = CUE.match(c).groups()
    if name in ("start", "end"):
        return None
    hits = [i for i, w in enumerate(ws) if w == norm(name)]
    if len(hits) < int(n or 1):
        raise ValueError(f"cue {c}")
    return hits[int(n or 1) - 1], off or ""


def cue_for(i, off, ws, raw):
    """The cue that means word i of a scene."""
    n = ws[:i + 1].count(ws[i])
    c = raw[i] + (f"#{n}" if n > 1 else "") + off
    if not ws[i] or place(c, ws) != (i, off):
        raise ValueError(f"no cue for {raw[i]}")
    return c


def raws(text):
    return [re.sub(r"^\W+|[^\w%]+$", "", w).lower() for _, ws in tokens(text) for w in ws]


def move(shots, old, new, shift):
    """The shots of a scene, their cues now counted in the text `new`; word i of `old` is word i + shift there."""
    a, b, rb, seen = words(old), words(new), raws(new), []

    def f(c):
        p = place(c, a)
        if p is None:
            if norm(c) in b:                                 # "end" would now mean the spoken word
                raise ValueError("end is a word here")
            return c
        j = p[0] + shift
        if not 0 <= j < len(b):
            raise ValueError("cue outside")
        r = cue_for(j, p[1], b, rb)
        seen.append(c)
        return r
    shots = copy.deepcopy(shots)
    cues(shots, f, "shots")
    # a word of the scene that stands in a place not known as a cue: better leave the script alone
    left = set()

    def look(o, key=None):
        if isinstance(o, dict):
            for k, v in o.items():
                if k not in TEXTS | {"at", "to", "hit", "pose", "face", "bg", "snd", "col"}:
                    look(v, k)
        elif isinstance(o, list):
            for x in o:
                look(x)
        elif isinstance(o, str) and norm(o) in a:
            left.add(o)
    look([[x[1] for x in s.get("items", []) if len(x) > 1] for s in shots])
    known = {norm(CUE.match(c)[1]) for c in seen}
    if {norm(x) for x in left} - known:
        raise ValueError(f"unknown use of {left}")
    return shots


def merge(sc, k):
    a, b = sc[k], sc[k + 1]
    if b.get("when") or set(b) - {"type", "narration", "shots", "when"}:
        raise ValueError("own label")
    text = a["narration"].rstrip() + " " + b["narration"].lstrip()
    n = len(words(a["narration"]))
    first, second = move(a["shots"], a["narration"], text, 0), move(b["shots"], b["narration"], text, n)
    second[0]["at"] = cue_for(n, "", words(text), raws(text))
    return sc[:k] + [{**a, "narration": text, "shots": first + second}] + sc[k + 2:]


def split(sc, k, j):
    a = sc[k]
    at = place(a["shots"][j]["at"], words(a["narration"]))
    if not at or at[1]:
        raise ValueError("not on a word")
    n, count, tk = at[0], 0, tokens(a["narration"])
    for i, (_, ws) in enumerate(tk):
        if count == n:
            break
        count += len(ws)
    if count != n or i == 0 or not re.search(r"[.!?:]['\"]?\}?$", tk[i - 1][0]):
        raise ValueError("not the start of a sentence")
    t1, t2 = " ".join(x for x, _ in tk[:i]), " ".join(x for x, _ in tk[i:])
    if min(len(words(t1)), len(words(t2))) < 8:
        raise ValueError("too short")
    s1, s2 = move(a["shots"][:j], a["narration"], t1, 0), move(a["shots"][j:], a["narration"], t2, -n)
    s2[0].pop("at")
    return sc[:k] + [{**a, "narration": t1, "shots": s1}, {"type": "toon", "narration": t2, "shots": s2}] + sc[k + 1:]


def meaning(sc):
    """Every cue of a script as the number of its word in the whole text, for the check."""
    out, n = [], 0
    for s in sc:
        ws = words(s["narration"])

        def f(c):
            p = place(c, ws)
            out.append(("end", "") if p is None else (p[0] + n, p[1]))
            return c
        for x in copy.deepcopy(s["shots"]):
            x.pop("at", None)
            cues(x, f)
        n += len(ws)
    return out


def options(sc, want, rnd):
    """The scenes in `want` pieces, or None."""
    sc = copy.deepcopy(sc)
    while len(sc) != want:
        if len(sc) > want:
            c = sorted(range(1, len(sc) - 1), key=lambda k: (len(words(sc[k]["narration"] + " " + sc[k + 1]["narration"])) // 12, rnd.random()))
            tries = [lambda k=k: merge(sc, k) for k in c if len(words(sc[k]["narration"] + " " + sc[k + 1]["narration"])) <= 68]
        else:
            tries = [lambda k=k, j=j: split(sc, k, j) for k in range(len(sc)) for j in range(1, len(sc[k]["shots"]))]
            rnd.shuffle(tries)
        for t in tries:
            try:
                sc = t()
                break
            except ValueError:
                continue
        else:
            return None
    return sc


def waits(s, ch):
    """Is this script still to be read aloud? Its file belongs to record.py until then."""
    own = json.loads((R / f"channels/{ch}.json").read_text()).get("own_voice")
    return bool(own) and not s.get("keep_recording") and s.get("recording", {}).get("audio") != f"{s['id']}.{own['name']}.mp3"


def main():
    ch, write = sys.argv[1], "--write" in sys.argv
    start = sys.argv[sys.argv.index("--from") + 1] if "--from" in sys.argv else "2027-01-01"
    every, last, before, after = "--all" in sys.argv, [], [], []
    for x in sorted(json.loads((R / f"content/{ch}/queue.json").read_text()), key=lambda x: x["date"]):
        p = R / x["script"]
        s = json.loads(p.read_text())
        if s.get("format") == "long":
            continue
        n = len(s["scenes"])
        try:
            sense, text = meaning(s["scenes"]), " ".join(k["narration"] for k in s["scenes"]).split()
        except (ValueError, KeyError):                       # a script this file can't read stays as it was written
            sense = None
        if sense is None or x["date"] < start or "shape" in s or (not every and waits(s, ch)):
            before, after = before + [n], after + [n]
            last = (last + [n])[-2:]
            continue
        rnd = random.Random(s["id"])
        sizes = sorted({4: 1, 5: 3, 6: 3, 7: 2, 8: 3, 9: 1}.items(), key=lambda t: -rnd.random() ** (1 / t[1]))
        sc, before = None, before + [n]
        for want in [w for w, _ in sizes if w not in last] + [w for w, _ in sizes if last and w != last[-1]] + [n]:
            sc = options(s["scenes"], want, rnd)
            if sc and meaning(sc) == sense and " ".join(k["narration"] for k in sc).split() == text:
                break                                        # every picture still comes on its word
        else:
            sc = s["scenes"]
        last, after = (last + [len(sc)])[-2:], after + [len(sc)]
        if write:
            raw = p.read_text()
            p.write_text(json.dumps({**s, "shape": len(sc), "scenes": sc}, ensure_ascii=False, **({"indent": 1} if "\n " in raw else {})) + ("\n" if raw.endswith("\n") else ""))
    print(ch, "was", *before, "\n" + " " * len(ch), "now", *after)


if __name__ == "__main__":
    main()
