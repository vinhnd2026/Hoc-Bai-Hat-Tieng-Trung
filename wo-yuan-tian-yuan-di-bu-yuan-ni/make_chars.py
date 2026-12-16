#!/usr/bin/env python3
# Chiết tự 81 chữ bài 我怨天怨地不怨你 -> data-parts/chars.json
# Chữ đã có ở bài 1-2 thì dùng lại nguyên văn; chữ mới soạn ở NEW dưới đây.
# (chữ, pinyin, Hán Việt, nghĩa, bộ thủ, tách chữ, loại cấu tạo, mẹo nhớ, phồn thể)
import json
from pathlib import Path

NEW = [
("闭","bì","bế","đóng, nhắm","门 — Môn (cửa)","门 + 才","Hội ý","Mẹo nhớ: tay (才) khép cửa (门) lại — đóng, nhắm mắt.","閉"),
("上","shàng","thượng","trên, lên","一 — Nhất","一 + 丨 (chỉ phía trên)","Chỉ sự","Mẹo nhớ: nét sổ vươn lên trên vạch ngang — phía trên.","上"),
("眼","yǎn","nhãn","mắt","目 — Mục (mắt)","目 + 艮","Hình thanh: 艮 (gèn) gợi âm gần","Mẹo nhớ: bộ mắt (目) là chính, phần còn lại gợi âm.","眼"),
("全","quán","toàn","toàn bộ, tất cả","入 — Nhập (vào)","人 + 王","Hội ý","Mẹo nhớ: người (人) đứng trên vua (王), đủ cả — toàn bộ.","全"),
("忆","yì","ức","nhớ, hồi ức","忄 — Tâm (tim)","忄 + 乙","Hình thanh: 乙 (yǐ) gợi âm","Mẹo nhớ: tim (忄) giữ lại điều đã qua — ký ức.","憶"),
("偏","piān","thiên","lệch, lại cứ","亻 — Nhân (người)","亻 + 扁","Hình thanh: 扁 (biǎn) gợi âm gần","Mẹo nhớ: người (亻) đứng lệch một bên (扁) — cứ trái ý.","偏"),
("随","suí","tùy","theo, đi theo","阝 — Phụ (gò đất)","阝 + 辶 + 有 (biến dạng)","Hội ý/hình thanh","Mẹo nhớ: bước đi (辶) theo sau người phía trước.","隨"),
("用","yòng","dụng","dùng, sử dụng","用 — Dụng","丿 + 冂 + 丨","Tượng hình","Mẹo nhớ: khung đựng đồ có tay cầm — lấy ra dùng.","用"),
("场","chǎng","trường","cuộc, bãi, sân","土 — Thổ (đất)","土 + 𠃓","Hình thanh","Mẹo nhớ: khoảng đất (土) trống làm sân — một cuộc, một trận.","場"),
("却","què","khước","lại, nhưng lại","卩 — Tiết (đốt tre)","去 + 卩","Hội ý","Mẹo nhớ: định đi (去) mà bị giữ lại (卩) — lại quay ngược.","卻"),
("惦","diàn","điếm","nhớ mong","忄 — Tâm (tim)","忄 + 店","Hình thanh: 店 (diàn) gợi âm","Mẹo nhớ: tim (忄) cứ nhớ về quán quen (店) — nhớ mong.","惦"),
("记","jì","ký","ghi nhớ, nhớ","讠 — Ngôn (lời nói)","讠 + 己","Hình thanh: 己 (jǐ) gợi âm gần","Mẹo nhớ: lời (讠) ghi cho chính mình (己) — ghi nhớ.","記"),
("像","xiàng","tượng","giống như, hình tượng","亻 — Nhân (người)","亻 + 象","Hình thanh: 象 (xiàng) gợi âm","Mẹo nhớ: người (亻) giống hình con voi (象) trong tranh — giống như.","像"),
("窗","chuāng","song","cửa sổ","穴 — Huyệt (hang)","穴 + 囱","Hội ý","Mẹo nhớ: lỗ (穴) trên tường cho khói sáng qua — cửa sổ.","窗"),
("外","wài","ngoại","ngoài, bên ngoài","夕 — Tịch (buổi tối)","夕 + 卜","Hội ý","Mẹo nhớ: tối (夕) phải bói (卜) ngoài trời — bên ngoài.","外"),
("雨","yǔ","vũ","mưa","雨 — Vũ","一 + 冂 + 丶丶丶丶 (giọt mưa rơi)","Tượng hình","Mẹo nhớ: mây trên trời, bốn giọt mưa rơi xuống.","雨"),
("滴","dī","trích","giọt, nhỏ giọt","氵 — Thủy (nước)","氵 + 啇","Hình thanh: 啇 (dī) gợi âm","Mẹo nhớ: nước (氵) rơi từng giọt.","滴"),
("点","diǎn","điểm","điểm, hạt nhỏ","灬 — Hỏa (lửa, bốn chấm)","占 + 灬","Hình thanh: 占 (zhān) gợi âm gần","Mẹo nhớ: một chấm nhỏ như đốm lửa (灬).","點"),
("落","luò","lạc","rơi, rớt","艹 — Thảo (cỏ)","艹 + 洛","Hình thanh: 洛 (luò) gợi âm","Mẹo nhớ: lá cỏ (艹) rơi xuống nước.","落"),
("过","guò","quá","qua, đã từng (guo)","辶 — Sước (đi)","寸 + 辶","Hội ý","Mẹo nhớ: bước đi (辶) qua từng tấc (寸) — đã đi qua, đã từng.","過"),
("天","tiān","thiên","trời, ngày","大 — Đại (lớn)","一 + 大","Chỉ sự","Mẹo nhớ: vạch ngang trên đầu người lớn (大) — bầu trời.","天"),
("曾","céng","tằng","đã từng","曰 — Viết (nói)","丷 + 囗 + 日 (biến dạng)","Hội ý","Mẹo nhớ: chuyện cũ kể lại (曰) — đã từng xảy ra.","曾"),
("只","zhǐ","chỉ","chỉ, duy nhất","口 — Khẩu (miệng)","口 + 丷","Hội ý","Mẹo nhớ: một miệng (口) nói một điều duy nhất — chỉ.","只"),
("恨","hèn","hận","hận, tiếc hận","忄 — Tâm (tim)","忄 + 艮","Hình thanh: 艮 (gèn) gợi âm gần","Mẹo nhớ: tim (忄) cứng lại (艮) vì tiếc hận.","恨"),
("遗","yí","di","để lại, sót lại","辶 — Sước (đi)","贵 + 辶","Hình thanh: 贵 (guì) gợi âm gần xưa","Mẹo nhớ: đi (辶) rồi để sót lại vật quý (贵).","遺"),
("憾","hàn","hám","tiếc nuối","忄 — Tâm (tim)","忄 + 感","Hình thanh: 感 (gǎn) gợi âm gần","Mẹo nhớ: tim (忄) đầy cảm xúc (感) tiếc nuối.","憾"),
("成","chéng","thành","thành, trở thành","戈 — Qua (giáo mác)","丿 + 𠂉 + 戈","Hội ý","Mẹo nhớ: cầm giáo (戈) giữ thành — việc đã thành.","成"),
("结","jié","kết","kết, buộc","纟 — Mịch (sợi tơ)","纟 + 吉","Hình thanh: 吉 (jí) gợi âm gần","Mẹo nhớ: sợi tơ (纟) buộc nút lại — kết.","結"),
("局","jú","cục","cục diện, ván","尸 — Thi","尸 + 句","Hình thanh: 句 (jù) gợi âm gần","Mẹo nhớ: thế cờ đã bày xong — cục diện, kết cục.","局"),
("如","rú","như","như, nếu như","女 — Nữ (con gái)","女 + 口","Hội ý","Mẹo nhớ: lời (口) của người con gái (女) thuận theo — như.","如"),
("果","guǒ","quả","quả, kết quả","木 — Mộc (cây)","日 + 木","Hội ý","Mẹo nhớ: mặt trời (日) trên cây (木) kết thành quả.","果"),
("初","chū","sơ","ban đầu, đầu tiên","衤 — Y (áo)","衤 + 刀","Hội ý","Mẹo nhớ: dao (刀) cắt vải (衤) lúc bắt đầu may — ban đầu.","初"),
("没","méi","một","không có, chưa","氵 — Thủy (nước)","氵 + 殳","Hình thanh","Mẹo nhớ: chìm xuống nước (氵) mất hút — không còn, không có.","沒"),
("有","yǒu","hữu","có","月 — Nguyệt (trăng/thịt)","𠂉 + 月","Hội ý","Mẹo nhớ: tay cầm miếng thịt (月) — có của, có.","有"),
("今","jīn","kim","nay, hiện nay","人 — Nhân (người)","人 + 一 + 𠃌","Hội ý","Mẹo nhớ: người (人) ở thời điểm này — hôm nay, nay.","今"),
("怎","zěn","chẩm","sao, thế nào","心 — Tâm (tim)","乍 + 心","Hình thanh: 乍 (zhà) gợi âm gần","Mẹo nhớ: tim (心) chợt (乍) hỏi: sao lại thế?","怎"),
("么","me","ma","gì (trong 怎么/什么)","丿 — Phiệt","丿 + 厶","Tượng hình","Mẹo nhớ: nét cong nhỏ đọc nhẹ me, đi kèm chữ khác mới có nghĩa.","麼"),
("会","huì","hội","sẽ, có thể, họp","人 — Nhân (người)","人 + 云","Hội ý","Mẹo nhớ: người (人) tụ lại như mây (云) — họp, rồi sẽ.","會"),
("为","wèi","vị","vì, cho (wéi: làm)","丶 — Chủ","丶 + 丿 + 𠃌 + 丶","Tượng hình","Mẹo nhớ: tay dắt voi làm việc — vì ai đó mà làm.","為"),
("泪","lèi","lệ","nước mắt","氵 — Thủy (nước)","氵 + 目","Hội ý","Mẹo nhớ: nước (氵) chảy ra từ mắt (目) — nước mắt.","淚"),
("湿","shī","thấp","ướt","氵 — Thủy (nước)","氵 + 显","Hình thanh","Mẹo nhớ: nước (氵) thấm rõ (显) ra ngoài — ướt.","濕"),
("底","dǐ","để","đáy, bên dưới","广 — Nghiễm (mái nhà)","广 + 氐","Hình thanh: 氐 (dī) gợi âm","Mẹo nhớ: phần thấp nhất dưới mái nhà (广) — đáy.","底"),
("苍","cāng","thương","xanh thẫm","艹 — Thảo (cỏ)","艹 + 仓","Hình thanh: 仓 (cāng) gợi âm","Mẹo nhớ: cỏ (艹) xanh thẫm như trời xa — thương thiên.","蒼"),
("懂","dǒng","đổng","hiểu, biết","忄 — Tâm (tim)","忄 + 董","Hình thanh: 董 (dǒng) gợi âm","Mẹo nhớ: tim (忄) sáng ra — hiểu.","懂"),
("怜","lián","liên","thương xót","忄 — Tâm (tim)","忄 + 令","Hình thanh: 令 (lìng) gợi âm gần","Mẹo nhớ: tim (忄) mềm lại — thương xót.","憐"),
("惜","xī","tích","tiếc, trân trọng","忄 — Tâm (tim)","忄 + 昔","Hình thanh: 昔 (xī) gợi âm","Mẹo nhớ: tim (忄) nhớ ngày xưa (昔) mà tiếc, trân trọng.","惜"),
("要","yào","yếu","muốn, phải, cần","覀 — Tây (biến dạng)","覀 + 女","Hội ý","Mẹo nhớ: hai tay giữ chặt điều mình muốn.","要"),
("让","ràng","nhượng","khiến, để cho, nhường","讠 — Ngôn (lời nói)","讠 + 上","Hình thanh: 上 (shàng) gợi âm gần","Mẹo nhớ: nói (讠) nhường người khác lên trước (上) — để cho, khiến.","讓"),
("两","liǎng","lưỡng","hai (đếm)","一 — Nhất","一 + 冂 + 人人","Hội ý","Mẹo nhớ: hai người (人人) dưới một mái — hai.","兩"),
("说","shuō","thuyết","nói","讠 — Ngôn (lời nói)","讠 + 兑","Hình thanh: 兑 (duì) gợi âm gần","Mẹo nhớ: miệng nói (讠) thành lời.","說"),
("弃","qì","khí","bỏ, từ bỏ","廾 — Củng (hai tay)","丶 + 𠂉 + 廾 (biến dạng)","Hội ý","Mẹo nhớ: hai tay (廾) buông vật xuống — từ bỏ.","棄"),
]

ROOT = Path(__file__).resolve().parent.parent
pool = {}
for f in [ROOT / "wushinian-yihou/data-parts/chars.json",
          ROOT / "ai-jiangshan-geng-ai-meiren/data-parts/chars-a.json",
          ROOT / "ai-jiangshan-geng-ai-meiren/data-parts/chars-b.json"]:
    pool.update(json.loads(f.read_text(encoding="utf-8")))

lines = json.loads((Path(__file__).parent / "data-parts/lines.json").read_text(encoding="utf-8"))
used = []
for l in lines:
    for c in l["zh"]:
        if c not in used:
            used.append(c)

new = {c[0]: {"pinyin": c[1], "hanviet": c[2], "vi": c[3], "radical": c[4],
              "decomp": c[5], "type": c[6], "mnemonic": c[7], "traditional": c[8]} for c in NEW}
chars = {}
for c in used:
    assert c in new or c in pool, f"thiếu chiết tự: {c}"
    chars[c] = new.get(c) or pool[c]
out = Path(__file__).parent / "data-parts"
(out / "chars.json").write_text(json.dumps(chars, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(chars), "chữ (mới soạn", len(new), ")")
