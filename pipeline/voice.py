"""Voiceover: script JSON -> assets/voice.wav + timeline.json.

Narration markup: plain words are shown and spoken as-is.
"{display|spoken}" shows `display` in captions/visual cues but speaks `spoken`.
Example: "It costs {$1.50|a dollar fifty} since {1985|nineteen eighty-five}."

Each sentence is synthesised separately (natural prosody, exact sentence
boundaries). Word times inside a sentence are estimated from spoken length,
with extra weight for commas and full stops.

A script can bring its own recording instead (a voice made outside the robot, such as Adam):
"recording": {"audio": "<id>.adam.mp3", "words": "<id>.adam.words.json", "tempo": 1.06}, both files beside
the script. The words file is a list of [start seconds, word] heard in the recording. Long pauses are
trimmed, so the pace matches the other videos and the pictures follow the real words.
"""
import difflib
import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
import soundfile as sf

SR = 24000
LEAD_IN = 0.12        # silence before the first word (the hook starts at once)
SENT_GAP = 0.12       # breath between sentences
SCENE_GAP = 0.18      # breath between scenes
# extra hold after a scene's last word. Kept short (v2): the owner heard the old 1-2.7 s holds as
# "voids". Visual payoffs land on their cue word instead of waiting for silence.
TAIL = {"counter": 0.12, "compare": 0.18, "bars": 0.18, "share": 0.12, "dots": 0.12, "cards": 0.12,
        "pricetag": 0.08, "years": 0.1, "flow": 0.12, "quote": 0.6, "statement": 0.05, "lines": 0.12,
        "chapter": 0.3, "end": 1.1, "cta": 0.08, "shot": 0.05, "toon": 0.05}
FADE_IN, FADE_OUT = 0.008, 0.03   # seconds; no clicks, no chopped word endings
MODEL_DIR = Path(__file__).resolve().parent.parent / "models"

TOKEN_RE = re.compile(r"\{([^|}]+)\|([^}]+)\}|(\S+)")


def tokenize(narration):
    """-> list of (display, spoken) word tokens."""
    out = []
    for m in TOKEN_RE.finditer(narration):
        if m.group(3) is not None:
            w = m.group(3)
            out.append((w, w))
        else:
            disp, spoken = m.group(1).strip(), m.group(2).strip()
            # trailing punctuation right after the braces belongs to display
            out.append((disp, spoken))
    # glue punctuation that followed a {..} token, e.g. "{$1.50|...}."
    fixed = []
    for disp, spoken in out:
        if fixed and re.fullmatch(r"[.,!?;:]+", disp):
            d0, s0 = fixed[-1]
            fixed[-1] = (d0 + disp, s0 + disp)
        else:
            fixed.append((disp, spoken))
    return fixed


def split_sentences(tokens):
    sents, cur = [], []
    for tok in tokens:
        cur.append(tok)
        if re.search(r"[.!?][\"')\]]*$", tok[0]):
            sents.append(cur)
            cur = []
    if cur:
        sents.append(cur)
    return sents


def trim(samples, thresh=0.004, pad=0.06):
    """Gentle trim: only true silence goes, soft word endings stay (the old 0.012 cut them)."""
    idx = np.where(np.abs(samples) > thresh)[0]
    if len(idx) == 0:
        return samples
    a = max(0, idx[0] - int(pad * SR))
    b = min(len(samples), idx[-1] + int(pad * SR))
    out = samples[a:b].copy()
    fi, fo = int(FADE_IN * SR), int(FADE_OUT * SR)
    if len(out) > fi + fo:
        out[:fi] *= np.linspace(0, 1, fi, dtype=np.float32)
        out[-fo:] *= np.linspace(1, 0, fo, dtype=np.float32)
    return out


