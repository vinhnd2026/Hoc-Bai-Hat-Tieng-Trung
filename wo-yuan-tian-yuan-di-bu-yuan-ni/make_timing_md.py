#!/usr/bin/env python3
"""Generate lyrics-timing.md from measured line starts (whisper word timestamps
+ waveform checks). Cycle 2 is the identical recording offset by 199.033 s."""
OFF = 199.033

LINES = [
    "闭上眼全是你", "回忆偏偏随风起", "我们用了一场相遇", "却换一生的惦记",
    "你就像是窗外雨", "滴滴点点落心里",
    "我怨过天怨过地", "从来不曾怨过你", "只恨遗憾成了结局", "如果当初没有相遇",
    "如今我又怎么会为你泪湿了眼底",
    "我怨过天怨过地", "从来不曾怨过你", "我怨苍天不懂怜惜", "相爱不能在一起",
    "偏偏要让相爱的两个人说要放弃",
]
# line starts, rounds 1 and 2 (cycle 1). R1 line 1 adjusted: whisper word
# start 20.56 but vocal-band onset is 21.30 -> occurrence start 21.10.
R1 = [21.10, 24.02, 27.18, 31.26, 34.76, 41.54, 48.92, 51.22, 54.40, 57.94,
      61.26, 68.56, 70.66, 73.92, 77.34, 80.60]
R2 = [107.55, 110.56, 113.94, 117.68, 121.20, 127.80, 135.56, 137.68, 140.88,
      144.42, 147.72, 155.16, 157.10, 160.40, 163.80, 166.96]
END1, END2 = 86.30, 173.00  # vocal end of last line (弃 tail, waveform-checked)

ROUNDS = [("Lượt 1 (vòng 1)", R1, END1), ("Lượt 2 (vòng 1)", R2, END2),
          ("Lượt 3 (vòng 2 = lượt 1 lặp lại)", [s + OFF for s in R1], END1 + OFF),
          ("Lượt 4 (vòng 2 = lượt 2 lặp lại)", [s + OFF for s in R2], END2 + OFF)]

SENTENCES = [
    (1, "闭上眼全是你，回忆偏偏随风起", "đoạn"),
    (2, "我们用了一场相遇，却换一生的惦记", "đoạn"),
    (3, "你就像是窗外雨", "đoạn"),
    (4, "滴滴点点落心里", "đoạn"),
    (5, "我怨过天怨过地，从来不曾怨过你", "điệp khúc"),
    (6, "只恨遗憾成了结局，如果当初没有相遇", "điệp khúc"),
    (7, "如今我又怎么会为你泪湿了眼底", "điệp khúc"),
    (8, "我怨苍天不懂怜惜，相爱不能在一起", "điệp khúc"),
    (9, "偏偏要让相爱的两个人说要放弃", "điệp khúc"),
]
# sentence -> line index (0-based) of its first line, in singing order
ORDER = [(1, 0), (2, 2), (3, 4), (4, 5), (5, 6), (6, 8), (7, 10), (5, 11),
         (8, 13), (9, 15)]


def mmss(s):
    return f"{int(s // 60)}:{s % 60:05.2f}"


out = []
w = out.append
w("# Bài 3 — 《我怨天怨地不怨你》烟嗓船长 (抖音热播DJ版): lời + mốc thời gian\n")
w("Chuẩn bị 2026-12-16. Chưa sửa app/trang bài 1–2; file này là dữ liệu đầu vào để dựng bài 3.\n")
w("## Nguồn audio\n")
w("- Video Anh gửi: https://youtu.be/IHSu9bEGS-k — 烟嗓船长《我怨天怨地不怨你》(抖音热播DJ版), "
  "kênh Legendary Music, đăng 2025-12-10 (theo metadata yt-dlp).")
w("- Tải bằng yt-dlp (`--js-runtimes node -f 140`) thành `src.m4a` (AAC 129 kbps, 44,1 kHz, stereo) "
  "trong thư mục này; chuyển MP3 128 kbps thành `../songs/wo-yuan-tian-yuan-di-bu-yuan-ni/audio.mp3`.")
w("- **Duration thật: 399,778 s (6:39,78)** — cả `src.m4a` và `audio.mp3` (ffprobe). "
  "Video không có phụ đề (yt-dlp: no subtitles, no automatic captions) dù mô tả ghi bật phụ đề.")
