#!/usr/bin/env python3
"""Đóng gói trang bài hát thành MỘT file HTML duy nhất:
CSS + JS + dữ liệu + âm thanh (base64) nhúng sẵn, mở offline như xem video.
Đầu ra: ~/workspace/your_files/hoc-bai-hat-tieng-trung/Yeu-Giang-Son-Cang-Yeu-My-Nhan.html
"""
import base64
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SONG = ROOT / "songs" / "ai-jiangshan-geng-ai-meiren"
OUT = Path.home() / "workspace/your_files/hoc-bai-hat-tieng-trung/Yeu-Giang-Son-Cang-Yeu-My-Nhan.html"

html = (SONG / "index.html").read_text(encoding="utf-8")
css = (ROOT / "assets/app.css").read_text(encoding="utf-8")
js = (ROOT / "assets/app.js").read_text(encoding="utf-8")
audio_b64 = base64.b64encode((SONG / "audio.mp3").read_bytes()).decode()

html = html.replace('<link rel="stylesheet" href="../../assets/app.css">',
                    "<style>\n" + css + "\n</style>")
html = html.replace('<script src="../../assets/app.js"></script>',
                    "<script>\n" + js + "\n</script>")
html = html.replace('"mode": "youtube"', '"mode": "audio"')
html = html.replace('<audio id="audio" preload="metadata">',
                    '<audio id="audio" preload="metadata" src="data:audio/mpeg;base64,' + audio_b64 + '">')
html = html.replace('href="../../index.html"', 'href="#"')
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(html, encoding="utf-8")
print(f"OK: {OUT} ({OUT.stat().st_size/1024/1024:.1f} MB)")
