import json, sys, time
sys.path.insert(0, "/home/hatch/workspace/song-learning/wo-yuan-tian-yuan-di-bu-yuan-ni/pylibs")
from faster_whisper import WhisperModel

t0 = time.time()
model_name = sys.argv[1] if len(sys.argv) > 1 else "medium"
out = sys.argv[2] if len(sys.argv) > 2 else "whisper.json"
print(f"loading {model_name}", flush=True)
model = WhisperModel(model_name, device="cpu", compute_type="int8", cpu_threads=4)
print(f"loaded in {time.time()-t0:.1f}s, transcribing", flush=True)
import numpy as np
audio = np.fromfile("audio-16k.f32", dtype=np.float32)
print(f"audio samples {len(audio)} = {len(audio)/16000:.3f}s", flush=True)
segments, info = model.transcribe(
    audio,
    language="zh",
    beam_size=5,
    word_timestamps=True,
    vad_filter=False,
    condition_on_previous_text=False,
)
print("info", info.language, info.language_probability, info.duration, flush=True)
rows = []
for s in segments:
    row = {
        "start": round(s.start, 3),
        "end": round(s.end, 3),
        "text": s.text.strip(),
        "avg_logprob": round(s.avg_logprob, 4),
        "no_speech_prob": round(s.no_speech_prob, 4),
        "words": [
            {"w": w.word, "start": round(w.start, 3), "end": round(w.end, 3),
             "prob": round(w.probability, 4)}
            for w in (s.words or [])
        ],
    }
    rows.append(row)
    print(f"[{row['start']:7.2f}-{row['end']:7.2f}] {row['text']}", flush=True)
with open(out, "w", encoding="utf-8") as f:
    json.dump({"model": model_name, "language": info.language,
               "duration": info.duration, "segments": rows},
              f, ensure_ascii=False, indent=1)
print(f"DONE {len(rows)} segments in {time.time()-t0:.1f}s -> {out}", flush=True)
