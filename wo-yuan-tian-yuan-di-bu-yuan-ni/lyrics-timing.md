# Bài 3 — 《我怨天怨地不怨你》烟嗓船长 (抖音热播DJ版): lời + mốc thời gian

Chuẩn bị 2026-12-16. Chưa sửa app/trang bài 1–2; file này là dữ liệu đầu vào để dựng bài 3.

## Nguồn audio

- Video Anh gửi: https://youtu.be/IHSu9bEGS-k — 烟嗓船长《我怨天怨地不怨你》(抖音热播DJ版), kênh Legendary Music, đăng 2025-12-10 (theo metadata yt-dlp).
- Tải bằng yt-dlp (`--js-runtimes node -f 140`) thành `src.m4a` (AAC 129 kbps, 44,1 kHz, stereo) trong thư mục này; chuyển MP3 128 kbps thành `../songs/wo-yuan-tian-yuan-di-bu-yuan-ni/audio.mp3`.
- **Duration thật: 399,778 s (6:39,78)** — cả `src.m4a` và `audio.mp3` (ffprobe). Video không có phụ đề (yt-dlp: no subtitles, no automatic captions) dù mô tả ghi bật phụ đề.
- Bản gốc (YouTube Topic, auto-generated): https://www.youtube.com/watch?v=EL3JusaguEg — 我怨天怨地不怨你 · 烟嗓船长, ℗2025 独立发行, phát hành 2025-08-26, Composer 徐嘉良, Lyricist 刘于谦, Arranger 王亚东, Harmony Vocals 扁桃体不发炎, Producer 刘于谦; duration 198 s.

## Phát hiện quan trọng: bản DJ 400 s = cùng một bản thu phát 2 vòng

- Nửa sau giống hệt nửa đầu: tương quan sóng âm 0,963 khi dịch **+199,033 s**; RMS từng giây chênh trung bình 0,05 dB; phổ các đoạn gần như trùng. Đây không phải 2 lượt hát khác nhau — cùng một bản thu (~198 s) nối 2 vòng, giữa hai vòng có lặng 197,80–199,70 s (silencedetect −40 dB: lặng 197,796–199,699 s).
- Mỗi vòng tự nó đã gồm **2 lượt đoạn + điệp khúc** (lời nguồn cũng ghi 2 lượt). Tổng cả file: **4 lượt hát** (lượt 3 = lượt 1, lượt 4 = lượt 2), 64 dòng hát, mỗi câu học xuất hiện 4 lần riêng câu 5 xuất hiện 8 lần (lặp trong điệp khúc).
- Mốc lượt 3/4 dưới đây = mốc lượt 1/2 + 199,033 s (đo độc lập bằng Whisper ở vòng 2 lệch tối đa ~0,3 s, đúng sai số đo).

## Cấu trúc (sections)

| Section | Start (s) | Start (m:ss) | Ghi chú |
|---|---:|---:|---|
| Dạo đầu (vòng 1) | 0.00 | 0:00.00 | lặng 0–0,67 s; nhạc dạo 0,67–21,10, giọng vào ~21,30 |
| Đoạn 1 | 21.10 | 0:21.10 | câu 1–4 |
| Điệp khúc 1 | 48.92 | 0:48.92 | câu 5–7, lặp câu 5, câu 8–9; hết hát ~86,30 |
| Dạo giữa / DJ | 86.30 | 1:26.30 | không lời 21,25 s: lặng dần 88,3–95,3 rồi dựng beat 95,4–107,55 |
| Đoạn 2 | 107.55 | 1:47.55 | câu 1–4, giọng vào ~107,80 |
| Điệp khúc 2 | 135.56 | 2:15.56 | câu 5–7, lặp câu 5, câu 8–9; hết hát ~173,00 |
| Nhạc kết vòng 1 + lặng | 173.00 | 2:53.00 | nhạc kết mờ dần 173,00–197,80; lặng 197,80–199,70 |
| Dạo đầu (vòng 2) | 199.03 | 3:19.03 | bản thu lặp lại nguyên vẹn; nghe thấy từ ~199,70 |
| Đoạn 3 (= đoạn 1) | 220.13 | 3:40.13 | câu 1–4 |
| Điệp khúc 3 (= điệp khúc 1) | 247.95 | 4:07.95 | hết hát ~285,33 |
| Dạo giữa / DJ (vòng 2) | 285.33 | 4:45.33 | không lời tới 306,58 |
| Đoạn 4 (= đoạn 2) | 306.58 | 5:06.58 | câu 1–4 |
| Điệp khúc 4 (= điệp khúc 2) | 334.59 | 5:34.59 | hết hát ~372,03 |
| Nhạc kết | 372.03 | 6:12.03 | mờ dần tới ~396,83; lặng 396,83–399,78 (hết file) |

