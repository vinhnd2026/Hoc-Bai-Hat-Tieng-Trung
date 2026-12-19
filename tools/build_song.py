#!/usr/bin/env python3
"""Ghép dữ liệu từng phần thành song.json + trang bài hát.

Dùng: python3 tools/build_song.py
Dữ liệu nguồn: ai-jiangshan-geng-ai-meiren/data-parts/{lines-01-12,lines-13-23,chars-a,chars-b}.json
Đầu ra: songs/ai-jiangshan-geng-ai-meiren/{song.json,index.html}
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PARTS = ROOT / "ai-jiangshan-geng-ai-meiren" / "data-parts"
OUT = ROOT / "songs" / "ai-jiangshan-geng-ai-meiren"

# Mốc bắt đầu từng câu ở lượt hát đầu: đo bằng nhận diện giọng hát trên bản
# thu chính thức YouTube Rock Records (9oJoVtKoCzA, có thoại phim ở dạo đầu),
# rồi trừ 14.28s theo tương quan sóng âm để khớp bản âm thanh sạch dùng trong
# trang (OuAGLCNPjI0, cùng bản thu gốc, không thoại). Lượt 2 = lượt 1 + 120.8s.
FIRST_STARTS = [31.65,35.05,39.22,44.04,47.82,51.22,56.16,59.72,63.32,68.04,
                71.82,75.32,80.14,85.92,92.42,98.40,104.46,108.62,111.46,
                114.52,117.00,120.32,122.58]
FIRST_END = 127.64
OFFSET2 = 120.8
TAIL_STARTS = [248.48,253.22,255.28,259.22,261.22,264.72,267.40]  # câu 17-23
TAIL_END = 272.34

def occurrences():
    occ = []
    starts = FIRST_STARTS + [s + OFFSET2 for s in FIRST_STARTS]
    ends = FIRST_STARTS[1:] + [FIRST_END] + [s + OFFSET2 for s in FIRST_STARTS[1:]] + [FIRST_END + OFFSET2]
    ids = list(range(1, 24)) * 2
    for line, st, en in zip(ids, starts, ends):
        occ.append({"line": line, "start": round(st, 2), "end": round(en, 2)})
    tail_ends = TAIL_STARTS[1:] + [TAIL_END]
    for line, st, en in zip(range(17, 24), TAIL_STARTS, tail_ends):
        occ.append({"line": line, "start": st, "end": en})
    return occ

SECTIONS = [
    {"name": "Dạo đầu", "start": 0},
    {"name": "Đoạn 1", "start": 31.65},
    {"name": "Điệp khúc 1", "start": 80.14},
    {"name": "Dạo giữa", "start": 127.64},
    {"name": "Đoạn 2", "start": 152.90},
    {"name": "Điệp khúc 2", "start": 200.94},
    {"name": "Kết — hát lại", "start": 248.48},
    {"name": "Nhạc kết", "start": 272.34},
]


import re as _re
def clean_narration(t):
    """Lời thoại đọc thành tiếng: bỏ ký hiệu viết tắt, đọc như người dạy nói."""
    t = t.replace(" = ", " nghĩa là ")
    t = _re.sub(r"\bV1\b", "động từ thứ nhất", t)
    t = _re.sub(r"\bV2\b", "động từ thứ hai", t)
    t = _re.sub(r"\bV\b", "động từ", t)
    t = t.replace("A 又 B", "tính từ thứ nhất, rồi 又, rồi tính từ thứ hai")
    t = t.replace("不 A 不 B", "不, rồi tính từ hoặc động từ, rồi 不, rồi tính từ hoặc động từ")
    t = t.replace("AABB", "A A B B")
    t = t.replace(" + ", ", rồi ")
    t = _re.sub(r"(?<=[\w\u4e00-\u9fff])/(?=[\w\u4e00-\u9fff])", " hoặc ", t)
    t = _re.sub(r",?\s*đọc là [^.,;]+", "", t)  # pinyin chỉ hiện màn hình
    t = _re.sub(r"\s*\([a-zāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜ]+(?: [a-zāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜ]+)*\)", "", t)  # bỏ pinyin trong ngoặc, chỉ đọc chữ Hán
    t = _re.sub(r"\([a-zāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜ]+, ", "(", t)
    t = _re.sub(r"\([a-zāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜ]+(?: [a-zāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜ]+)*: ", "(", t)
    t = t.replace("(", ", ").replace(")", ",").replace("'", "").replace(":", ",")
    for a,b in [("胆量 dǎnliàng","胆量"),("名扬四海, míngyáng sìhǎi,","名扬四海,"),("名扬四海 míngyáng sìhǎi,","名扬四海,"),
                ("Tên riêng nên viết hoa pinyin, Huáng Hé.","Tên riêng nên viết hoa pinyin."),
                ("放心, fàngxīn, yên tâm","放心, yên tâm"),("放在心上 / 放心头","放在心上 hoặc 放心头")]:
        t=t.replace(a,b)
    t = t.replace("..", ".").replace(" .", ".").replace(" ,", ",").replace(",,", ",").replace(",;", ";").replace("Nghĩa là, ", "Nghĩa là ")
    return _re.sub(r"\s+", " ", t).strip()

def main():
    lines = json.loads((PARTS / "lines-01-12.json").read_text(encoding="utf-8")) + \
            json.loads((PARTS / "lines-13-23.json").read_text(encoding="utf-8"))
    chars = {}
    for name in ("chars-a.json", "chars-b.json"):
        chars.update(json.loads((PARTS / name).read_text(encoding="utf-8")))

    assert [l["id"] for l in lines] == list(range(1, 24)), "thiếu/thừa câu"
    for l in lines:
        joined = "".join(w["zh"] for w in l["vocab"])
        assert joined == l["zh"], f"câu {l['id']}: ghép từ vựng {joined} != {l['zh']}"
    used = {c for l in lines for c in l["zh"]}
    missing = used - set(chars)
    assert not missing, f"thiếu chiết tự: {''.join(sorted(missing))}"

    song = {
        "slug": "ai-jiangshan-geng-ai-meiren",
        "titleZh": "爱江山更爱美人",
        "titleVi": "Yêu Giang Sơn Càng Yêu Mỹ Nhân",
        "singer": "李丽芬 (Lý Lệ Phân)",
        "composer": "小虫 (Tiểu Trùng) — nhạc và lời",
        "mode": "audio",
        "sourceUrl": "https://www.youtube.com/watch?v=OuAGLCNPjI0",
        "sourceName": "Âm thanh tải từ YouTube, cùng bản thu gốc của Lý Lệ Phân",
        "lines": lines,
        "chars": chars,
        "occurrences": occurrences(),
        "sections": SECTIONS,
        "voiceFiles": sorted(p.name for p in (OUT / "voice").glob("*.mp3")) if (OUT / "voice").exists() else [],
    }
    OUT.mkdir(parents=True, exist_ok=True)

    # Kịch bản lời thuyết minh từng cảnh — sẵn sàng tạo voice ElevenLabs sau này.
    narration = []
    for l in lines:
        scenes = [f"Câu {l['id']}. {l['zh']}, đọc là {l['pinyin']}. Nghĩa là: {l['vi']}. Bây giờ mình học từng từ trong câu nhé."]
        for w in l["vocab"]:
            scenes.append(f"{w['zh']}, đọc là {w['pinyin']}, Hán Việt là {w['hanviet']}. Đây là {w['pos']}, nghĩa là {w['vi']}. {w.get('note','')}".strip())
        for g in l.get("grammar") or []:
            scenes.append(f"Phần ngữ pháp nhé: {g['title'].replace(': ', ', ')}. "
                          f"Cấu trúc là {g['pattern']}. {g['explain']} " +
                          (f"Ví dụ: {g['exampleZh']} Nghĩa là: {g['exampleVi']}" if g.get("exampleZh") else ""))
        if l.get("culture"):
            scenes.append(f"Hình ảnh và văn hoá. {l['culture']}")
        scenes.append(f"Đã học xong các từ của câu {l['id']}. Bây giờ nghe lại câu hát nhé.")
        for si, text in enumerate(scenes, 1):
            text = clean_narration(text)
            narration.append({"line": l["id"], "scene": si,
                              "voiceFile": f"voice/cau-{l['id']:02d}-canh-{si:02d}.mp3",
                              "text": text})
    (OUT / "narration.json").write_text(json.dumps(narration, ensure_ascii=False, indent=1), encoding="utf-8")
    (OUT / "narration.txt").write_text(
        "\n\n".join(f"[{n['voiceFile']}]\n{n['text']}" for n in narration), encoding="utf-8")
    print(f"Lời thuyết minh: {len(narration)} cảnh, {sum(len(n['text']) for n in narration)} ký tự")
    (OUT / "song.json").write_text(json.dumps(song, ensure_ascii=False, indent=1), encoding="utf-8")

    template = (ROOT / "tools" / "song-template.html").read_text(encoding="utf-8")
    html = template.replace("/*__SONG_DATA__*/", json.dumps(song, ensure_ascii=False))
    # Theme studio đen-vàng, mặc định chế độ quay (Anh chốt 19/12)
    html = html.replace('<body class="app-body">', '<body class="app-body song-studio record-mode">')
    (OUT / "index.html").write_text(html, encoding="utf-8")
    print(f"OK: {len(lines)} câu, {len(chars)} chữ, {len(song['occurrences'])} lượt hát -> {OUT}")

if __name__ == "__main__":
    main()
