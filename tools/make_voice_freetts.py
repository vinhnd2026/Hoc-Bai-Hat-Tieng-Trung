#!/usr/bin/env python3
"""Tạo voice thuyết minh giọng nam đa ngôn ngữ Yunfan qua free-tts.online (miễn phí, không đăng ký).
Lời đọc: giữ chữ Hán, bỏ cụm 'đọc là <pinyin>'. Đã có file thì bỏ qua; dừng ngay nếu bị giới hạn tốc độ.
"""
import json, re, subprocess, sys, time, urllib.request, urllib.error
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SONG = ROOT / "songs/ai-jiangshan-geng-ai-meiren"
VOICE = "zh-CN-YunfanMultilingualNeural"

def tts_text(t):
    t = re.sub(r",?\s*đọc là [^.,;]+", "", t)
    return re.sub(r"\s+", " ", t).replace(" .", ".").replace(" ,", ",").strip()

def synth(text):
    body = json.dumps({"text": text, "voice": VOICE, "rate": "+0%", "pitch": "+0Hz", "volume": "+0%"})
    r = subprocess.run(["curl", "-sS", "--fail", "--retry", "2", "-X", "POST",
                        "https://free-tts.online/api/tts", "-H", "Content-Type: application/json",
                        "-d", body], capture_output=True, timeout=180)
    if r.returncode != 0:
        raise RuntimeError(r.stderr.decode()[:200])
    return r.stdout

def main():
    narration = json.loads((SONG / "narration.json").read_text(encoding="utf-8"))
    out_dir = SONG / "voice"; out_dir.mkdir(exist_ok=True)
    only = sys.argv[1] if len(sys.argv) > 1 else None
    done = skip = fail = 0
    for n in narration:
        name = f"cau-{n['line']:02d}-canh-{n['scene']:02d}.mp3"
        if only and only not in name:
            continue
        out = out_dir / name
        if out.exists() and out.stat().st_size > 10000 and not only:
            skip += 1; continue
        text = tts_text(n["text"])
        for attempt in range(3):
            try:
                audio = synth(text)
                if len(audio) < 5000:
                    raise ValueError(f"audio quá nhỏ {len(audio)}")
                tmp = out.with_suffix(".tmp.mp3"); tmp.write_bytes(audio)
                subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(tmp),
                                "-codec:a", "libmp3lame", "-b:a", "64k", str(out)], check=True)
                tmp.unlink()
                done += 1; print("ok", name, out.stat().st_size, flush=True); break
            except urllib.error.HTTPError as e:
                print("HTTP", e.code, name, e.read()[:200], flush=True)
                if e.code in (403, 429):
                    print("STOP rate limit"); return
                time.sleep(5)
            except Exception as e:
                print("retry", name, attempt, type(e).__name__, e, flush=True); time.sleep(5)
        else:
            fail += 1; print("FAIL", name, flush=True)
        time.sleep(0.6)
    print("DONE ok", done, "skip", skip, "fail", fail)

if __name__ == "__main__":
    main()