Không có đoạn DJ/không lời nào khác: dạo đầu ~20,4 s, dạo giữa ~21,3 s mỗi vòng, nhạc kết ~24,8 s mỗi vòng. Whisper không nhận diện được lời nào trong các đoạn nhạc (2 segment ảo giác `詞曲 李宗盛` ở 11,14 và 210,90, no_speech_prob 0,64/0,61, và `优优独播剧场` ở 399,64 trong khoảng lặng, no_speech_prob 0,92 — đã loại).

## Câu học đề xuất: 9 câu

Gộp 1–2 dòng hát ngắn; dòng 5–6 của đoạn (你就像是窗外雨 / 滴滴点点落心里) ngân dài mỗi dòng ~6,6–7,8 s nên để riêng từng câu. Mọi câu học dài 5,2–7,8 s mỗi lượt hát.

| id | Câu học | Thuộc | Số chữ (không dấu câu) | Lượt hát |
|---:|---|---|---:|---:|
| 1 | 闭上眼全是你，回忆偏偏随风起 | đoạn | 13 | 4 |
| 2 | 我们用了一场相遇，却换一生的惦记 | đoạn | 15 | 4 |
| 3 | 你就像是窗外雨 | đoạn | 7 | 4 |
| 4 | 滴滴点点落心里 | đoạn | 7 | 4 |
| 5 | 我怨过天怨过地，从来不曾怨过你 | điệp khúc | 14 | 8 |
| 6 | 只恨遗憾成了结局，如果当初没有相遇 | điệp khúc | 16 | 4 |
| 7 | 如今我又怎么会为你泪湿了眼底 | điệp khúc | 14 | 4 |
| 8 | 我怨苍天不懂怜惜，相爱不能在一起 | điệp khúc | 15 | 4 |
| 9 | 偏偏要让相爱的两个人说要放弃 | điệp khúc | 14 | 4 |

Tổng chữ khác nhau trong 9 câu: **81 chữ** — 一 上 不 两 个 为 么 了 人 今 从 们 会 你 偏 像 全 初 却 又 只 回 在 地 场 外 天 如 就 局 底 弃 当 心 忆 怎 怜 怨 恨 惜 惦 憾 懂 成 我 换 放 是 曾 有 来 果 没 泪 湿 滴 点 爱 生 用 的 相 眼 窗 结 能 苍 落 要 让 记 说 起 过 遇 遗 里 闭 随 雨 风

## Occurrences (mọi lượt hát, 40 lượt)

Quy ước như bài 2: `end` = `start` của câu kế tiếp trong cùng lượt hát; câu cuối lượt hát kết ở cuối giọng hát đo bằng sóng âm. `start` lấy từ word timestamp của Whisper (thường sớm hơn tiếng hát rõ ~0,1–0,3 s, hợp cho phụ đề hiện trước), trừ câu 1 lượt 1/3 đã chỉnh theo sóng âm (xem Điểm chưa chắc).