w("- Bản gốc (YouTube Topic, auto-generated): https://www.youtube.com/watch?v=EL3JusaguEg — "
  "我怨天怨地不怨你 · 烟嗓船长, ℗2025 独立发行, phát hành 2025-08-26, Composer 徐嘉良, "
  "Lyricist 刘于谦, Arranger 王亚东, Harmony Vocals 扁桃体不发炎, Producer 刘于谦; duration 198 s.")
w("")
w("## Phát hiện quan trọng: bản DJ 400 s = cùng một bản thu phát 2 vòng\n")
w("- Nửa sau giống hệt nửa đầu: tương quan sóng âm 0,963 khi dịch **+199,033 s**; "
  "RMS từng giây chênh trung bình 0,05 dB; phổ các đoạn gần như trùng. "
  "Đây không phải 2 lượt hát khác nhau — cùng một bản thu (~198 s) nối 2 vòng, "
  "giữa hai vòng có lặng 197,80–199,70 s (silencedetect −40 dB: lặng 197,796–199,699 s).")
w("- Mỗi vòng tự nó đã gồm **2 lượt đoạn + điệp khúc** (lời nguồn cũng ghi 2 lượt). "
  "Tổng cả file: **4 lượt hát** (lượt 3 = lượt 1, lượt 4 = lượt 2), 64 dòng hát, "
  "mỗi câu học xuất hiện 4 lần riêng câu 5 xuất hiện 8 lần (lặp trong điệp khúc).")
w("- Mốc lượt 3/4 dưới đây = mốc lượt 1/2 + 199,033 s (đo độc lập bằng Whisper ở vòng 2 "
  "lệch tối đa ~0,3 s, đúng sai số đo).")
w("")
w("## Cấu trúc (sections)\n")
w("| Section | Start (s) | Start (m:ss) | Ghi chú |")
w("|---|---:|---:|---|")
sections = [
    ("Dạo đầu (vòng 1)", 0.00, "lặng 0–0,67 s; nhạc dạo 0,67–21,10, giọng vào ~21,30"),
    ("Đoạn 1", 21.10, "câu 1–4"),
    ("Điệp khúc 1", 48.92, "câu 5–7, lặp câu 5, câu 8–9; hết hát ~86,30"),
    ("Dạo giữa / DJ", 86.30, "không lời 21,25 s: lặng dần 88,3–95,3 rồi dựng beat 95,4–107,55"),
    ("Đoạn 2", 107.55, "câu 1–4, giọng vào ~107,80"),
    ("Điệp khúc 2", 135.56, "câu 5–7, lặp câu 5, câu 8–9; hết hát ~173,00"),
    ("Nhạc kết vòng 1 + lặng", 173.00, "nhạc kết mờ dần 173,00–197,80; lặng 197,80–199,70"),
    ("Dạo đầu (vòng 2)", 199.03, "bản thu lặp lại nguyên vẹn; nghe thấy từ ~199,70"),
    ("Đoạn 3 (= đoạn 1)", 220.13, "câu 1–4"),
    ("Điệp khúc 3 (= điệp khúc 1)", 247.95, "hết hát ~285,33"),
    ("Dạo giữa / DJ (vòng 2)", 285.33, "không lời tới 306,58"),
    ("Đoạn 4 (= đoạn 2)", 306.58, "câu 1–4"),
    ("Điệp khúc 4 (= điệp khúc 2)", 334.59, "hết hát ~372,03"),
    ("Nhạc kết", 372.03, "mờ dần tới ~396,83; lặng 396,83–399,78 (hết file)"),
]
for name, s, note in sections:
    w(f"| {name} | {s:.2f} | {mmss(s)} | {note} |")
w("")
w("Không có đoạn DJ/không lời nào khác: dạo đầu ~20,4 s, dạo giữa ~21,3 s mỗi vòng, "
  "nhạc kết ~24,8 s mỗi vòng. Whisper không nhận diện được lời nào trong các đoạn nhạc "
  "(2 segment ảo giác `詞曲 李宗盛` ở 11,14 và 210,90, no_speech_prob 0,64/0,61, và "
  "`优优独播剧场` ở 399,64 trong khoảng lặng, no_speech_prob 0,92 — đã loại).")
