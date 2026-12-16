#!/usr/bin/env python3
"""Bài 3: 我怨天怨地不怨你 — ghép dữ liệu thành song.json + trang bài hát.

Dùng: python3 tools/build_song3.py
Dữ liệu nguồn: wo-yuan-tian-yuan-di-bu-yuan-ni/data-parts/{lines,chars}.json
Đầu ra: songs/wo-yuan-tian-yuan-di-bu-yuan-ni/{song.json,index.html,narration.txt,narration.json}
Chưa tạo voice thuyết minh (như bài 2) — voiceFiles rỗng, cảnh tự chạy
theo thời lượng mặc định; kịch bản narration soạn sẵn để gắn voice sau.

Audio: bản DJ Anh gửi (YouTube IHSu9bEGS-k, 399.78s) = cùng một bản thu
~198s phát 2 vòng nối nhau (tương quan sóng âm 0.963 khi dịch +199.033s).
Mỗi vòng 2 lượt đoạn+điệp khúc, tổng 4 lượt hát, 40 occurrences.
Mốc: faster-whisper medium zh word timestamps + đối chiếu sóng âm
(wo-yuan-tian-yuan-di-bu-yuan-ni/lyrics-timing.md). Lời đối chiếu nguồn
lyricpinyin.com khớp credit 徐嘉良/王亚东; không có nguồn lời chính thức
của đúng bản 烟嗓船长 — 惦记/怜惜/落心里 dựa nguồn đó + đa số lượt hát.
Câu đầu lượt 1 đặt 21.10 (giọng rõ ~21.30, whisper cho 20.56).
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PARTS = ROOT / "wo-yuan-tian-yuan-di-bu-yuan-ni" / "data-parts"
OUT = ROOT / "songs" / "wo-yuan-tian-yuan-di-bu-yuan-ni"

# (câu, bắt đầu, kết thúc) từng lượt hát, đo như ghi ở đầu file.
OCC = [
    # Lượt 1 (vòng 1): đoạn câu 1-4, điệp khúc 5-7, lặp 5, 8-9
    (1, 21.10, 27.18), (2, 27.18, 34.76), (3, 34.76, 41.54), (4, 41.54, 48.92),
    (5, 48.92, 54.40), (6, 54.40, 61.26), (7, 61.26, 68.56),
    (5, 68.56, 73.92), (8, 73.92, 80.60), (9, 80.60, 86.30),
    # Lượt 2 (vòng 1, sau dạo giữa DJ không lời 86.30-107.55)
    (1, 107.55, 113.94), (2, 113.94, 121.20), (3, 121.20, 127.80), (4, 127.80, 135.56),
    (5, 135.56, 140.88), (6, 140.88, 147.72), (7, 147.72, 155.16),
    (5, 155.16, 160.40), (8, 160.40, 166.96), (9, 166.96, 173.00),
    # Lượt 3 = lượt 1 + 199.033 (vòng 2, bản thu lặp nguyên vẹn)
    (1, 220.13, 226.21), (2, 226.21, 233.79), (3, 233.79, 240.57), (4, 240.57, 247.95),
    (5, 247.95, 253.43), (6, 253.43, 260.29), (7, 260.29, 267.59),
    (5, 267.59, 272.95), (8, 272.95, 279.63), (9, 279.63, 285.33),
    # Lượt 4 = lượt 2 + 199.033
    (1, 306.58, 312.97), (2, 312.97, 320.23), (3, 320.23, 326.83), (4, 326.83, 334.59),
    (5, 334.59, 339.91), (6, 339.91, 346.75), (7, 346.75, 354.19),
    (5, 354.19, 359.43), (8, 359.43, 365.99), (9, 365.99, 372.03),
]

SECTIONS = [
    {"name": "Dạo đầu", "start": 0},
    {"name": "Đoạn 1", "start": 21.10},
    {"name": "Điệp khúc 1", "start": 48.92},
    {"name": "Dạo giữa DJ", "start": 86.30},
    {"name": "Đoạn 2", "start": 107.55},
    {"name": "Điệp khúc 2", "start": 135.56},
    {"name": "Nhạc kết vòng 1", "start": 173.00},
    {"name": "Dạo đầu vòng 2", "start": 199.03},
    {"name": "Đoạn 3", "start": 220.13},
    {"name": "Điệp khúc 3", "start": 247.95},
    {"name": "Dạo giữa DJ vòng 2", "start": 285.33},
    {"name": "Đoạn 4", "start": 306.58},
    {"name": "Điệp khúc 4", "start": 334.59},
    {"name": "Kết — nhạc kết", "start": 372.03},
]

def main():
    lines = json.loads((PARTS / "lines.json").read_text(encoding="utf-8"))
    chars = json.loads((PARTS / "chars.json").read_text(encoding="utf-8"))
    assert [l["id"] for l in lines] == list(range(1, 10)), "thiếu/thừa câu"
    for l in lines:
        joined = "".join(w["zh"] for w in l["vocab"])
        assert joined == l["zh"], f"câu {l['id']}: ghép từ vựng {joined} != {l['zh']}"
    used = {c for l in lines for c in l["zh"]}
    missing = used - set(chars)
    assert not missing, f"thiếu chiết tự: {''.join(sorted(missing))}"

    song = {
        "slug": "wo-yuan-tian-yuan-di-bu-yuan-ni",
        "titleZh": "我怨天怨地不怨你",
        "titleVi": "Anh Oán Trời Oán Đất Không Oán Em",
        "singer": "烟嗓船长 (Yên Tảng Thuyền Trưởng)",
        "composer": "徐嘉良 (Từ Gia Lương) nhạc, 刘于谦 (Lưu Vu Khiêm) lời, 王亚东 (Vương Á Đông) phối khí",
        "mode": "audio",
        "sourceUrl": "https://www.youtube.com/watch?v=IHSu9bEGS-k",
        "sourceName": "Âm thanh tải từ YouTube, bản DJ của Yên Tảng Thuyền Trưởng",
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
        "<title>我怨天怨地不怨你 — Anh Oán Trời Oán Đất Không Oán Em | Học tiếng Trung qua bài hát</title>")
    html = html.replace(
        'content="Học tiếng Trung qua bài hát 爱江山更爱美人 (Lý Lệ Phân) như xem video: nghe trọn bài với phụ đề pinyin, học từng câu — học từ trước, giải thích, rồi phát lại câu."',
        'content="Học tiếng Trung qua bài hát 我怨天怨地不怨你 (Yên Tảng Thuyền Trưởng) như xem video: nghe trọn bài với phụ đề pinyin, học từng câu — học từ trước, giải thích, rồi phát lại câu."')
    html = html.replace(
        '<div class="stage-title">爱江山更爱美人 <span>· Yêu Giang Sơn Càng Yêu Mỹ Nhân · Lý Lệ Phân</span></div>',
        '<div class="stage-title">我怨天怨地不怨你 <span>· Anh Oán Trời Oán Đất Không Oán Em · Yên Tảng Thuyền Trưởng</span></div>')
    html = html.replace('<body class="app-body">', '<body class="app-body song-yuan">')
    html = html.replace('<div class="petals" id="petals"></div>',
                        '<div class="petals" id="petals"></div>' + '''<svg class="rain-scene" viewBox="0 0 800 600" preserveAspectRatio="xMidYMax slice" aria-hidden="true">
<path d="M0 600 L0 540 Q200 526 400 536 Q600 546 800 532 L800 600 Z" fill="rgba(10,22,36,.55)"/>
<g stroke="rgba(170,200,235,.4)" stroke-width="2.4" stroke-linecap="round">
<path d="M90 566 q30 -6 60 0"/><path d="M280 582 q26 -5 52 0"/><path d="M500 570 q30 -6 60 0"/><path d="M650 586 q24 -5 48 0"/></g>
<g fill="rgba(6,14,24,.9)">
<path d="M596 470 Q640 428 684 470 Q662 458 640 458 Q618 458 596 470 Z"/>
<rect x="638" y="452" width="4" height="66" rx="2"/>
<path d="M640 518 q0 14 -12 14" fill="none" stroke="rgba(6,14,24,.9)" stroke-width="4" stroke-linecap="round"/>
<circle cx="640" cy="486" r="11"/>
<path d="M640 497 Q624 512 626 544 L654 544 Q656 512 640 497 Z"/>
</g></svg>''')
    assert "爱江山" not in html, "còn sót tên bài 1 trong trang bài 3"
    assert 'class="app-body song-yuan"' in html, "thiếu class nền bài 3"
    assert "rain-scene" in html, "thiếu svg nền mưa"
    assert "/*__SONG_DATA__*/" not in html, "chưa nhúng dữ liệu bài"
    (OUT / "index.html").write_text(html, encoding="utf-8")
    print(f"OK: {len(lines)} câu, {len(chars)} chữ, {len(OCC)} lượt hát -> {OUT}")

if __name__ == "__main__":
    main()
