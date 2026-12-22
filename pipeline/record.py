"""Record a script's narration with the channel's own open voice (free, no key, no credits).

    python pipeline/record.py <script.json> --voice <name> [--tempo 1.0]

The voice lives in assets/voices/<name>/: ref.wav (a short clip that was designed from a written description,
not copied from a person) and ref.txt (its words). Qwen3-TTS Base (Apache-2.0) reads each scene in that voice on a
plain CPU, Whisper (MIT) listens back, and a scene whose words come out wrong is read again. The result is
<id>.<name>.mp3 and <id>.<name>.words.json beside the script, named in the script's "recording" key, so the
publishing robot never needs the voice model.
"""
import argparse
import difflib
import json
import re
import sys
import time
from pathlib import Path

import numpy as np
import soundfile as sf

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).parent))
from voice import _key, tokenize  # noqa: E402

MODEL = "Qwen/Qwen3-TTS-12Hz-1.7B-Base"
EARS = "small.en"
GAP = 0.3          # silence between scenes; pipeline/voice.py trims every pause again
TRIES = 3


def score(tokens, heard):
    """0..1: how much of the scene was heard back in the right order."""
    said = [_key(d) for d, _ in tokens]
    got = [_key(w) for _, w in heard]
    return difflib.SequenceMatcher(None, said, got, autojunk=False).ratio()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("script")
    ap.add_argument("--voice", required=True)
    ap.add_argument("--tempo", type=float, default=1.0)
    ap.add_argument("--seed", type=int, default=7)
    a = ap.parse_args()
    import torch
    from faster_whisper import WhisperModel
    from qwen_tts import Qwen3TTSModel

    path = Path(a.script)
    script = json.loads(path.read_text())
    vdir = ROOT / "assets" / "voices" / a.voice
    t0 = time.time()
    ears = WhisperModel(EARS, device="cpu", compute_type="int8")
    tts = Qwen3TTSModel.from_pretrained(MODEL, device_map="cpu", dtype=torch.float32)
    prompt = tts.create_voice_clone_prompt(ref_audio=str(vdir / "ref.wav"), ref_text=(vdir / "ref.txt").read_text().strip())
    print(f"models ready in {time.time() - t0:.0f} s", flush=True)

    def listen(x, sr):
        import librosa
        y = librosa.resample(x.astype(np.float32), orig_sr=sr, target_sr=16000)
        segs, _ = ears.transcribe(y, word_timestamps=True, language="en", beam_size=5, condition_on_previous_text=False)
        return [[round(float(w.start), 2), w.word.strip()] for s in segs for w in s.words]

    pieces, words, t, worst = [], [], 0.0, 1.0
    for i, scene in enumerate(script["scenes"]):
        toks = tokenize(scene["narration"])
        text = " ".join(s for _, s in toks)
        best = None
        for k in range(TRIES):
            torch.manual_seed(a.seed + 100 * k)
            t1 = time.time()
            wav, sr = tts.generate_voice_clone(text=text, language="English", voice_clone_prompt=prompt,
                                               max_new_tokens=int(len(toks) * 9 + 60))
            x = np.asarray(wav[0], dtype=np.float32)
            heard = listen(x, sr)
            ok = score(toks, heard)
            print(f"scene {i + 1} try {k + 1}: {len(x) / sr:.1f} s of sound in {time.time() - t1:.0f} s, words {ok:.2f}", flush=True)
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
        sys.exit(f"a scene still reads wrong after {TRIES} tries (words {worst:.2f}); nothing saved")
    y = np.concatenate(pieces)
    y *= 0.89 / (float(np.max(np.abs(y))) or 1.0)
    stem = f"{script['id']}.{a.voice}"
    sf.write(path.parent / f"{stem}.mp3", y, sr, format="MP3")
    (path.parent / f"{stem}.words.json").write_text(json.dumps(words))
    script["recording"] = {"audio": f"{stem}.mp3", "words": f"{stem}.words.json", "tempo": a.tempo}
    path.write_text(json.dumps(script, indent=1, ensure_ascii=False) + "\n")
    print(f"recorded {t:.1f} s in {time.time() - t0:.0f} s (worst scene {worst:.2f})")


if __name__ == "__main__":
    main()