| # | Lượt | Câu id | Start (s) | End (s) | Start (m:ss) | Dài (s) |
|---:|---|---:|---:|---:|---:|---:|
| 1 | Lượt 1 | 1 | 21.10 | 27.18 | 0:21.10 | 6.08 |
| 2 | Lượt 1 | 2 | 27.18 | 34.76 | 0:27.18 | 7.58 |
| 3 | Lượt 1 | 3 | 34.76 | 41.54 | 0:34.76 | 6.78 |
| 4 | Lượt 1 | 4 | 41.54 | 48.92 | 0:41.54 | 7.38 |
| 5 | Lượt 1 | 5 | 48.92 | 54.40 | 0:48.92 | 5.48 |
| 6 | Lượt 1 | 6 | 54.40 | 61.26 | 0:54.40 | 6.86 |
| 7 | Lượt 1 | 7 | 61.26 | 68.56 | 1:01.26 | 7.30 |
| 8 | Lượt 1 | 5 | 68.56 | 73.92 | 1:08.56 | 5.36 |
| 9 | Lượt 1 | 8 | 73.92 | 80.60 | 1:13.92 | 6.68 |
| 10 | Lượt 1 | 9 | 80.60 | 86.30 | 1:20.60 | 5.70 |
| 11 | Lượt 2 | 1 | 107.55 | 113.94 | 1:47.55 | 6.39 |
| 12 | Lượt 2 | 2 | 113.94 | 121.20 | 1:53.94 | 7.26 |
| 13 | Lượt 2 | 3 | 121.20 | 127.80 | 2:01.20 | 6.60 |
| 14 | Lượt 2 | 4 | 127.80 | 135.56 | 2:07.80 | 7.76 |
| 15 | Lượt 2 | 5 | 135.56 | 140.88 | 2:15.56 | 5.32 |
| 16 | Lượt 2 | 6 | 140.88 | 147.72 | 2:20.88 | 6.84 |
| 17 | Lượt 2 | 7 | 147.72 | 155.16 | 2:27.72 | 7.44 |
| 18 | Lượt 2 | 5 | 155.16 | 160.40 | 2:35.16 | 5.24 |
| 19 | Lượt 2 | 8 | 160.40 | 166.96 | 2:40.40 | 6.56 |
| 20 | Lượt 2 | 9 | 166.96 | 173.00 | 2:46.96 | 6.04 |
| 21 | Lượt 3 | 1 | 220.13 | 226.21 | 3:40.13 | 6.08 |
| 22 | Lượt 3 | 2 | 226.21 | 233.79 | 3:46.21 | 7.58 |
| 23 | Lượt 3 | 3 | 233.79 | 240.57 | 3:53.79 | 6.78 |
| 24 | Lượt 3 | 4 | 240.57 | 247.95 | 4:00.57 | 7.38 |
| 25 | Lượt 3 | 5 | 247.95 | 253.43 | 4:07.95 | 5.48 |
| 26 | Lượt 3 | 6 | 253.43 | 260.29 | 4:13.43 | 6.86 |
| 27 | Lượt 3 | 7 | 260.29 | 267.59 | 4:20.29 | 7.30 |
| 28 | Lượt 3 | 5 | 267.59 | 272.95 | 4:27.59 | 5.36 |
| 29 | Lượt 3 | 8 | 272.95 | 279.63 | 4:32.95 | 6.68 |
| 30 | Lượt 3 | 9 | 279.63 | 285.33 | 4:39.63 | 5.70 |
| 31 | Lượt 4 | 1 | 306.58 | 312.97 | 5:06.58 | 6.39 |
| 32 | Lượt 4 | 2 | 312.97 | 320.23 | 5:12.97 | 7.26 |
| 33 | Lượt 4 | 3 | 320.23 | 326.83 | 5:20.23 | 6.60 |
| 34 | Lượt 4 | 4 | 326.83 | 334.59 | 5:26.83 | 7.76 |
| 35 | Lượt 4 | 5 | 334.59 | 339.91 | 5:34.59 | 5.32 |
| 36 | Lượt 4 | 6 | 339.91 | 346.75 | 5:39.91 | 6.84 |
| 37 | Lượt 4 | 7 | 346.75 | 354.19 | 5:46.75 | 7.44 |
| 38 | Lượt 4 | 5 | 354.19 | 359.43 | 5:54.19 | 5.24 |
| 39 | Lượt 4 | 8 | 359.43 | 365.99 | 5:59.43 | 6.56 |
| 40 | Lượt 4 | 9 | 365.99 | 372.03 | 6:05.99 | 6.04 |

