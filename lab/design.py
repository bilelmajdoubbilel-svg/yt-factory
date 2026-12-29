"""Designed voices for one channel: python lab/design.py <key>. Three takes per description; the ear checks the words."""
import json
import sys
import time
from pathlib import Path

import soundfile as sf
import torch
from qwen_tts import Qwen3TTSModel

sys.path.insert(0, "pipeline")
import record  # noqa: E402
from voice import tokenize  # noqa: E402

key = sys.argv[1]
d = json.loads(Path("lab/designs.json").read_text())[key]
m = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign", device_map="cpu", dtype=torch.float32)


class Ears(record.Studio):
    def __init__(self):
        from faster_whisper import WhisperModel
        self.ears = WhisperModel(record.EARS, device="cpu", compute_type="int8")


ears = Ears()
for seed in (3, 11, 28, 64, 91, 120):
    out = Path("lab_out") / f"{key}-{seed}"
    out.mkdir(parents=True, exist_ok=True)
    torch.manual_seed(seed)
    t = time.time()
    w, sr = m.generate_voice_design(text=d["ref"], language="English", instruct=d["design"], max_new_tokens=260)
    ok = record.score(tokenize(d["ref"]), ears.listen(w[0], sr))
    sf.write(out / "ref.wav", w[0], sr)
    (out / "ref.txt").write_text(d["ref"] + "\n")
    (out / "design.txt").write_text(d["design"] + "\n")
    (out / "check.json").write_text(json.dumps({"words": round(ok, 3), "seconds": round(len(w[0]) / sr, 2)}))
    print(key, seed, "words", round(ok, 2), "audio", round(len(w[0]) / sr, 2), "s, took", round(time.time() - t), "s", flush=True)
