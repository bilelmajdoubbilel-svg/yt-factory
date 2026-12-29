"""Flying shots for every story: when a scene opens in a stadium or in a city, the first second and a half is a real 3D flight into that place,
then the shot as written begins. Switched on by "fly" in the channel's "toon" settings; a script may say "fly": 0 (none) or have its own flying shots.

add(script, tl) puts at most two or three flights into a Short (five into a long video), never into the first scene, never two alike.
The flights of a story follow from its id: other stories get other ways through the air, other hours of the day and the colours of their own teams.
"""
import copy
import random
import re
import zlib

WHERE = {"arena": "basketball", "rink": "hockey", "gridiron": "football", "pitch": "soccer", "diamond": "baseball", "street": "city", "office": "city", "esport": "stage", "chesshall": "chess"}
# ways through the air: eye x y z, looks at x y z, view angle; from -> to. "flip" may mirror them left and right
FIELD = {
    "swoop": ([-150, 118, 190, 0, 0, 0, 36], [-84, 62, 104, 0, 0, 0, 44]),
    "dive": ([34, 112, 104, 0, 0, -6, 46], [10, 17, 26, 1, 1, -4, 56]),
    "end": ([176, 74, 24, 0, 0, 0, 40], [112, 44, 12, 0, 0, 0, 48]),
    "crane": ([-16, 3.4, 22, 4, 9, -30, 58], [-24, 24, 32, 4, 4, -20, 56]),
    "grass": ([-34, 2.6, 16, 16, 6.5, -24, 50], [-14, 3.4, 12, 24, 6.5, -24, 50]),
    "outside": ([96, 30, 236, 10, 18, 60, 48], [60, 52, 156, 0, 6, 20, 48]),
}
WAYS = {
    "soccer": FIELD, "football": FIELD,
    "baseball": {
        "swoop": ([50, 92, 186, 0, 0, 4, 44], [26, 62, 118, 0, 0, 10, 50]),
        "dive": ([30, 104, 128, 0, 0, 2, 48], [8, 17, 74, -1, 2, 24, 56]),
        "side": ([-190, 84, 70, 0, 0, 10, 40], [-118, 52, 60, 0, 2, 14, 48]),
        "plate": ([5, 3.2, 62, -2, 5, 0, 56], [1, 6.5, 58, -2, 8, 0, 54]),
        "outfield": ([24, 6, -44, 0, 6, 40, 54], [10, 13, -26, 0, 3, 42, 54]),
    },
    "basketball": {
        "low": ([-30, 14, 22, 0, 2, 0, 46], [-19, 8.4, 13, 4, 2.4, 0, 52]),
        "dive": ([-6, 31, 17, 4, 0, 0, 48], [3, 10, 10, 8, 0.6, 0, 54]),
        "end": ([-40, 17, 1, 0, 3, 0, 44], [-25, 9.5, 0, 6, 2.6, 0, 50]),
        "floor": ([-8, 1.9, 7.5, 12, 4.6, -3, 56], [2.4, 2.2, 5.6, 14, 4.2, -.6, 56]),
        "cube": ([20, 25, -26, 0, 14, 0, 46], [11, 13, -17, -4, 4, 0, 52]),
    },
    "hockey": {
        "low": ([-50, 19, 25, 2, 0, 0, 46], [-33, 11, 17, 6, 1, 0, 52]),
        "dive": ([-4, 33, 23, 6, 0, 0, 46], [7, 10, 13, 13, 0.6, 1, 54]),
        "end": ([-58, 20, 1, 0, 1, 0, 42], [-38, 11, 0, 8, 1, 0, 50]),
        "ice": ([-14, 1.7, 8, 24, 3, -2, 54], [4, 1.9, 6, 28, 2.6, 0, 54]),
        "cube": ([26, 28, -30, 0, 14, 0, 46], [15, 14, -20, -6, 2, 0, 52]),
    },
    "stage": {
        "low": ([-42, 21, 40, 0, 2, 0, 44], [-25, 12, 25, 0, 2.6, 0, 50]),
        "above": ([5, 34, 22, 0, 0, 0, 44], [0, 24, 11, 0, 1, 0, 48]),
        "cup": ([5, 4.4, 24, 0, 4, 0, 50], [1.2, 3.8, 10.5, 0, 4, 0, 56]),
        "desk": ([-13.5, 5.6, 9.5, -2, 2, -2, 54], [-10.8, 3.6, 6.2, 4, 2.6, -1.5, 58]),
        "far": ([0, 27, -50, 0, 4, 0, 40], [0, 15, -31, 0, 3, 0, 46]),
    },
    "chess": {
        "over": ([-62, 66, 98, 0, 0, 0, 42], [-38, 36, 64, 0, 2, -4, 46]),
        "above": ([20, 118, 46, 0, 0, 0, 44], [6, 78, 26, 0, 0, 0, 48]),
        "between": ([5, 9, 64, 4, 8, 0, 50], [5, 10, 40, 2, 8, -20, 54]),
        "side": ([-88, 30, 12, 0, 6, 0, 44], [-58, 17, 6, 0, 7, -2, 50]),
        "dark": ([46, 44, -78, 0, 2, 4, 42], [28, 25, -52, 0, 5, 6, 48]),
    },
    "city": {
        "over": ([-150, 170, 270, 20, 40, -60, 48], [-90, 132, 180, 20, 44, -60, 52]),
        "avenue": ([0, 16, 250, 0, 34, 0, 56], [0, 26, 176, 0, 40, -40, 58]),
        "down": ([24, 300, 60, 0, 0, 0, 46], [6, 238, 34, 0, 0, 0, 50]),
        "up": ([-1, 4, 150, 2, 34, 60, 62], [1, 6, 112, 0, 52, 20, 62]),
        "roofs": ([210, 230, 40, -10, 60, -40, 46], [150, 190, 74, -10, 60, -40, 50]),
    },
    "town": {       # the same city, but low houses, gardens and trees: for every place without towers
        "over": ([-120, 74, 190, 10, 0, -20, 44], [-78, 52, 128, 10, 2, -20, 48]),
        "road": ([0, 12, 190, 0, 9, 0, 52], [0, 8, 128, 0, 9, -20, 56]),
        "down": ([36, 170, 70, 0, 0, 0, 44], [22, 128, 46, 0, 0, 0, 48]),
        "gardens": ([-130, 50, -120, 0, 0, 0, 44], [-92, 36, -84, 0, 2, 0, 48]),
        "side": ([140, 60, 90, 0, 0, -30, 44], [96, 40, 74, -6, 2, -30, 50]),
    },
}
# where players stand (metres; first team, then the other), so no field is empty
MEN = {
    "soccer": ([(-20, 2), (-9, -9), (-6, 11), (4, 1), (-34, 5), (-46, 0)], [(-1, 5), (8, -7), (12, 8), (22, 0), (30, -9), (47, 0)]),
    "football": ([(-3, 0), (-3, 2), (-3, -2), (-3, 4), (-3, -4), (-8, 0), (-10, 2), (-3, 16)], [(1, 1), (1, -1), (1, 3), (1, -3), (5, 5), (5, -4), (9, 0), (3, 16)]),
    "baseball": ([(0, 31.5), (19, 28), (-19, 28), (9, 14), (-9, 14), (0, -22), (38, -8), (-38, -8)], [(0, 50.6), (19, 31)]),
    "basketball": ([(3, 1), (6, -3), (9, 2.6), (10.6, -.6), (2, -5)], [(5, 1.6), (7.4, -2.4), (10.2, 1.8), (11.6, -.2), (3.6, -4)]),
    "stage": ([(-7.4 + .35 * abs(i), i * 1.75) for i in range(-2, 3)], [(7.4 - .35 * abs(i), i * 1.75) for i in range(-2, 3)]),
    "hockey": ([(-2, -2), (9, 4), (16, -4), (12, 0), (-16, 5), (-26, 0)], [(3, 1), (11, 5.4), (18, -2.6), (14, 1.4), (-6, -5), (26, 0)]),
}
# positions of real openings (white at the bottom), so the board always shows a game that can happen
BOARDS = ["rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR", "r1bqkb1r/pppp1ppp/2n2n2/4p3/2B1P3/5N2/PPPP1PPP/RNBQK2R", "rnbqkb1r/1p2pppp/p2p1n2/8/3NP3/2N5/PPP2PPP/R1BQKB1R",
          "rnbqkb1r/ppp2ppp/4pn2/3p4/2PP4/2N5/PP2PPPP/R1BQKBNR", "r1bqkbnr/1ppp1ppp/p1n5/4p3/B3P3/5N2/PPPP1PPP/RNBQK2R", "rnbqkbnr/ppp2ppp/4p3/3p4/3PP3/8/PPP2PPP/RNBQKBNR"]