## Lời đầy đủ theo thứ tự hát (64 dòng, kèm mốc từng dòng)

### Lượt 1 (vòng 1)

| Dòng | Start (s) | m:ss | Lời |
|---:|---:|---:|---|
| 1 | 21.10 | 0:21.10 | 闭上眼全是你 |
| 2 | 24.02 | 0:24.02 | 回忆偏偏随风起 |
| 3 | 27.18 | 0:27.18 | 我们用了一场相遇 |
| 4 | 31.26 | 0:31.26 | 却换一生的惦记 |
| 5 | 34.76 | 0:34.76 | 你就像是窗外雨 |
| 6 | 41.54 | 0:41.54 | 滴滴点点落心里 |
| 7 | 48.92 | 0:48.92 | 我怨过天怨过地 |
| 8 | 51.22 | 0:51.22 | 从来不曾怨过你 |
| 9 | 54.40 | 0:54.40 | 只恨遗憾成了结局 |
| 10 | 57.94 | 0:57.94 | 如果当初没有相遇 |
| 11 | 61.26 | 1:01.26 | 如今我又怎么会为你泪湿了眼底 |
| 12 | 68.56 | 1:08.56 | 我怨过天怨过地 |
| 13 | 70.66 | 1:10.66 | 从来不曾怨过你 |
| 14 | 73.92 | 1:13.92 | 我怨苍天不懂怜惜 |
| 15 | 77.34 | 1:17.34 | 相爱不能在一起 |
| 16 | 80.60 | 1:20.60 | 偏偏要让相爱的两个人说要放弃 |

Hết hát lượt này: 86.30 s (1:26.30).

### Lượt 2 (vòng 1)

| Dòng | Start (s) | m:ss | Lời |
|---:|---:|---:|---|
| 1 | 107.55 | 1:47.55 | 闭上眼全是你 |
| 2 | 110.56 | 1:50.56 | 回忆偏偏随风起 |
| 3 | 113.94 | 1:53.94 | 我们用了一场相遇 |
| 4 | 117.68 | 1:57.68 | 却换一生的惦记 |
| 5 | 121.20 | 2:01.20 | 你就像是窗外雨 |
| 6 | 127.80 | 2:07.80 | 滴滴点点落心里 |
| 7 | 135.56 | 2:15.56 | 我怨过天怨过地 |
| 8 | 137.68 | 2:17.68 | 从来不曾怨过你 |
| 9 | 140.88 | 2:20.88 | 只恨遗憾成了结局 |
| 10 | 144.42 | 2:24.42 | 如果当初没有相遇 |
| 11 | 147.72 | 2:27.72 | 如今我又怎么会为你泪湿了眼底 |
| 12 | 155.16 | 2:35.16 | 我怨过天怨过地 |
| 13 | 157.10 | 2:37.10 | 从来不曾怨过你 |
| 14 | 160.40 | 2:40.40 | 我怨苍天不懂怜惜 |
| 15 | 163.80 | 2:43.80 | 相爱不能在一起 |
| 16 | 166.96 | 2:46.96 | 偏偏要让相爱的两个人说要放弃 |

Hết hát lượt này: 173.00 s (2:53.00).

### Lượt 3 (vòng 2 = lượt 1 lặp lại)

