"""Record a script's narration with the channel's own open voice (free, no key, no credits).

    python pipeline/record.py <script.json> --voice <name> [--tempo 1.0]
    python pipeline/record.py --pending          # every script of every channel that has no recording in its voice yet
    python pipeline/record.py --pending --check  # only print pending=true|false (for the workflow)

The voice of a channel is channels/<id>.json "own_voice": {"name": "<name>", "tempo": 1.0}. The workflow
.github/workflows/record.yml runs --pending whenever a script arrives.

The voice lives in assets/voices/<name>/: ref.wav (a short clip that was designed from a written description,
not copied from a person) and ref.txt (its words). Qwen3-TTS Base (Apache-2.0) reads each scene in that voice on a
plain CPU, Whisper (MIT) listens back, and a scene whose words come out wrong is read again. The result is
<id>.<name>.mp3 and <id>.<name>.words.json beside the script, named in the script's "recording" key, so the
publishing robot never needs the voice model.
"""
import argparse
import difflib
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

import numpy as np
import soundfile as sf

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).parent))
from voice import tokenize  # noqa: E402

MODEL = "Qwen/Qwen3-TTS-12Hz-1.7B-Base"
EARS = "small.en"
OWN_COPY = "https://github.com/{repo}/releases/download/voice-models-v1/"   # saved by .github/workflows/keep-voice.yml
GAP = 0.3          # silence between scenes; pipeline/voice.py trims every pause again
TRIES = 3


UNITS = {w: i for i, w in enumerate("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen "
                                    "fifteen sixteen seventeen eighteen nineteen".split())}
TENS = {w: 10 * i for i, w in enumerate("twenty thirty forty fifty sixty seventy eighty ninety".split(), 2)}
SCALES = {"hundred": 100, "thousand": 1000, "million": 1000000, "billion": 1000000000}


def digits(words):
    """Number words as a list of digits, the way the ear writes them: nineteen sixteen > 1916, two twenty-five > 225,
    two hundred twenty-two > 222, three point nine > 39."""
    out, total, part, last = "", 0, None, 0
    for w in words + [""]:
        n = UNITS.get(w, TENS.get(w))
        if w in SCALES:
            part = (part or 1) * SCALES[w]
            if SCALES[w] > 100:
                total, part = total + part, 0
            last = SCALES[w]
        elif n is not None and part is not None and (last >= 100 or (last in range(20, 100) and last % 10 == 0 and n < 10)):
            part, last = part + n, n
        else:
            if part is not None or total:
                out += str(total + (part or 0))
            total, part, last = 0, n, n or 0
    return out


ORDINALS = {w: i for i, w in enumerate("first second third fourth fifth sixth seventh eighth ninth tenth eleventh twelfth thirteenth "
                                       "fourteenth fifteenth sixteenth seventeenth eighteenth nineteenth".split(), 1)}
ORDINALS.update({"twentieth": 20, "thirtieth": 30, "fortieth": 40, "fiftieth": 50, "hundredth": 100})
SHORT = {"it's": "it is", "that's": "that is", "he's": "he is", "she's": "she is", "there's": "there is", "they're": "they are",
         "you're": "you are", "we're": "we are", "i'm": "i am", "%": "percent", "nil": "zero"}


