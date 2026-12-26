import json, os, sys, torch, torchaudio as ta
from chatterbox.mtl_tts import ChatterboxMultilingualTTS

torch.set_num_threads(2)
model = ChatterboxMultilingualTTS.from_pretrained(device="cpu")
data = json.load(open("shorts.json"))
os.makedirs("audio", exist_ok=True)
for name, s in data.items():
    for i, sc in enumerate(s["scenes"]):
        out = f"audio/{name}_{i}.wav"
        if os.path.exists(out):
            continue
        wav = model.generate(sc["text"], language_id="es", exaggeration=0.75, cfg_weight=0.45, temperature=0.8)
        ta.save(out, wav, model.sr)
        print("done", out, flush=True)