w("")
w("## Câu học đề xuất: 9 câu\n")
w("Gộp 1–2 dòng hát ngắn; dòng 5–6 của đoạn (你就像是窗外雨 / 滴滴点点落心里) ngân dài "
  "mỗi dòng ~6,6–7,8 s nên để riêng từng câu. Mọi câu học dài 5,2–7,8 s mỗi lượt hát.\n")
w("| id | Câu học | Thuộc | Số chữ (không dấu câu) | Lượt hát |")
w("|---:|---|---|---:|---:|")
for sid, zh, part in SENTENCES:
    n = len(zh.replace("，", ""))
    occ = 8 if sid == 5 else 4
    w(f"| {sid} | {zh} | {part} | {n} | {occ} |")
chars = sorted(set("".join(zh.replace("，", "") for _, zh, _ in SENTENCES)))
w(f"\nTổng chữ khác nhau trong 9 câu: **{len(chars)} chữ** — {' '.join(chars)}")
w("")
w("## Occurrences (mọi lượt hát, 40 lượt)\n")
w("Quy ước như bài 2: `end` = `start` của câu kế tiếp trong cùng lượt hát; "
  "câu cuối lượt hát kết ở cuối giọng hát đo bằng sóng âm. `start` lấy từ word timestamp "
  "của Whisper (thường sớm hơn tiếng hát rõ ~0,1–0,3 s, hợp cho phụ đề hiện trước), "
  "trừ câu 1 lượt 1/3 đã chỉnh theo sóng âm (xem Điểm chưa chắc).\n")
w("| # | Lượt | Câu id | Start (s) | End (s) | Start (m:ss) | Dài (s) |")
w("|---:|---|---:|---:|---:|---:|---:|")
k = 0
for rname, starts, end in ROUNDS:
    s_starts = [starts[li] for _, li in ORDER]
    s_ends = s_starts[1:] + [end]
    for (sid, _), s, e in zip(ORDER, s_starts, s_ends):
        k += 1
        w(f"| {k} | {rname.split(' (')[0]} | {sid} | {s:.2f} | {e:.2f} | {mmss(s)} | {e - s:.2f} |")
w("")
w("## Lời đầy đủ theo thứ tự hát (64 dòng, kèm mốc từng dòng)\n")
for rname, starts, end in ROUNDS:
    w(f"### {rname}\n")
    w("| Dòng | Start (s) | m:ss | Lời |")
    w("|---:|---:|---:|---|")
    for i, (s, zh) in enumerate(zip(starts, LINES), 1):
        w(f"| {i} | {s:.2f} | {mmss(s)} | {zh} |")
    w(f"\nHết hát lượt này: {end:.2f} s ({mmss(end)}).\n")
w("## Đối chiếu lời: nguồn tìm được và chữ Whisper nghe sai\n")
w("- **Không tìm được nguồn lời chính thức** của đúng bản 烟嗓船长/刘于谦/徐嘉良 trên "
  "KKBOX/JOOX/Shazam/QQ音乐/网易云/汽水音乐 qua tìm kiếm web 2026-12-16 (chỉ có trang "
  "nghệ sĩ/album khác của 烟嗓船长, không có trang bài này).")
w("- Nguồn lời duy nhất khớp đúng bản: lyricpinyin.com (Music Choice 音乐选择), "
  "https://www.lyricpinyin.com/2025/10/Wo-Yuan-Tian-Yuan-Di-Bu-Yuan-Ni.html "
  "(đăng 2025-10-03) — ghi 曲：徐嘉良, 编曲：王亚东 (thiếu tên người viết lời 刘于谦), "
  "mở đầu 闭上眼全是你，回忆偏偏随风起… và ghi đủ 2 lượt đoạn+điệp khúc như bản thu. "
  "Đây là blog lời+pinyin không chính thức, nhưng khớp credit, khớp thứ tự/cấu trúc hát "
  "và khớp Whisper ở mọi dòng trừ các chữ đồng âm dưới đây.")
w("- Credit chính thức đối chiếu từ YouTube Topic (link ở mục Nguồn audio).")
w("- Đã loại các bài trùng tên khác lời: 李静琳《怨天怨地不怨你》(lời 李静琳/nhạc 姜山, "
  "https://lzlzi.com/lyric/752362.html), 南若溪《我怨天怨地不怨你》(lời+nhạc 何忻妍, "
  "https://m.douyin.com/qishui/song/7549852319510448163). Không dùng lời hai bản này.")
