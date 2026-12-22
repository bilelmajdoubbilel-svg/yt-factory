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
REF = "This man won and lost the same NBA game. He even scored for both teams. And nobody could believe it."
torch.manual_seed(7); t = time.time()
w, sr = m.generate_voice_design(text=REF, language="English", instruct=D, max_new_tokens=220)
sf.write(out / "ref.wav", w[0], sr); (out / "ref.txt").write_text(REF + "\n"); (out / "design.txt").write_text(D + "\n")
print(key, "audio", round(len(w[0]) / sr, 2), "s, took", round(time.time() - t, 1), "s", flush=True)