def tidy(text):
    """One way of writing for what the ear writes in several: "1 ,193 ,000", "1 .8 million", "7 '7", "3rd", "it's"."""
    t = text.lower().replace("\u2019", "'")
    t = re.sub(r"(?<=\d)\s+(?=[,.:]\d)", "", t)                    # the ear splits numbers at the comma
    t = re.sub(r"(?<=\d),(?=\d{3})", "", t)
    t = re.sub(r"(\d)\s*'\s*(\d)", r"\1 foot \2", t)              # 7'7
    t = re.sub(r"(\d+(?:\.\d+)?)\s+(hundred|thousand|million|billion)\b",
               lambda m: str(round(float(m[1]) * SCALES[m[2]])), t)
    t = re.sub(r"[$£€](\d[\d.]*\d|\d)", r"\1 dollars", t)          # "$400 and two hands": the sum ends here, as in "four hundred dollars. And two hands"
    t = " ".join(SHORT.get(w.strip(",.!?;:"), w) for w in t.split())
    words = re.sub(r"[-\u2013\u2014]", " ", t).split()
    out, k = [], 0
    while k < len(words):                                          # "one point eight million" and "twenty first"
        w = words[k].strip(",.!?;:\"'$")
        if w == "point" and out and k + 1 < len(words):
            j, part = k + 1, ""
            while j < len(words) and words[j].strip(",.!?;:\"'") in UNITS:
                part += str(UNITS[words[j].strip(",.!?;:\"'")])
                j += 1
            scale = words[j].strip(",.!?;:\"'") if j < len(words) else ""
            left = out[-1].strip(",.!?;:\"'$")
            if part and scale in SCALES and left in UNITS:
                out[-1] = str(round(float(f"{UNITS[left]}.{part}") * SCALES[scale]))
                k = j + 1
                continue
        m = re.fullmatch(r"(\d+)(?:st|nd|rd|th)", w)
        if m or w in ORDINALS:
            n = int(m[1]) if m else ORDINALS[w]
            if not m and n < 10 and out and out[-1] in TENS:
                n += TENS[out.pop()]
            out.append(f"{'abcdefghij'[n % 10]}{n // 10 or ''}th")   # letters first: a place is no number
            k += 1
            continue
        out.append(words[k])
        k += 1
    return " ".join(out)


def plain(text):
    """Words to compare, with every way of writing a number made the same ("three thousand dollars" and "$3,000")."""
    text = tidy(text)
    words = re.sub(r"[^a-z0-9' ]", "", re.sub(r"(?<=\d)[.,:](?=\d)", "", re.sub(r"[-\u2013\u2014]", " ", text.lower()))).replace("'", "").split()
    out, run = [], []
    for w in words + [""]:
        if w in UNITS or w in TENS or w in SCALES or w.isdigit() or (run and w in ("and", "point", "oh", "to")):
            run.append(w)
            continue
        if run:
            tail = []
            while run and run[-1] in ("and", "point", "oh", "to"):
                tail.insert(0, run.pop())
            number, spoken = "", []
            for r in run:
                if r.isdigit():
                    number += digits(spoken) + r
                    spoken = []
                elif r == "oh":
                    number += digits(spoken) + "0"
                    spoken = []
                elif r in ("point", "to"):   # "three to two" is written "3-2"
                    number += digits(spoken)
                    spoken = []
                elif r != "and":
                    spoken.append(r)
            out += [number + digits(spoken)] + tail
            run = []
        if w and w not in ("dollar", "dollars", "percent", "degrees"):
            out.append(w)
    return out


def score(tokens, heard):
    """0..1: how much of the scene was heard back in the right order. A name the ear spells its own way ("Brunetto")
    counts as heard when it is close enough."""
    got = plain(" ".join(w for _, w in heard))
    return max(alike(plain(" ".join(t[k] for t in tokens)), got) for k in (1, 0))   # "2K20" may be written as it is said or as it is shown


def alike(said, got):
    hit = 0
    for op, a0, a1, b0, b1 in difflib.SequenceMatcher(None, said, got, autojunk=False).get_opcodes():
        a, b = "".join(said[a0:a1]), "".join(got[b0:b1])
        if op == "equal":
            hit += 2 * (a1 - a0)
        elif op == "replace" and not re.search(r"\d", a + b) and difflib.SequenceMatcher(None, a, b).ratio() >= 0.7:
            hit += (a1 - a0) + (b1 - b0)
    return hit / max(1, len(said) + len(got))