w("- Whisper (faster-whisper medium int8, zh, word_timestamps, không prompt; `whisper.json`, "
  "71 segment gồm 3 ảo giác đã loại ở trên) nghe sai/đồng âm, đã sửa theo nguồn + đa số các lượt:")
w("  - 惦记 (diànjì) → Whisper nghe 点睛/点击 cả 4 lượt. Giữ 惦记 theo nguồn (nghĩa hợp: 一生的惦记).")
w("  - 我怨过天怨过地 → nghe 不怨过… (lượt 1/3), 我远过…/我远国… (lượt 2/4). Giữ 我怨过.")
w("  - 怜惜 (liánxī) → nghe 恋戏 ở lượt 2/4, đúng 怜惜 ở lượt 1/3. Giữ 怜惜.")
w("  - 落心里 → nghe 落心底 ở lượt 2, 落心里 ở 3 lượt còn lại + nguồn. Giữ 落心里.")
w("  - Thừa chữ do nhận diện: 滴一滴点点 (一 dài ~0 s), 我从来不曾怨过你 (我 dài 0 s ở lượt 2/4) — bỏ.")
w("  - Whisper trộn giản/thể phồn (閉上眼, 回憶, 遺憾, 結局, 當初, 淚濕, 蒼天, 憐惜, 從來…) — "
  "lời trong file này chuẩn hoá giản thể như nguồn.")
w("")
w("## Điểm chưa chắc\n")
w("1. **Chữ dựa vào nguồn không chính thức**: 惦记 (Whisper không nghe đúng lần nào), "
  "怜惜, 落心里/落心底 — nếu Anh nghe khác hoặc có nguồn LRC chính thức thì sửa 3 chỗ này trước.")
w("2. **Mốc câu đầu lượt 1/3**: Whisper cho 闭 bắt đầu 20,56 nhưng sóng âm dải giọng "
  "(300–3400 Hz) chỉ nhảy ở ~21,30 (trước đó là tiếng bass dạo); đã đặt start 21,10 "
  "(220,13 ở lượt 3). Cần Anh nghe kiểm: nếu giọng vào thật từ ~20,6 rất nhỏ thì lùi lại. "
  "Câu đầu lượt 2/4 start 107,55/306,58, giọng rõ ~107,80.")
w("3. **Mốc điệp khúc**: 我 ở đầu điệp khúc hát nhỏ như nốt lấy đà; start 48,92/135,56 "
  "(247,95/334,59 vòng 2) theo Whisper, tiếng 怨 rõ ở ~49,66/136,14. Sai số ±0,3 s.")
w("4. **Cuối mỗi lượt hát**: chữ 弃 ngân + vang; end 86,30/173,00 (+199,033 vòng 2) "
  "theo chỗ năng lượng dải giọng tụt, sai số ±0,4 s. Whisper kéo segment 说要放弃 tới 93,08 "
  "là gồm cả nhạc dạo giữa — không dùng.")
w("5. Các mốc còn lại sai số ước ±0,2–0,3 s (word timestamp của hát DJ, beat mạnh).")
w("6. Dạo đầu/dạo giữa/nhạc kết: không nhận diện được lời; nếu có tiếng đệm/humming/DJ tag "
  "rất nhỏ thì Whisper medium không bắt được — coi như nhạc không lời.")
w("")
w("## File trong thư mục này\n")
w("- `src.m4a` — audio gốc tải từ video IHSu9bEGS-k (format 140).")
w("- `../songs/wo-yuan-tian-yuan-di-bu-yuan-ni/audio.mp3` — MP3 128 kbps, 399,778 s.")
w("- `whisper.json` — kết quả faster-whisper medium (segment + word timestamps + prob).")
w("- `whisper.log`, `transcribe.py`, `yt-info.json`, `yt-dlp.log`, `make_timing_md.py` — provenance/script.")
w("- Lưu ý cài đặt: `pip install --break-system-packages faster-whisper` lỗi gỡ typing_extensions "
  "của Debian nên đã cài vào `pylibs/` trong thư mục này rồi xoá sau khi chạy; "
  "bản av mới không tương thích decode của faster-whisper nên transcribe từ PCM 16 kHz trích bằng ffmpeg.")

open("lyrics-timing.md", "w", encoding="utf-8").write("\n".join(out) + "\n")
print("wrote lyrics-timing.md", len(out), "lines; unique chars", len(chars))