# a skyline with towers is for places that have one, or for no place at all; every other place gets the town of low houses
TOWERS = re.compile(r"NEW YORK|MANHATTAN|CHICAGO|LOS ANGELES|HOUSTON|DALLAS|ATLANTA|PHILADELPHIA|BOSTON|SEATTLE|SAN FRANCISCO|MIAMI|DETROIT|MINNEAPOLIS|DENVER|"
                    r"PITTSBURGH|TORONTO|MONTREAL|VANCOUVER|SHANGHAI|SEOUL|TOKYO|HONG KONG|SINGAPORE")

NEVER = re.compile(r"SOVIET|MOSCOW|DUBAI|QATAR|SAUDI|EGYPT|INDIA|NEPAL|CUBA|HAVANA|ICELAND|GREENLAND|ALASKA")      # looks like neither


def norm(w):
    return re.sub(r"[^a-z0-9%]", "", w.lower())


def place(shot):
    b = shot.get("bg")
    if isinstance(b, str):
        p, *words = b.split()
        return p, set(words)
    b = b or {}
    return b.get("place", "plain"), {k for k in ("snow", "outdoor", "empty", "rain") if b.get(k)} | {str(b.get("time", ""))}


def starts(shots, sc):
    out = []
    for i, s in enumerate(shots):
        v = s.get("at", 0) if i else 0
        if isinstance(v, str):
            name, n, off = re.match(r"^(.*?)(?:#(\d+))?([+-][\d.]+)?$", v).groups()
            hits = [w["start"] for w in sc["words"] if norm(w["text"]) == norm(name)]
            v = (sc["duration"] if name == "end" else hits[int(n or 1) - 1] - .05 if len(hits) >= int(n or 1) else 0) + float(off or 0)
        out.append(v)
    return out + [sc["duration"]]


