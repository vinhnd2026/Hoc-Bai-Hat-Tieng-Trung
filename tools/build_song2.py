#!/usr/bin/env python3
"""Bài 2: 五十年以后 — ghép dữ liệu thành song.json + trang bài hát.

Dùng: python3 tools/build_song2.py
Dữ liệu nguồn: wushinian-yihou/data-parts/{lines,chars}.json
Đầu ra: songs/wushinian-yihou/{song.json,index.html,narration.txt,narration.json}
Chưa tạo voice thuyết minh (Anh dặn chưa vội) — voiceFiles rỗng, cảnh tự chạy
theo thời lượng mặc định; kịch bản narration soạn sẵn để gắn voice sau.

Đo mốc: faster-whisper (small, zh, word timestamps) trên audio thật
(YouTube yJqWHSQk2_4, 309.45s; kết quả ở wushinian-yihou/whisper.json),
đối chiếu sóng âm RMS 0.25s quanh đầu câu. Câu 1 此生 bắt đầu ~27.25s
(whisper nghe nhầm thành chữ khác, đối chiếu song song câu 5 此生最大的欢喜
ở 54.0s và 就是@31.28). Cấu trúc lặp kiểm chứng trên audio: đoạn 1 (câu
1-8) + điệp khúc (9-12, 9, 13-15), dạo giữa, đoạn 2 rút gọn (5-8) + điệp
khúc trọn, kết lặp 9, 13-15. Tổng 32 lượt hát.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PARTS = ROOT / "wushinian-yihou" / "data-parts"
OUT = ROOT / "songs" / "wushinian-yihou"

# (câu, bắt đầu, kết thúc) từng lượt hát, đo như ghi ở đầu file.
OCC = [
    # Đoạn 1
    (1, 27.25, 35.45), (2, 35.45, 41.20), (3, 41.20, 47.82), (4, 47.82, 54.00),
    (5, 54.00, 60.92), (6, 60.92, 67.35), (7, 67.35, 74.12), (8, 74.12, 79.20),
    # Điệp khúc 1
    (9, 80.46, 87.32), (10, 87.32, 93.86), (11, 93.86, 100.68), (12, 100.68, 108.50),
    (9, 109.96, 116.92), (13, 116.92, 124.06), (14, 124.06, 130.68), (15, 130.68, 141.80),
    # Đoạn 2 (rút gọn từ câu 5)
    (5, 165.64, 172.72), (6, 172.72, 179.10), (7, 179.10, 185.86), (8, 185.86, 190.90),
    # Điệp khúc 2
    (9, 192.24, 199.12), (10, 199.12, 205.74), (11, 205.74, 212.50), (12, 212.50, 220.20),
    (9, 221.74, 228.68), (13, 228.68, 235.38), (14, 235.38, 242.48), (15, 242.48, 252.60),
    # Kết — hát lại nửa sau điệp khúc
    (9, 254.58, 261.58), (13, 261.58, 268.14), (14, 268.14, 275.38), (15, 275.38, 285.50),
]

SECTIONS = [
    {"name": "Dạo đầu", "start": 0},
    {"name": "Đoạn 1", "start": 27.25},
    {"name": "Điệp khúc 1", "start": 80.46},
    {"name": "Dạo giữa", "start": 141.80},
    {"name": "Đoạn 2", "start": 165.64},
    {"name": "Điệp khúc 2", "start": 192.24},
    {"name": "Kết — hát lại", "start": 254.58},
    {"name": "Nhạc kết", "start": 285.50},
]

def main():
    lines = json.loads((PARTS / "lines.json").read_text(encoding="utf-8"))
    chars = json.loads((PARTS / "chars.json").read_text(encoding="utf-8"))
    assert [l["id"] for l in lines] == list(range(1, 16)), "thiếu/thừa câu"
    for l in lines:
        joined = "".join(w["zh"] for w in l["vocab"])
        assert joined == l["zh"], f"câu {l['id']}: ghép từ vựng {joined} != {l['zh']}"
    used = {c for l in lines for c in l["zh"]}
    missing = used - set(chars)
    assert not missing, f"thiếu chiết tự: {''.join(sorted(missing))}"

    song = {
        "slug": "wushinian-yihou",
        "titleZh": "五十年以后",
        "titleVi": "Năm Mươi Năm Sau",
        "singer": "海来阿木 (Hải Lai A Mộc)",
        "composer": "高川东 (Cao Xuyên Đông) — lời và nhạc, 文克津 phối khí",
        "mode": "audio",
        "sourceUrl": "https://www.youtube.com/watch?v=yJqWHSQk2_4",
        "sourceName": "Âm thanh tải từ YouTube, bản hát của Hải Lai A Mộc",
        "lines": lines,
        "chars": chars,
        "occurrences": [{"line": l, "start": s, "end": e} for l, s, e in OCC],
        "sections": SECTIONS,
        "voiceFiles": sorted(p.name for p in (OUT / "voice").glob("*.mp3")) if (OUT / "voice").exists() else [],
    }
    OUT.mkdir(parents=True, exist_ok=True)

    narration = []
    for l in lines:
        scenes = [f"Câu {l['id']}. {l['zh']}, đọc là {l['pinyin']}. Nghĩa là: {l['vi']}. Bây giờ mình học từng từ trong câu nhé."]
        for w in l["vocab"]:
            scenes.append(f"{w['zh']}, đọc là {w['pinyin']}, Hán Việt là {w['hanviet']}. Đây là {w['pos']}, nghĩa là {w['vi']}. {w.get('note','')}".strip())
        for g in l.get("grammar") or []:
            scenes.append(f"Ngữ pháp. {g['title']}. Mẫu câu: {g['pattern']}. {g['explain']} " +
                          (f"Ví dụ: {g['exampleZh']}, nghĩa là {g['exampleVi']}." if g.get("exampleZh") else ""))
        if l.get("culture"):
            scenes.append(f"Hình ảnh và văn hoá. {l['culture']}")
        scenes.append(f"Đã học xong các từ của câu {l['id']}. Bây giờ nghe lại câu hát nhé.")
        for si, text in enumerate(scenes, 1):
            narration.append({"line": l["id"], "scene": si,
                              "voiceFile": f"voice/cau-{l['id']:02d}-canh-{si:02d}.mp3",
                              "text": text})
    (OUT / "narration.json").write_text(json.dumps(narration, ensure_ascii=False, indent=1), encoding="utf-8")
    (OUT / "narration.txt").write_text(
        "\n\n".join(f"[{n['voiceFile']}]\n{n['text']}" for n in narration), encoding="utf-8")
    print(f"Lời thuyết minh: {len(narration)} cảnh, {sum(len(n['text']) for n in narration)} ký tự (chưa tạo voice)")
    (OUT / "song.json").write_text(json.dumps(song, ensure_ascii=False, indent=1), encoding="utf-8")

    template = (ROOT / "tools" / "song-template.html").read_text(encoding="utf-8")
    html = template.replace("/*__SONG_DATA__*/", json.dumps(song, ensure_ascii=False))
    html = html.replace(
        "<title>爱江山更爱美人 — Yêu Giang Sơn Càng Yêu Mỹ Nhân | Học tiếng Trung qua bài hát</title>",
        "<title>五十年以后 — Năm Mươi Năm Sau | Học tiếng Trung qua bài hát</title>")
    html = html.replace(
        'content="Học tiếng Trung qua bài hát 爱江山更爱美人 (Lý Lệ Phân) như xem video: nghe trọn bài với phụ đề pinyin, học từng câu — học từ trước, giải thích, rồi phát lại câu."',
        'content="Học tiếng Trung qua bài hát 五十年以后 (Hải Lai A Mộc) như xem video: nghe trọn bài với phụ đề pinyin, học từng câu — học từ trước, giải thích, rồi phát lại câu."')
    html = html.replace(
        '<div class="stage-title">爱江山更爱美人 <span>· Yêu Giang Sơn Càng Yêu Mỹ Nhân · Lý Lệ Phân</span></div>',
        '<div class="stage-title">五十年以后 <span>· Năm Mươi Năm Sau · Hải Lai A Mộc</span></div>')
    html = html.replace('<body class="app-body">', '<body class="app-body song-50">')
    html = html.replace('<div class="petals" id="petals"></div>',
                        '<div class="petals" id="petals"></div>' + '<svg class="sunset-scene" viewBox="0 0 800 600" preserveAspectRatio="xMidYMax slice" aria-hidden="true">\n<path d="M0 600 L0 528 Q200 512 400 524 Q600 536 800 520 L800 600 Z" fill="rgba(46,32,44,.55)"/>\n<g stroke="rgba(255,205,140,.5)" stroke-width="3" stroke-linecap="round">\n<path d="M120 556 q34 -8 68 0"/><path d="M300 574 q30 -7 60 0"/><path d="M520 560 q34 -8 68 0"/><path d="M640 582 q26 -6 52 0"/></g>\n<g transform="translate(-150,6)" fill="rgba(30,20,26,.88)" stroke="rgba(30,20,26,.88)">\n<path d="M588 452 L612 452 L606 512 L594 512 Z" stroke="none"/>\n<path d="M560 506 L648 506 L642 524 L566 524 Z" stroke="none"/>\n<path d="M642 470 L654 470 L648 512 L638 512 Z" stroke="none"/>\n<path d="M548 532 Q604 548 664 532" fill="none" stroke-width="7" stroke-linecap="round"/>\n<path d="M576 524 L566 540 M636 524 L646 540" fill="none" stroke-width="6" stroke-linecap="round"/>\n</g></svg>')
    assert "爱江山" not in html, "còn sót tên bài 1 trong trang bài 2"
    (OUT / "index.html").write_text(html, encoding="utf-8")
    print(f"OK: {len(lines)} câu, {len(chars)} chữ, {len(OCC)} lượt hát -> {OUT}")

if __name__ == "__main__":
    main()