def pending(only=None):
    """[(script path, voice name, tempo)] of the scripts that still need their channel's voice (one channel, or all)."""
    out, log = [], ROOT / "state" / "published.json"
    gone = {x["id"] for x in json.loads(log.read_text())} if log.exists() else set()   # already on YouTube: no new voice needed
    for cp in sorted((ROOT / "channels").glob("*.json")):
        cfg = json.loads(cp.read_text())
        own = cfg.get("own_voice")
        if not own or cfg.get("retired") or (only and cp.stem != only):
            continue
        for p in sorted((ROOT / "content" / cp.stem).glob("*/*.json")):
            d = json.loads(p.read_text())
            if not isinstance(d, dict) or "scenes" not in d or d.get("keep_recording") or d.get("id") in gone:
                continue
            if (d.get("recording") or {}).get("audio") != f"{d['id']}.{own['name']}.mp3":
                out.append((p, own["name"], float(own.get("tempo", 1.0))))
    due = {}
    for q in (ROOT / "content").glob("*/queue.json"):
        for item in json.loads(q.read_text()):
            due[ROOT / item["script"]] = item.get("date") or "9999"
    return sorted(out, key=lambda job: (due.get(job[0], "9999"), str(job[0])))   # what goes out first is read first


def own_copy(name):
    """Folder of a model unpacked from this repository's own release (used when the original page is gone)."""
    base = OWN_COPY.format(repo=os.environ.get("GITHUB_REPOSITORY", ""))
    dst = ROOT / "models" / name
    if not dst.exists():
        dst.parent.mkdir(exist_ok=True)
        cmd = (f'set -o pipefail; for p in $(curl -sSfL {base}SHA256SUMS | grep -o "{name}.tar.part[0-9]*"); do '
               f'curl -sSfL --retry 3 {base}$p || exit 1; done | tar x -C "{dst.parent}"')
        subprocess.run(["bash", "-c", cmd], check=True)
    return str(dst)


def load(maker, original, name):
    try:
        return maker(original)
    except Exception as e:  # noqa: BLE001  (any download trouble)
        print(f"{original}: {type(e).__name__}; using our own copy", flush=True)
        return maker(own_copy(name))


