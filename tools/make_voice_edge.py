#!/usr/bin/env python3
"""Tạo voice thuyết minh bằng giọng Azure miễn phí qua Edge TTS.
Tiếng Việt: vi-VN-NamMinhNeural. Chữ Hán: zh-CN-YunxiNeural.
Chạy: ~/workspace/edge-tts-venv/bin/python tools/make_voice_edge.py [câu-bắt-đầu] [câu-kết-thúc]
File ra: songs/ai-jiangshan-geng-ai-meiren/voice/cau-XX-canh-YY.mp3 (đã có thì bỏ qua, --force để tạo lại)
"""
import asyncio, json, os, re, ssl, subprocess, sys, tempfile
from pathlib import Path

# Máy này đi qua egress proxy có CA riêng; edge-tts mặc định dùng certifi nên phải trỏ lại.
import edge_tts.network, edge_tts.communicate, edge_tts.voices
_ctx = ssl.create_default_context(cafile=os.environ.get("SSL_CERT_FILE", "/run/hatch/egress-tls/ca-bundle.pem"))
edge_tts.network.SSL_CTX = _ctx
edge_tts.communicate.SSL_CTX = _ctx
edge_tts.voices.SSL_CTX = _ctx
import edge_tts

ROOT = Path(__file__).resolve().parent.parent
SONG = ROOT / "songs/ai-jiangshan-geng-ai-meiren"
PROXY = os.environ.get("https_proxy") or os.environ.get("HTTPS_PROXY")
HAN = re.compile(r"([\u4e00-\u9fff]+)")

def segments(text):
    out = []
    for part in HAN.split(text):
        if not part or not part.strip(" ,.;:!?"):
            continue
        voice = "zh-CN-YunxiNeural" if HAN.fullmatch(part.strip()) else "vi-VN-NamMinhNeural"
        out.append((voice, part.strip()))
    return out

async def synth(text, out_mp3):
    segs = segments(text)
    with tempfile.TemporaryDirectory() as td:
        parts = []
        for i, (voice, chunk) in enumerate(segs):
            p = f"{td}/part-{i:02d}.mp3"
            await edge_tts.Communicate(chunk, voice, proxy=PROXY).save(p)
            parts.append(p)
        lst = f"{td}/list.txt"
        Path(lst).write_text("".join(f"file '{p}'\n" for p in parts))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0",
                        "-i", lst, "-codec:a", "libmp3lame", "-b:a", "64k", str(out_mp3)], check=True)

async def main():
    args = [a for a in sys.argv[1:] if a != "--force"]
    force = "--force" in sys.argv
    start = int(args[0]) if len(args) > 0 else 1
    end = int(args[1]) if len(args) > 1 else 23
    narration = json.loads((SONG / "narration.json").read_text(encoding="utf-8"))
    out_dir = SONG / "voice"; out_dir.mkdir(exist_ok=True)
    todo = [n for n in narration if start <= n["line"] <= end]
    for n in todo:
        name = f"cau-{n['line']:02d}-canh-{n['scene']:02d}.mp3"
        out = out_dir / name
        if out.exists() and out.stat().st_size > 10000 and not force:
            print("skip", name); continue
        for attempt in range(3):
            try:
                await synth(n["text"], out); break
            except Exception as e:
                print("retry", name, attempt, type(e).__name__, e)
                await asyncio.sleep(3)
        else:
            print("FAIL", name); continue
        print("ok", name, out.stat().st_size, flush=True)

if __name__ == "__main__":
    asyncio.run(main())
