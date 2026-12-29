"""hear.py <shard> <of>: can a listener still follow every voice at a faster pace? Prints how much of the words a speech recogniser hears back."""
import sys, json, glob, tempfile, subprocess, contextlib, io, statistics as st
from pathlib import Path
sys.path.insert(0, "pipeline")
import voice as V, record as R
import soundfile as sf
S = R.Studio.__new__(R.Studio); from faster_whisper import WhisperModel
S.ears = R.load(lambda m: WhisperModel(m, device="cpu", compute_type="int8"), R.EARS, "whisper-small-en")
i, n = int(sys.argv[1]), int(sys.argv[2])
def hear(wav):
    import numpy as np
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(wav), "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], check=True, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE).stdout, dtype=np.float32)
    segs, _ = S.ears.transcribe(x, language="en", word_timestamps=True, condition_on_previous_text=False)
    return [(w.start, w.word) for s in segs for w in s.words]
own = {Path(c).stem: (json.load(open(c)).get("own_voice") or {}).get("name") for c in glob.glob("channels/*.json")}
own = sorted((c, v) for c, v in own.items() if v)[i::n]
for c, v in own:
    done = [p for p in sorted(glob.glob(f"content/{c}/*/*.{v}.mp3")) if "-l1." not in p][:3]; rows = {}
    for mode in ("200", "230", "250", "265"):
        got = []; tempi = []
        for p in done:
            f = Path(p.rsplit(".", 2)[0] + ".json"); d = json.loads(f.read_text())
            if (d.get("recording") or {}).get("audio") != Path(p).name: continue
            d["recording"]["pace"] = int(mode); V.FASTEST = 1.8 if int(mode) > 230 else 1.55
            with tempfile.TemporaryDirectory() as t, contextlib.redirect_stdout(io.StringIO()):
                (Path(t) / "assets").mkdir(); keep = V.lay; V.lay = lambda s, b, o, k: (tempi.append(k) if o else None, keep(s, b, o, k))[1]
                V.from_recording(d, f.parent, Path(t)); V.lay = keep
                h = hear(Path(t) / "assets" / "voice.wav")
            got.append(R.score([tok for s in d["scenes"] for tok in V.tokenize(s["narration"])], h))
        if got: rows[mode] = (round(st.mean(got), 3), round(min(got), 3), round(max(tempi), 2))
    ref = Path("assets/voices") / v
    if not rows:
        words = (ref / "ref.txt").read_text().strip(); x, sr = sf.read(ref / "ref.wav"); wpm = 60 * len(words.split()) / (len(x) / sr)
        for mode in ("200", "230", "250", "265"):
            k = max(1, min(1.8, int(mode) / wpm / 1.08))
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(ref / "ref.wav"), "-af", f"atempo={k:.3f}", "/tmp/r.wav"], check=True, stdin=subprocess.DEVNULL)
            rows[mode] = (round(R.score([(w, w) for w in words.split()], hear("/tmp/r.wav")), 3), "sample", round(k, 2))
    print("HEAR", c, v, json.dumps(rows), flush=True)
