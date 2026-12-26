import json, os, subprocess, sys, re

W, H = 1080, 1920
PAD = 0.3  # silence after each line
data = json.load(open("shorts.json"))
names = sys.argv[1:] or list(data)

def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).decode())

def run(cmd):
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

_wm = None
def word_times(wav, words):
    """Trim babble/silence after the script, return (trimmed_wav, word times, duration)."""
    global _wm
    import numpy as np
    from faster_whisper import WhisperModel
    if _wm is None:
        _wm = WhisperModel("small", device="cpu", compute_type="int8")
    raw = subprocess.check_output(["ffmpeg","-v","error","-i",wav,"-f","s16le","-ac","1","-ar","16000","-"])
    audio = np.frombuffer(raw, np.int16).astype(np.float32)/32768
    segs, _ = _wm.transcribe(audio, language="es", word_timestamps=True)
    ww = [w for s in segs for w in s.words]
    N = len(words)
    import unicodedata
    norm = lambda x: "".join(c for c in unicodedata.normalize("NFD", x.lower()) if c.isalpha())
    last = norm(words[-1]); idx = None
    for k in range(min(len(ww), N + 4) - 1, -1, -1):
        if norm(ww[k].word) == last or (last and norm(ww[k].word).startswith(last[:4])):
            idx = k; break
    if idx is None:
        idx = len(ww) - 1 if len(ww) <= N + 1 else N - 1
    end = ww[idx].end + 0.18 if ww else dur(wav)
    end = min(end, dur(wav))
    tw = wav.replace(".wav", "_trim.wav")
    run(["ffmpeg","-y","-i",wav,"-t",f"{end:.3f}","-af","afade=t=out:st=%.3f:d=0.08" % max(0,end-0.08),tw])
    if len(ww) >= N and abs(len(ww) - N) <= 1:
        return tw, [(w.start, w.end) for w in ww[:N]], end
    lens = [len(w) + 2 for w in words]
    tot = sum(lens); t = 0.1; span = end - 0.2; out = []
    for L in lens:
        dt = span * L / tot; out.append((t, t + dt)); t += dt
    return tw, out, end

def ts(t):
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"

def esc(w):
    return w.replace("{", "").replace("}", "")

for name in names:
    s = data[name]
    os.makedirs(f"build/{name}", exist_ok=True)
    events = []; t0 = 0.0; parts = []; apart = []
    for i, sc in enumerate(s["scenes"]):
        wav = f"audio/{name}_{i}.wav"
        words = sc["text"].split()
        wav, wt, d = word_times(wav, words)
        L = d + PAD
        # video part
        src = f"clips/{sc['clip']}.mp4"
        vp = f"build/{name}/v{i}.mp4"
        run(["ffmpeg", "-y", "-stream_loop", "-1", "-ss", str(sc["start"]), "-i", src, "-t", f"{L:.3f}",
             "-vf", f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps=30,setsar=1,"
                    f"eq=saturation=1.12:contrast=1.04",
             "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", vp])
        parts.append(vp)
        ap = f"build/{name}/a{i}.wav"
        run(["ffmpeg", "-y", "-i", wav, "-af", f"apad=pad_dur={PAD},aresample=48000", "-ac", "2", "-t", f"{L:.3f}", ap])
        apart.append(ap)
        # captions: chunks of up to 3 words, active word yellow + pop
        chunks = [list(range(k, min(k + 3, len(words)))) for k in range(0, len(words), 3)]
        for ch in chunks:
            for j in ch:
                st = t0 + wt[j][0]
                en = t0 + (wt[j + 1][0] if j + 1 < len(words) else min(wt[j][1] + 0.25, L))
                if j == ch[-1] and j + 1 < len(words):
                    en = t0 + wt[j + 1][0]
                txt = []
                for k in ch:
                    w = esc(words[k]).upper()
                    if k == j:
                        txt.append(r"{\c&H00E6FF&\fscx112\fscy112}" + w + r"{\c&HFFFFFF&\fscx100\fscy100}")
                    else:
                        txt.append(w)
                events.append((st, en, " ".join(txt)))
        t0 += L
    total = t0
    # hook title on top for first 3s
    hook = re.sub(r"[^\w\s¿?¡!.,]", "", esc(s["title"])).strip().upper()
    ass = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Poppins,100,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,1,0,0,0,100,100,1,0,1,7,3,5,60,60,0
Style: Hook,Poppins,76,&H00000000,&H00000000,&H00FFFFFF,&H00FFFFFF,1,0,0,0,100,100,0,0,3,20,0,8,80,80,250

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
Dialogue: 1,{ts(0)},{ts(3.2)},Hook,,0,0,0,,{{\\fad(150,250)}}{hook}
"""
    for st, en, txt in events:
        ass += f"Dialogue: 0,{ts(st)},{ts(en)},Cap,,0,0,0,,{{\\pos({W//2},{int(H*0.71)})}}{txt}\n"
    open(f"build/{name}/caps.ass", "w").write(ass)
    with open(f"build/{name}/v.txt", "w") as f:
        f.writelines(f"file '{os.path.basename(p)}'\n" for p in parts)
    with open(f"build/{name}/a.txt", "w") as f:
        f.writelines(f"file '{os.path.basename(p)}'\n" for p in apart)
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", f"build/{name}/v.txt", "-c", "copy", f"build/{name}/video.mp4"])
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", f"build/{name}/a.txt",
         "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", f"build/{name}/voice.wav"])
    os.makedirs("out", exist_ok=True)
    run(["ffmpeg", "-y", "-i", f"build/{name}/video.mp4", "-i", f"build/{name}/voice.wav",
         "-vf", f"ass=build/{name}/caps.ass", "-c:v", "libx264", "-preset", "veryfast", "-crf", "21",
         "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", f"out/{name}.mp4"])
    print("built", name, f"{total:.1f}s")