def team(script, cast, items):
    """The colours of the first two people of the scene who wear one."""
    cols = []
    for kind, *rest in items:
        o = rest[0] if rest else {}
        c = o.get("c1") or (cast.get(kind) or {}).get("c1") or (cast.get(o.get("who")) or {}).get("c1")
        if isinstance(c, str) and re.match(r"^#[0-9A-Fa-f]{6}$", c) and c.upper() not in cols:
            cols.append(c.upper())
    return cols


def add(script, tl, cast):
    scenes = script["scenes"]
    if script.get("fly") == 0 or any(s.get("fly") for sc in scenes for s in sc.get("shots", [])):
        return []
    wide, pick = script["format"] != "short", random.Random(zlib.crc32(("fly" + script["id"]).encode()))
    most, year, tag, found = 5 if wide else 3 if tl["total"] > 34 else 2, None, "", []
    for i, (spec, sc) in enumerate(zip(scenes, tl["scenes"])):
        y = re.findall(r"\b(1[0-9]{3}|20[0-9]{2})\b", str(spec.get("when") or ""))
        year, tag = int(y[0]) if y else year, str(spec.get("when") or tag).upper()
        shots = spec.get("shots") or []
        if not i or not shots:
            continue
        piles = [s["over"] for s in shots if s.get("over")]
        if any(o["t0"] < 3.4 for o in piles) or any(s["over"]["t1"] > tl["scenes"][i - 1]["duration"] - 1 for s in scenes[i - 1].get("shots", []) if s.get("over")):
            continue                              # not right before or after a pile of money (money() comes first)
        where, words = place(shots[0])
        sport, at = WHERE.get(where) or ("city" if spec.get("when") and where in ("room", "hall", "den") else None), starts(shots, sc)
        if where == "pitch" and script["channel"] not in ("soccer", "sportsgames"):      # there it is any green field, not a soccer stadium
            continue
        if not sport or words & {"snow", "outdoor", "rain", "grey"} or sport == "city" and (year and year < 1970 or NEVER.search(tag)):
            continue
        if sport == "city" and re.search(r"[A-Z]{3}", tag) and not TOWERS.search(tag):
            sport = "town"
        # the cut back to the written shot: between two words, about a second and a half in, and it still has more than a second to live
        ends = [w["start"] - .06 for w in sc["words"] if .95 <= w["start"] - .06 <= 2.3 and at[1] - w["start"] > 1.1]
        if not ends:
            continue
        cut = min(ends, key=lambda t: abs(t - 1.45))
        cues = [x[1]["at"] for x in shots[0].get("items", []) if len(x) > 1 and x[1].get("at") is not None and not isinstance(x[1]["at"], (list, dict))]
        early = sum(1 for c in cues if starts([{}, {"at": c}], sc)[1] < cut - .2)       # things that would pop up unseen
        found.append((3 * bool(spec.get("when")) + 1.5 * (sport not in ("city", "town")) + (i == script.get("turn")) - 2.5 * early + pick.random(), i, sport, words, cut, year, where))
    chosen = []
    for f in sorted(found, reverse=True):
        if len(chosen) < most and f[0] > 0 and all(abs(f[1] - c[1]) > 1 for c in chosen):
            chosen.append(f)
    ways, done = {}, []
    for _, i, sport, words, cut, year, where in sorted(chosen, key=lambda f: f[1]):
        left = ways.setdefault(sport, [])
        if not left:
            names = [w for w in sorted(WAYS[sport]) if not (wide and w == "between")]      # in a wide picture a pawn would stand in the way
            left += pick.sample(names, len(names))
        way, side = left.pop(), 1 if sport in ("city", "town", "stage", "chess") else pick.choice((-1, 1))
        a, b = (([v[0] * side, *v[1:3], v[3] * side, *v[4:]]) for v in WAYS[sport][way])
        shot, sc = scenes[i]["shots"][0], tl["scenes"][i]
        cols = team(script, cast, shot.get("items", [])) + ["#C8262E", "#F4F4F4", "#1F4FA8"]
        fly = {"sport": sport, "era": "old" if year and year < 1955 else "new", "col1": cols[0], "col2": next(c for c in cols[1:] if c != cols[0]), "cam": [[0, *a], [1, *b]]}
        fly["cheer"] = [[0, round(pick.uniform(.08, .35), 2)]]
        if "night" in words or not words & {"day", "morning", "dusk"} and (sport == "football" or sport in ("city", "town") and where not in ("office", "street") and way != "down") and pick.random() < .5:   # floodlights, or lit windows; an office and a street show their own hour
            fly["time"] = "night"
        elif sport not in ("basketball", "hockey", "stage"):
            fly.update(sunaz=pick.choice((-60, -38, 25, 48)), sunel=pick.choice((26, 34, 46)))
        if sport == "baseball" and way == "swoop":
            fly["roof"] = 0
        if "empty" in words:
            fly.update(full=0, cheer=[[0, 0]])
        elif sport in MEN:
            fly["man"] = [[round(x * side + pick.uniform(-.8, .8), 2), round(z + pick.uniform(-.8, .8), 2), pick.randrange(360), fly[c], int(pick.random() < .2)] for c, men in zip(("col1", "col2"), MEN[sport]) for x, z in men]
        if sport == "stage":
            fly["man"] = [[round(x, 2), round(z, 2), 90 if x < 0 else 270, fly["col1" if x < 0 else "col2"], int(pick.random() < .15)] for men in MEN["stage"] for x, z in men]
            fly.update(field=1500, clear=[[0, 15]])
        if sport == "chess":
            fly["fen"] = pick.choice(BOARDS)
        if sport in ("city", "town"):
            fly.update(sport="city", town=900, low=int(sport == "town"))
        rest = copy.deepcopy(shot)
        first = {"fly": fly, "items": []}
        for x in rest.get("items", []):          # words that stand there from the start, or come during the flight, are already seen in the air
            o = x[1] if len(x) > 1 else {}
            if x[0] == "text" and not rest.get("cam") and not isinstance(o.get("at", 0), (list, dict)) and starts([{}, {"at": o.get("at", 0)}], sc)[1] < cut - .25 and not isinstance(o.get("y"), list):
                first["items"].append(copy.deepcopy(x))
                o.pop("pop", None)
                o.pop("at", None)
        rest["at"] = round(cut, 3)
        for k in ("snd", "hit"):                 # sounds given in seconds still belong to the written shot
            pass
        scenes[i]["shots"] = [first, rest, *scenes[i]["shots"][1:]]
        done.append((i, sport, way, round(cut, 2)))
    return done