def squeeze_pauses(samples, max_pause=0.42, thresh=0.004):
    """Shorten any pause inside a sentence that is longer than max_pause (model hesitations)."""
    quiet = np.abs(samples) < thresh
    out, i, n = [], 0, len(samples)
    lim = int(max_pause * SR)
    while i < n:
        if quiet[i]:
            j = i
            while j < n and quiet[j]:
                j += 1
            seg = samples[i:j]
            out.append(seg if len(seg) <= lim else np.concatenate([seg[:lim // 2], seg[-lim // 2:]]))
            i = j
        else:
            j = i
            while j < n and not quiet[j]:
                j += 1
            out.append(samples[i:j])
            i = j
    return np.concatenate(out) if out else samples


def _norm(w):
    return re.sub(r"[^a-z0-9$%.]", "", w.lower()).strip(".")


def read_holds(data, words, delay=0.0):
    """(cue time, seconds needed to read the text it reveals) for every cued text in the scene data.
    Rule from the lint: about 0.5 s + 0.3 s a word, capped at 2.6 s."""
    pairs = []

    def walk(o):
        if isinstance(o, dict):
            txt = o.get("text") or o.get("label") or o.get("title") or o.get("big") or o.get("price") or o.get("display")
            if o.get("cue") and isinstance(txt, str):
                pairs.append((o["cue"], txt))
            if o.get("label_cue") and isinstance(o.get("label"), str):
                pairs.append((o["label_cue"], o["label"]))
            if o.get("sub_cue") and isinstance(o.get("sub"), str):
                pairs.append((o["sub_cue"], o["sub"]))
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
    walk(data or {})
    out = []
    for cue, txt in pairs:
        n = _norm(cue)
        for w in words:
            wn = _norm(w["text"])
            if wn and (wn.startswith(n) or n in wn):
                nw = len(re.sub(r"[*]", "", txt).split())
                out.append((w["start"] + delay, min(2.6, 0.5 + 0.3 * nw)))
                break
    return out


def word_weights(tokens):
    ws = []
    for disp, spoken in tokens:
        w = len(re.sub(r"[^A-Za-z0-9]", "", spoken)) + 2.0
        if re.search(r"[,;:]$", spoken):
            w += 5.0
        ws.append(w)
    return ws


REC_SR = 48000
REC_GAP = {"word": 0.16, "sentence": 0.21, "scene": 0.2}   # longest silence kept in a recording
PACE = 230                 # words a minute, pauses included. 200 was the pace of hb-kobe-s1; on 29 December 2026 the owner heard all 15 voices at 200 and wanted them faster
FASTEST = 1.55             # a recording is never sped up more than this
REC_GAP_LONG = {"word": 0.2, "sentence": 0.3, "scene": 0.36}   # a long video may breathe
NUM_WORDS = dict(zip("zero one two three four five six seven eight nine ten eleven twelve".split(), map(str, range(13))))


def _key(w):
    k = re.sub(r"[^a-z0-9]", "", w.lower())
    return NUM_WORDS.get(k, k)


ONES = ("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen "
        "nineteen").split()
TENS = "- - twenty thirty forty fifty sixty seventy eighty ninety".split()
NTH = {"one": "first", "two": "second", "three": "third", "five": "fifth", "eight": "eighth", "nine": "ninth", "twelve": "twelfth"}


def _count(n, link=""):
    """894 -> "eight hundred ninety-four"; `link` is "and " for "eight hundred and ninety-four"."""
    if n < 20:
        return ONES[n]
    if n < 100:
        return TENS[n // 10] + ("-" + ONES[n % 10] if n % 10 else "")
    for size, name in ((10 ** 9, "billion"), (10 ** 6, "million"), (1000, "thousand"), (100, "hundred")):
        if n >= size:
            rest = n % size
            return f"{_count(n // size, link)} {name}" + (f" {link if rest < 100 else ''}{_count(rest, link)}" if rest else "")


def _readings(word):
    """Every way a voice may say a number that the speech recogniser wrote in digits, most usual first."""
    m = re.fullmatch(r"([$£€]?)(\d[\d,]*)(?:\.(\d+))?(st|nd|rd|th|s|%)?(-[a-z-]+)?", word.lower().strip(".,;:!?\"'()"))
    if not m or len(m[2].replace(",", "")) > 12:
        return []
    digits = m[2].replace(",", ""); n = int(digits)
    out = [_count(n), _count(n, "and ")]
    if len(digits) == 4 and digits[0] != "0":           # 1963: nineteen sixty-three, 1905: nineteen oh five, 1900: nineteen hundred
        x, y = int(digits[:2]), int(digits[2:])
        out += [f"{_count(x)} {_count(y)}" if y > 9 else f"{_count(x)} oh {ONES[y]}" if y else f"{_count(x)} hundred"]
        out += [f"{_count(x)} hundred {_count(y)}", f"{_count(x)} hundred and {_count(y)}"] if y else []
    if len(digits) == 3 and digits[0] != "0" and int(digits[1:]) > 9:
        out.append(f"{ONES[int(digits[0])]} {_count(int(digits[1:]))}")
    if len(digits) > 1:
        out.append(" ".join(ONES[int(c)] for c in digits))
    out += [w.replace("one ", "a ", 1) for w in out if w.startswith(("one hundred", "one thousand", "one million"))]
    if m[3]:
        out = [f"{w} point {' '.join(ONES[int(c)] for c in m[3])}" for w in out] + [f"{w} {_count(int(m[3]))}" for w in out]
    if m[4] in ("st", "nd", "rd", "th"):
        end = lambda w: NTH.get(w) or (w[:-1] + "ieth" if w.endswith("y") else w + "th")
        out = [re.sub(r"[a-z]+$", lambda k: end(k[0]), w) for w in out]
    elif m[4] == "s":
        out = [w[:-1] + "ies" if w.endswith("y") else w + "s" for w in out]
    if m[4] == "%":
        out = [w + " percent" for w in out]
    if m[1]:
        out = [w + {"$": " dollars", "£": " pounds", "€": " euros"}[m[1]] for w in out] + out
    if m[5]:
        out = [w + m[5] for w in out]
    return out + [w.replace("-", " ") for w in out if "-" in w]


def spelled(heard, script):
    """The heard words with their numbers in the script's own words. `script` = the keys of the script's words."""
    parts = []
    for t, w in heard:                        # the recogniser cuts "30,000" and "beat-up" in two
        w = w.strip()
        if parts and ((re.match(r",\d{3}", w) and parts[-1][1][-1:].isdigit()) or re.match(r"-[a-zA-Z]", w) or re.match(r"\.\d", w)):
            parts[-1][1] += w
        else:
            parts.append([t, w])
    known, text, out = set(script), " " + " ".join(script) + " ", []
    for k, (t, w) in enumerate(parts):
        end = parts[k + 1][0] if k + 1 < len(parts) else t + 0.4 * max(1, len(w) / 2)
        said = [] if _key(w) in known else [r.split() for r in _readings(w)]
        said = [r for r in said if f" {' '.join(_key(x) for x in r)} " in text]
        if not said:
            out.append((t, w)); continue
        r = max(said, key=len); size = sum(len(x) + 1 for x in r); gone = 0
        for x in r:                           # a long word takes longer
            out.append((t + (end - t) * gone / size, x)); gone += len(x) + 1
    return out


def match_words(tokens, heard):
    """Start time in the recording for every script word, by lining the script up with what was heard."""
    a = [_key(d) for d, _ in tokens]
    at = [None] * len(a)
    for line in (heard, spelled(heard, a)):   # as it was written down, then with "894" read as "eight hundred ninety-four"
        now = [None] * len(a)
        for blk in difflib.SequenceMatcher(None, a, [_key(w) for _, w in line], autojunk=False).get_matching_blocks():
            for i in range(blk.size):
                now[blk.a + i] = float(line[blk.b + i][0])
        if now.count(None) < at.count(None):
            at = now
    missing = [tokens[i][0] for i, v in enumerate(at) if v is None]
    if len(missing) > 0.15 * len(a):
        sys.exit(f"recording does not match the script; not heard: {missing}")
    for i, v in enumerate(at):               # a misheard word sits evenly between its neighbours
        if v is None:
            lo = i - 1
            hi = next((j for j in range(i + 1, len(at)) if at[j] is not None), None)
            t0 = at[lo] if lo >= 0 else 0.0
            at[i] = t0 + ((at[hi] - t0) / (hi - lo) if hi is not None else 0.25)
    if missing:
        print("recording: placed by its neighbours:", missing)
    return at


def silences(x, sr, thresh_db=-38, min_len=0.12):
    """[(start, end)] in seconds where the recording is quiet."""
    n = int(0.01 * sr)
    m = len(x) // n
    rms = np.sqrt(np.mean(x[:m * n].reshape(m, n) ** 2, axis=1) + 1e-12)
    quiet = rms < 10 ** (thresh_db / 20)
    out, i = [], 0
    while i < m:
        if quiet[i]:
            j = i
            while j < m and quiet[j]:
                j += 1
            if (j - i) * 0.01 >= min_len:
                out.append((i * 0.01, j * 0.01))
            i = j
        else:
            i += 1
    return out


def from_recording(script, base, out_dir):
    """Every recorded voice is played at the house pace (PACE), whatever its own speed is. `tempo` in the script is the least it is sped up;
    `pace` in the script is another pace, for a trial only."""
    rec = script["recording"]
    pace, tempo = float(rec.get("pace", PACE)), float(rec.get("tempo", 1.0))
    want = 60 * sum(len(said.split()) for s in script["scenes"] for _, said in tokenize(s["narration"])) / pace
    for _ in range(2):                        # the pauses are not sped up, so one step lands a little too slow
        tempo = min(max(tempo, FASTEST), max(tempo, tempo * lay(script, base, None, tempo) / want))
    lay(script, base, out_dir, round(tempo, 3))


def lay(script, base, out_dir, tempo):
    """The recording at `tempo`, its long pauses cut, and when each word is heard. Without a folder it only returns the seconds."""
    rec = script["recording"]
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(base / rec["audio"]), "-af", f"atempo={tempo}",
                          "-ac", "1", "-ar", str(REC_SR), "-f", "f32le", "-"], check=True, stdout=subprocess.PIPE).stdout
    x = np.frombuffer(raw, dtype=np.float32).copy()
    x *= 0.89 / (float(np.max(np.abs(x))) or 1.0)
    heard = [(t / tempo, w) for t, w in json.loads((base / rec["words"]).read_text())]
    scenes = [tokenize(s["narration"]) for s in script["scenes"]]
    flat = [tok for s in scenes for tok in s]
    at = match_words(flat, heard)
    first, k = {}, 0                          # word index -> what starts there
    for si, toks in enumerate(scenes):
        for sent in split_sentences(toks):
            first[k] = "sentence"
            k += len(sent)
        first[k - len(toks)] = "scene"
    first[0] = "lead"
    gaps = REC_GAP_LONG if script.get("format") == "long" else REC_GAP
    quiet = silences(x, REC_SR)
    # which word each pause leads into: phrase starts and pauses are lined up in order, because the
    # heard times are rough next to a pause
    phrase = [i for i in range(len(flat)) if i == 0 or re.search(r"[.,:;!?]$", flat[i - 1][0])]
    best = {(0, 0): (0.0, None)}
    for p in range(len(phrase) + 1):
        for g in range(len(quiet) + 1):
            opts = []
            if p:
                opts.append((best[p - 1, g][0] + 0.6, "p"))
            if g:
                opts.append((best[p, g - 1][0] + 0.3, "g"))
            if p and g:
                i, e = phrase[p - 1], quiet[g - 1][1]
                if abs(at[i] - e) < 0.98 and (i + 1 >= len(at) or at[i + 1] > e - 0.12):
                    opts.append((best[p - 1, g - 1][0] + abs(at[i] - e), "m"))
            if opts:
                best[p, g] = min(opts)
    gap_of, p, g = {}, len(phrase), len(quiet)
    while p or g:
        step = best[p, g][1]
        if step == "m":
            gap_of[phrase[p - 1]] = g - 1
        p, g = p - (step in "pm"), g - (step in "gm")
    for g, (_, e) in enumerate(quiet):
        if g not in gap_of.values():
            i = min(range(len(at)), key=lambda j: abs(at[j] - e))
            if i not in gap_of and abs(at[i] - e) < 0.3:
                gap_of[i] = g
    for i, g in gap_of.items():
        at[i] = quiet[g][1]
    for i in range(1, len(at)):
        at[i] = max(at[i], at[i - 1] + 0.06)
    owner = {g: i for i, g in gap_of.items()}
    end_speech = quiet[-1][0] if quiet and quiet[-1][1] > len(x) / REC_SR - 0.05 else len(x) / REC_SR

    pieces, marks = [], []                    # marks: (time in the recording, time in the result)
    pos, t = 0.0, 0.0

    def keep(a, b):
        nonlocal t
        seg = x[int(a * REC_SR):int(b * REC_SR)].copy()
        f = int(0.006 * REC_SR)
        if len(seg) > 2 * f:
            seg[:f] *= np.linspace(0, 1, f, dtype=np.float32)
            seg[-f:] *= np.linspace(1, 0, f, dtype=np.float32)
        marks.append((a, t))
        pieces.append(seg)
        t += len(seg) / REC_SR
        marks.append((b, t))

    def hush(sec):
        nonlocal t
        pieces.append(np.zeros(int(sec * REC_SR), dtype=np.float32))
        t += int(sec * REC_SR) / REC_SR

    def out_time(v):
        prev = marks[0]
        for m in marks:
            if m[0] >= v:
                return prev[1] + (v - prev[0]) if m[0] - prev[0] > 0 else m[1]
            prev = m
        return prev[1]

    scene_of_first = {}
    k = 0
    for si, toks in enumerate(scenes):
        scene_of_first[k] = si
        k += len(toks)
    hush(LEAD_IN)
    if quiet and quiet[0][0] < 0.02:
        pos = max(0.0, quiet[0][1] - 0.03)
    for g, (a, b) in enumerate(quiet):
        if b <= pos + 0.05 or a >= end_speech:
            continue
        i = owner.get(g)
        kind = first.get(i, "word") if i is not None else "word"
        want = gaps.get(kind, gaps["word"])
        if kind == "scene":
            sc = script["scenes"][scene_of_first[i] - 1]
            want += float(sc.get("hold", 0.05))
        if b - a <= want and kind != "scene":
            continue
        keep(pos, min(b, a + 0.05))
        hush(max(0.0, want - 0.08))
        pos = max(a, b - 0.03)
    keep(pos, min(len(x) / REC_SR, end_speech + 0.05))
    hush(SCENE_GAP + float(script["scenes"][-1].get("hold", 0.3)))
    if out_dir is None:
        return t
    times = [out_time(v) for v in at]
    scenes_out, k = [], 0
    starts = []
    for toks in scenes:
        starts.append(times[k] if k else 0.0)
        k += len(toks)
    k = 0
    for si, toks in enumerate(scenes):
        s0 = starts[si]
        s1 = starts[si + 1] if si + 1 < len(starts) else t
        ws = []
        for j, (disp, _) in enumerate(toks):
            nxt = times[k + j + 1] if j + 1 < len(toks) else min(s1, times[k + j] + 0.6)
            ws.append({"text": disp, "start": round(times[k + j] - s0, 3), "end": round(nxt - s0, 3)})
        k += len(toks)
        scenes_out.append({"id": f"s{si + 1:02d}", "type": script["scenes"][si]["type"], "start": round(s0, 3),
                           "duration": round(s1 - s0, 3), "words": ws})
        print(f"s{si + 1:02d} {script['scenes'][si]['type']:<10} {s1 - s0:6.2f}s", flush=True)
    sf.write(out_dir / "assets" / "voice.wav", np.concatenate(pieces), REC_SR, subtype="PCM_16")
    (out_dir / "timeline.json").write_text(json.dumps({"total": round(t, 3), "scenes": scenes_out}, indent=1))
    print(f"total {t:.2f}s (recorded voice, tempo {tempo})")
    return t


def main(script_path, out_dir):
    script = json.loads(Path(script_path).read_text())
    out_dir = Path(out_dir)
    (out_dir / "assets").mkdir(parents=True, exist_ok=True)
    if script.get("recording"):
        try:
            return from_recording(script, Path(script_path).parent, out_dir)
        except (SystemExit, OSError, ValueError, subprocess.CalledProcessError) as e:
            print(f"recording not usable ({e}); reading the script with Kokoro instead", flush=True)
    from kokoro_onnx import Kokoro
    kokoro = Kokoro(str(MODEL_DIR / "kokoro-v1.0.onnx"), str(MODEL_DIR / "voices-v1.0.bin"))
    voice = script.get("voice", "am_michael")
    speed = float(script.get("speed", 1.0))

    pieces = [np.zeros(int(LEAD_IN * SR), dtype=np.float32)]
    t = LEAD_IN
    scenes_out = []
    for i, scene in enumerate(script["scenes"]):
        sid = f"s{i + 1:02d}"
        scene_start = t if i else 0.0
        words = []
        tokens = tokenize(scene["narration"])
        sents = split_sentences(tokens)
        for k, sent in enumerate(sents):
            text = " ".join(s for _, s in sent)
            audio, sr = kokoro.create(text, voice=voice, speed=speed, lang="en-us", trim=True,
                                      sentence_pause=0.2, clause_pause=0.08)
            assert sr == SR
            audio = trim(squeeze_pauses(np.asarray(audio, dtype=np.float32)))
            dur = len(audio) / SR
            ws = word_weights(sent)
            total = sum(ws)
            acc = 0.0
            for (disp, _), w in zip(sent, ws):
                ws_t = t + dur * acc / total
                acc += w
                we_t = t + dur * acc / total
                words.append({"text": disp, "start": round(ws_t - scene_start, 3),
                              "end": round(we_t - scene_start, 3)})
            pieces.append(audio)
            t += dur
            if k < len(sents) - 1:
                pieces.append(np.zeros(int(SENT_GAP * SR), dtype=np.float32))
                t += SENT_GAP
        min_d = float(scene.get("min_duration", 0))
        pad = SCENE_GAP + float(scene.get("hold", TAIL.get(scene["type"], 0.4)))
        # hold just long enough for the last revealed text to be read (no fixed long tails)
        for cue_t, need in read_holds(scene.get("data"), words, .7 if scene["type"] == "lines" else 0.0):
            short = (cue_t + need) - (t - scene_start + pad)
            if short > 0:
                pad += min(short, 1.6)
        if t + pad - scene_start < min_d:
            pad = min_d - (t - scene_start)
        pieces.append(np.zeros(int(pad * SR), dtype=np.float32))
        t += pad
        scenes_out.append({"id": sid, "type": scene["type"], "start": round(scene_start, 3),
                           "duration": round(t - scene_start, 3), "words": words})
        print(f"{sid} {scene['type']:<10} {t - scene_start:6.2f}s", flush=True)

    voice_wav = np.concatenate(pieces)
    peak = float(np.max(np.abs(voice_wav))) or 1.0
    voice_wav = voice_wav * (0.89 / peak)  # about -1 dBFS peak
    sf.write(out_dir / "assets" / "voice.wav", voice_wav, SR)
    timeline = {"total": round(t, 3), "scenes": scenes_out}
    (out_dir / "timeline.json").write_text(json.dumps(timeline, indent=1))
    print(f"total {t:.2f}s")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
