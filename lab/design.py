"""One designed voice: python lab/design.py <key> <out dir>"""
import json, sys, time
from pathlib import Path
import soundfile as sf, torch
from huggingface_hub import model_info
from qwen_tts import Qwen3TTSModel
key, out = sys.argv[1], Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
D = json.loads(Path("lab/designs.json").read_text())[key]
M = "Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign"
print("license tag:", model_info(M).card_data.get("license"), "| revision", model_info(M).sha, flush=True)
t = time.time(); m = Qwen3TTSModel.from_pretrained(M, device_map="cpu", dtype=torch.float32); print("load", round(time.time() - t), "s", flush=True)
TEXT = ["This man won and lost the same NBA game. He even scored for both teams.",
        "An NBA team once scored eighteen points. In the whole game. And only lost by one."]
log = {}
for i, x in enumerate(TEXT):
    torch.manual_seed(7); t = time.time()
    w, sr = m.generate_voice_design(text=x, language="English", instruct=D)
    dur = len(w[0]) / sr; log[f"{key}{i+1}"] = [round(dur, 2), round(time.time() - t, 1)]
    sf.write(out / f"{key}{i+1}.wav", w[0], sr); print(key, i, "audio", round(dur, 2), "s, took", round(time.time() - t, 1), "s", flush=True)
(out / f"{key}.json").write_text(json.dumps(log))