| Dòng | Start (s) | m:ss | Lời |
|---:|---:|---:|---|
| 1 | 220.13 | 3:40.13 | 闭上眼全是你 |
| 2 | 223.05 | 3:43.05 | 回忆偏偏随风起 |
| 3 | 226.21 | 3:46.21 | 我们用了一场相遇 |
| 4 | 230.29 | 3:50.29 | 却换一生的惦记 |
| 5 | 233.79 | 3:53.79 | 你就像是窗外雨 |
| 6 | 240.57 | 4:00.57 | 滴滴点点落心里 |
| 7 | 247.95 | 4:07.95 | 我怨过天怨过地 |
| 8 | 250.25 | 4:10.25 | 从来不曾怨过你 |
| 9 | 253.43 | 4:13.43 | 只恨遗憾成了结局 |
| 10 | 256.97 | 4:16.97 | 如果当初没有相遇 |
| 11 | 260.29 | 4:20.29 | 如今我又怎么会为你泪湿了眼底 |
| 12 | 267.59 | 4:27.59 | 我怨过天怨过地 |
| 13 | 269.69 | 4:29.69 | 从来不曾怨过你 |
| 14 | 272.95 | 4:32.95 | 我怨苍天不懂怜惜 |
| 15 | 276.37 | 4:36.37 | 相爱不能在一起 |
| 16 | 279.63 | 4:39.63 | 偏偏要让相爱的两个人说要放弃 |

Hết hát lượt này: 285.33 s (4:45.33).

### Lượt 4 (vòng 2 = lượt 2 lặp lại)

| Dòng | Start (s) | m:ss | Lời |
|---:|---:|---:|---|
| 1 | 306.58 | 5:06.58 | 闭上眼全是你 |
| 2 | 309.59 | 5:09.59 | 回忆偏偏随风起 |
| 3 | 312.97 | 5:12.97 | 我们用了一场相遇 |
| 4 | 316.71 | 5:16.71 | 却换一生的惦记 |
| 5 | 320.23 | 5:20.23 | 你就像是窗外雨 |
| 6 | 326.83 | 5:26.83 | 滴滴点点落心里 |
| 7 | 334.59 | 5:34.59 | 我怨过天怨过地 |
| 8 | 336.71 | 5:36.71 | 从来不曾怨过你 |
| 9 | 339.91 | 5:39.91 | 只恨遗憾成了结局 |
| 10 | 343.45 | 5:43.45 | 如果当初没有相遇 |
| 11 | 346.75 | 5:46.75 | 如今我又怎么会为你泪湿了眼底 |
| 12 | 354.19 | 5:54.19 | 我怨过天怨过地 |
| 13 | 356.13 | 5:56.13 | 从来不曾怨过你 |
| 14 | 359.43 | 5:59.43 | 我怨苍天不懂怜惜 |
| 15 | 362.83 | 6:02.83 | 相爱不能在一起 |
| 16 | 365.99 | 6:05.99 | 偏偏要让相爱的两个人说要放弃 |

Hết hát lượt này: 372.03 s (6:12.03).

## Đối chiếu lời: nguồn tìm được và chữ Whisper nghe sai