UNIT = {"": 1, "THOUSAND": 1e3, "K": 1e3, "MILLION": 1e6, "M": 1e6, "BILLION": 1e9, "B": 1e9, "TRILLION": 1e12}
AMOUNT = re.compile(r"^\W*\$\s?([\d,]*\.?\d+)\s?(THOUSAND|MILLION|BILLION|TRILLION|K|M|B)?\b[^A-Z\d]*$")
BILL = .15596 * .066294 * .00010922      # cubic metres of one dollar bill (6.14 x 2.61 x 0.0043 inches, U.S. Bureau of Engraving and Printing)


def money(script, tl, cast):
    """When a big sum of dollars pops up on the screen, the picture cuts for a moment to that sum as a real pile of one-dollar bills, true to
    scale with people beside it. Once in a Short, twice in a long video. Sums before 1955 (other bills) and under 250,000 dollars get none."""
    if script.get("fly") == 0 or script.get("pile") == 0:
        return []
    wide, pick, year, found = script["format"] != "short", random.Random(zlib.crc32(("pile" + script["id"]).encode())), None, []
    for i, (spec, sc) in enumerate(zip(script["scenes"], tl["scenes"])):
        y = re.findall(r"\b(1[0-9]{3}|20[0-9]{2})\b", str(spec.get("when") or ""))
        y = y or re.findall(r"\b(1[89][0-9]{2})\b", str(spec.get("narration")))
        year = int(y[0]) if y else year
        shots = spec.get("shots") or []
        if not i or not shots or year and year < 1955:
            continue
        at = starts(shots, sc)
        for j, shot in enumerate(shots):
            for x in shot.get("items", []) if not shot.get("fly") else []:
                o = x[1] if len(x) > 1 else {}
                label, cue = str(o.get("s", "")) if x[0] == "text" else "", o.get("at", 0)
                if x[0] == "num" and isinstance(o.get("v"), list) and "#" in str(o.get("fmt", "")) and isinstance(o["v"][-1], list) and isinstance(o["v"][-1][1], (int, float)):
                    label, cue = o["fmt"].replace("#", f"{o['v'][-1][1]:,}"), o["v"][-1][0]       # a counter: the pile comes when it has counted to the end
                m = AMOUNT.match(label.upper())
                if not m or isinstance(cue, (list, dict)) or not 2.5e5 <= float(m[1].replace(",", "")) * UNIT[m[2] or ""] <= 5e12:
                    continue
                t0 = max(at[j], starts([{}, {"at": cue}], sc)[1] if isinstance(cue, str) else at[j] + cue)
                left = at[j + 1] - t0
                ends = [w["start"] - .06 for w in sc["words"] if 1.25 <= w["start"] - .06 - t0 <= 2.4 and at[j + 1] - w["start"] > .6]
                t1 = at[j + 1] if 1.2 <= left <= 2.4 else min(ends, key=lambda t: abs(t - t0 - 1.75)) if ends else None
                if t1:
                    found.append((i, j, {**o, "s": label}, float(m[1].replace(",", "")) * UNIT[m[2] or ""], t0, t1))
    done = []
    for i, j, x, amount, t0, t1 in sorted(sorted(found, key=lambda f: -f[3])[:2 if wide else 1], key=lambda f: f[0]):
        s, side = (amount * BILL) ** (1 / 3), pick.choice((-1, 1))
        D = (1.75 if wide else 2.5) * (s + 1.35)
        a = [.16 * s, .62 * s, s / 2 + max(.5, .24 * s), .3 * s, .55 * s, 0, 54]         # so close that there is nothing but money ...
        b = [-.6 * D, .2 * s + 1.35, .86 * D, .1 * s + .2, .4 * s + .35, 0, 52]           # ... then the whole pile, and how small a person is beside it
        if s >= 14:              # billions: from above, among the roofs of a town (or the towers of a city), or nobody would see how big it is
            D = (1.5 if wide else 2.1) * s + 8
            a, b = [.1 * s, .8 * s, .7 * s, .2 * s, .62 * s, 0, 54], [-.55 * D, (.95 * s + 12) if s < 100 else 1.05 * s + 30, .84 * D, .06 * s, .36 * s, 0, 54]
        way = [[u, *[round(p + (q - p) * (1 - (1 - u) ** 1.8), 3) for p, q in zip(a, b)]] for u in (0, .2, .4, .6, .8, 1)]
        for w in way:
            w[1] *= side
            w[4] *= side
        cols = team(script, cast, script["scenes"][i]["shots"][j].get("items", [])) + ["#C8262E", "#2F4E8C", "#F2C230"]
        men = [(.28 * s + .35, s / 2 + .95 + .05 * s, 185, 1), (.28 * s + 1.25, s / 2 + 1.15 + .05 * s, 200, 0), (-s / 2 - .95, .2 * s + .3, 95, 0)]
        fly = {"sport": "cash", "amount": amount, "town": 900, "low": int(s < 100), "cars": 0, "full": 0, "shade": round(max(14, 3 * s + 16)), "sunaz": -38 * side, "sunel": 40, "cam": way,
               "man": [[round(mx * side, 2), round(mz, 2), yaw * side, c, up] for (mx, mz, yaw, up), c in zip(men, cols)]}
        o = {k: v for k, v in x.items() if k in ("s", "px", "col", "y", "x")}
        if x.get("ui"): o.update(x=0, y=-1110)      # those were screen pixels
        y = o.get("y") if isinstance(o.get("y"), (int, float)) else -1110
        script["scenes"][i]["shots"][j]["over"] = {"t0": round(t0, 3), "t1": round(t1, 3), "fly": fly, "items": [["text", {**o, "pop": 1}], ["text", {"s": "IN $1 BILLS", "x": 0, "y": y + 175, "px": 92, "col": "cap"}]]}
        done.append((i, x["s"], round(s, 1)))
    return done