class Studio:
    """The models, loaded once for a batch of scripts."""

    def __init__(self):
        import torch
        from faster_whisper import WhisperModel
        from qwen_tts import Qwen3TTSModel
        t = time.time()
        self.torch = torch
        self.ears = load(lambda m: WhisperModel(m, device="cpu", compute_type="int8"), EARS, "whisper-small-en")
        self.tts = load(lambda m: Qwen3TTSModel.from_pretrained(m, device_map="cpu", dtype=torch.float32), MODEL, "qwen3-tts-base")
        self.prompts = {}
        print(f"models ready in {time.time() - t:.0f} s", flush=True)

    def prompt(self, voice):
        if voice not in self.prompts:
            d = ROOT / "assets" / "voices" / voice
            self.prompts[voice] = self.tts.create_voice_clone_prompt(ref_audio=str(d / "ref.wav"), ref_text=(d / "ref.txt").read_text().strip())
        return self.prompts[voice]

    def listen(self, x, sr):
        import librosa
        y = librosa.resample(x.astype(np.float32), orig_sr=sr, target_sr=16000)
        segs, _ = self.ears.transcribe(y, word_timestamps=True, language="en", beam_size=5, condition_on_previous_text=False)
        return [[round(float(w.start), 2), w.word.strip()] for s in segs for w in s.words]

    def record(self, path, voice, tempo=1.0, seed=7):
        path = Path(path)
        script = json.loads(path.read_text())
        t0 = time.time()
        pieces, words, t, worst, sr = [], [], 0.0, 1.0, 24000
        for i, scene in enumerate(script["scenes"]):
            toks = tokenize(scene["narration"])
            text = " ".join(s for _, s in toks)
            best = None
            for k in range(TRIES):
                # the first try always sounds the same; the others change from one run to the next, so a stubborn line can pass later
                self.torch.manual_seed(seed + (100 * k + int(os.environ.get("GITHUB_RUN_NUMBER", 0)) if k else 0))
                t1 = time.time()
                wav, sr = self.tts.generate_voice_clone(text=text, language="English", voice_clone_prompt=self.prompt(voice),
                                                        max_new_tokens=len(toks) * 9 + 60)
                x = np.asarray(wav[0], dtype=np.float32)
                heard = self.listen(x, sr)
                ok = score(toks, heard)
                print(f"  scene {i + 1} try {k + 1}: {len(x) / sr:.1f} s of sound in {time.time() - t1:.0f} s, words {ok:.2f}"
                      + ("" if ok >= 0.95 else f" | heard: {' '.join(w for _, w in heard)}"), flush=True)
                if best is None or ok > best[0]:
                    best = (ok, x, heard)
                if ok >= 0.95:
                    break
            ok, x, heard = best
            worst = min(worst, ok)
            words += [[round(t + s, 2), w] for s, w in heard]
            pieces += [x, np.zeros(int(GAP * sr), dtype=np.float32)]
            t += len(x) / sr + int(GAP * sr) / sr
        if worst < 0.85:
            print(f"{path.name}: a scene still reads wrong after {TRIES} tries (words {worst:.2f}); not saved")
            return False
        y = np.concatenate(pieces)
        y *= 0.89 / (float(np.max(np.abs(y))) or 1.0)
        stem = f"{script['id']}.{voice}"
        sf.write(path.parent / f"{stem}.mp3", y, sr, format="MP3")
        (path.parent / f"{stem}.words.json").write_text(json.dumps(words))
        for old in path.parent.glob(f"{script['id']}.*"):   # the same script in an earlier voice: git keeps it, the folder need not
            if old.name.endswith((".mp3", ".words.json")) and not old.name.startswith(stem + "."):
                old.unlink()
        script["recording"] = {"audio": f"{stem}.mp3", "words": f"{stem}.words.json", "tempo": tempo}
        path.write_text(json.dumps(script, indent=1, ensure_ascii=False) + "\n")
        print(f"{path.name}: {t:.1f} s recorded in {time.time() - t0:.0f} s (worst scene {worst:.2f})", flush=True)
        return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("script", nargs="?")
    ap.add_argument("--voice")
    ap.add_argument("--tempo", type=float, default=1.0)
    ap.add_argument("--seed", type=int, default=7)
    ap.add_argument("--pending", action="store_true")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--channel", help="with --pending: only this channel")
    ap.add_argument("--max", type=int, default=60, help="scripts per run")
    ap.add_argument("--minutes", type=int, default=200, help="start no new script after this long")
    ap.add_argument("--save", help="command that saves the finished recordings; runs after every few scripts, so a long list helps the publisher at once")
    a = ap.parse_args()
    jobs = pending(a.channel) if a.pending else [(Path(a.script), a.voice, a.tempo)]
    if a.check:
        print(f"pending={'true' if jobs else 'false'}")
        return
    if not jobs:
        return print("nothing to record")
    st, t0, done = Studio(), time.time(), []
    saved = t0
    for n, (p, v, t) in enumerate(jobs[:a.max]):
        if n and time.time() - t0 > a.minutes * 60:   # the job is cut at 300 minutes and a long video takes about 90
            print(f"out of time: {len(jobs) - n} left for the next run")
            break
        done.append(st.record(p, v, t, a.seed))
        long_next = n + 1 < len(jobs) and jobs[n + 1][0].stem[-3:-1] == "-l"   # a long video takes an hour: save what is ready before it
        if a.save and (time.time() - saved > 1200 or long_next):
            subprocess.run(["bash", "-c", a.save], check=False)
            saved = time.time()
    if not all(done):   # no red run for this: the next run tries again, and the publisher has a second voice
        print(f"::warning::{done.count(False)} script(s) could not be read correctly (see above)")


if __name__ == "__main__":
    main()