- **Không tìm được nguồn lời chính thức** của đúng bản 烟嗓船长/刘于谦/徐嘉良 trên KKBOX/JOOX/Shazam/QQ音乐/网易云/汽水音乐 qua tìm kiếm web 2026-12-16 (chỉ có trang nghệ sĩ/album khác của 烟嗓船长, không có trang bài này).
- Nguồn lời duy nhất khớp đúng bản: lyricpinyin.com (Music Choice 音乐选择), https://www.lyricpinyin.com/2025/10/Wo-Yuan-Tian-Yuan-Di-Bu-Yuan-Ni.html (đăng 2025-10-03) — ghi 曲：徐嘉良, 编曲：王亚东 (thiếu tên người viết lời 刘于谦), mở đầu 闭上眼全是你，回忆偏偏随风起… và ghi đủ 2 lượt đoạn+điệp khúc như bản thu. Đây là blog lời+pinyin không chính thức, nhưng khớp credit, khớp thứ tự/cấu trúc hát và khớp Whisper ở mọi dòng trừ các chữ đồng âm dưới đây.
- Credit chính thức đối chiếu từ YouTube Topic (link ở mục Nguồn audio).
- Đã loại các bài trùng tên khác lời: 李静琳《怨天怨地不怨你》(lời 李静琳/nhạc 姜山, https://lzlzi.com/lyric/752362.html), 南若溪《我怨天怨地不怨你》(lời+nhạc 何忻妍, https://m.douyin.com/qishui/song/7549852319510448163). Không dùng lời hai bản này.
- Whisper (faster-whisper medium int8, zh, word_timestamps, không prompt; `whisper.json`, 71 segment gồm 3 ảo giác đã loại ở trên) nghe sai/đồng âm, đã sửa theo nguồn + đa số các lượt:
  - 惦记 (diànjì) → Whisper nghe 点睛/点击 cả 4 lượt. Giữ 惦记 theo nguồn (nghĩa hợp: 一生的惦记).
  - 我怨过天怨过地 → nghe 不怨过… (lượt 1/3), 我远过…/我远国… (lượt 2/4). Giữ 我怨过.
  - 怜惜 (liánxī) → nghe 恋戏 ở lượt 2/4, đúng 怜惜 ở lượt 1/3. Giữ 怜惜.
  - 落心里 → nghe 落心底 ở lượt 2, 落心里 ở 3 lượt còn lại + nguồn. Giữ 落心里.
  - Thừa chữ do nhận diện: 滴一滴点点 (一 dài ~0 s), 我从来不曾怨过你 (我 dài 0 s ở lượt 2/4) — bỏ.
  - Whisper trộn giản/thể phồn (閉上眼, 回憶, 遺憾, 結局, 當初, 淚濕, 蒼天, 憐惜, 從來…) — lời trong file này chuẩn hoá giản thể như nguồn.

## Điểm chưa chắc

1. **Chữ dựa vào nguồn không chính thức**: 惦记 (Whisper không nghe đúng lần nào), 怜惜, 落心里/落心底 — nếu Anh nghe khác hoặc có nguồn LRC chính thức thì sửa 3 chỗ này trước.
2. **Mốc câu đầu lượt 1/3**: Whisper cho 闭 bắt đầu 20,56 nhưng sóng âm dải giọng (300–3400 Hz) chỉ nhảy ở ~21,30 (trước đó là tiếng bass dạo); đã đặt start 21,10 (220,13 ở lượt 3). Cần Anh nghe kiểm: nếu giọng vào thật từ ~20,6 rất nhỏ thì lùi lại. Câu đầu lượt 2/4 start 107,55/306,58, giọng rõ ~107,80.
3. **Mốc điệp khúc**: 我 ở đầu điệp khúc hát nhỏ như nốt lấy đà; start 48,92/135,56 (247,95/334,59 vòng 2) theo Whisper, tiếng 怨 rõ ở ~49,66/136,14. Sai số ±0,3 s.
4. **Cuối mỗi lượt hát**: chữ 弃 ngân + vang; end 86,30/173,00 (+199,033 vòng 2) theo chỗ năng lượng dải giọng tụt, sai số ±0,4 s. Whisper kéo segment 说要放弃 tới 93,08 là gồm cả nhạc dạo giữa — không dùng.
5. Các mốc còn lại sai số ước ±0,2–0,3 s (word timestamp của hát DJ, beat mạnh).
6. Dạo đầu/dạo giữa/nhạc kết: không nhận diện được lời; nếu có tiếng đệm/humming/DJ tag rất nhỏ thì Whisper medium không bắt được — coi như nhạc không lời.

## File trong thư mục này

- `src.m4a` — audio gốc tải từ video IHSu9bEGS-k (format 140).
- `../songs/wo-yuan-tian-yuan-di-bu-yuan-ni/audio.mp3` — MP3 128 kbps, 399,778 s.
- `whisper.json` — kết quả faster-whisper medium (segment + word timestamps + prob).
- `whisper.log`, `transcribe.py`, `yt-info.json`, `yt-dlp.log`, `make_timing_md.py` — provenance/script.
- Lưu ý cài đặt: `pip install --break-system-packages faster-whisper` lỗi gỡ typing_extensions của Debian nên đã cài vào `pylibs/` trong thư mục này rồi xoá sau khi chạy; bản av mới không tương thích decode của faster-whisper nên transcribe từ PCM 16 kHz trích bằng ffmpeg.
