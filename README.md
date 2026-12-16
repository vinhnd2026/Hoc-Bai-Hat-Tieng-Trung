# 🎵 Học tiếng Trung qua bài hát

Học tiếng Trung qua bài hát theo hai giai đoạn:

1. **Nghe trọn bài** — khung phát như video karaoke, nhúng MV chính thức từ YouTube (bản file HTML độc lập thì nhúng sẵn âm thanh tải về), phụ đề chữ Hán + pinyin
   (+ Hán Việt, dịch nghĩa, bật/tắt được) chạy đồng bộ theo giọng hát;
   bấm vào câu nào nghe từ câu đó, chỉnh tốc độ, nhảy theo đoạn.
2. **Học từng câu** — nghe lại từng câu (lặp được), giải nghĩa từng từ,
   điểm ngữ pháp nếu có, hình ảnh văn hoá; bấm vào chữ hoặc từ để xem
   **chiết tự, bộ thủ, cấu tạo, cách nhớ, chữ phồn thể**.
   Đánh dấu câu đã thuộc, tiến độ lưu trên trình duyệt.

## Danh sách bài hát

| Bài | Ca sĩ | Câu học | Chữ có chiết tự |
|---|---|---|---|
| [爱江山更爱美人 — Yêu Giang Sơn Càng Yêu Mỹ Nhân](songs/ai-jiangshan-geng-ai-meiren/index.html) | 李丽芬 (Lý Lệ Phân) | 23 | 118 |
| [五十年以后 — Năm Mươi Năm Sau](songs/wushinian-yihou/index.html) | 海来阿木 (Hải Lai A Mộc) | 15 | 113 |
| [我怨天怨地不怨你 — Anh Oán Trời Oán Đất Không Oán Em](songs/wo-yuan-tian-yuan-di-bu-yuan-ni/index.html) | 烟嗓船长 (Yên Tảng Thuyền Trưởng) | 9 | 81 |

## Cấu trúc repo

```
index.html                  Trang mục lục
assets/app.css, app.js      Giao diện + trình phát dùng chung cho mọi bài
songs/<slug>/index.html     Trang bài hát (dữ liệu nhúng sẵn)
songs/<slug>/song.json      Dữ liệu bài: câu, từ vựng, ngữ pháp, chiết tự, mốc thời gian
songs/<slug>/               Trang bài + dữ liệu (video nhúng từ YouTube chính thức, không chứa mp3)
tools/build_song.py         Ghép dữ liệu bài 1 thành song.json + trang bài
tools/build_song2.py        Như trên cho bài 2 (五十年以后, chưa tạo voice thuyết minh)
tools/build_song3.py        Như trên cho bài 3 (我怨天怨地不怨你, chưa tạo voice thuyết minh)
tools/song-template.html    Mẫu trang bài hát
ai-jiangshan-.../data-parts Dữ liệu nguồn từng phần của bài 1
```

## Thêm bài hát mới

1. Chọn bản thu chính thức trên YouTube để nhúng; tải âm thanh về máy để đo mốc thời gian (không đẩy mp3 lên repo public).
2. Đo mốc thời gian từng câu từ chính bản thu đó (nhận diện giọng hát +
   đối chiếu LRC nếu có), ghi vào `tools/build_song.py` hoặc file dữ liệu của bài.
3. Soạn dữ liệu: từng câu (pinyin biến điệu thực tế, Hán Việt, dịch thơ +
   dịch sát, tách từ hết câu, ngữ pháp chỉ điểm thật có, ghi chú văn hoá)
   và chiết tự mọi chữ trong bài.
4. Chạy script build, kiểm tra trên máy tính + điện thoại trước khi đẩy lên.

## Lưu ý bản quyền

Trang học tập phi thương mại. Âm thanh, lời bài hát thuộc bản quyền của
tác giả, ca sĩ và hãng đĩa; mỗi bài ghi rõ nguồn YouTube gốc. Phần cách nhớ
chữ là mẹo ghi nhớ dựa trên thành phần chữ, không phải nguồn gốc lịch sử.
