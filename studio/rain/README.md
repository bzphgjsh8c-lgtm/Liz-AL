# Sau cơn mưa · 비가 그친 뒤

[Xem phim 20 giây](../../out/rain/sau-con-mua.mp4) · [Khung tiêu đề](../../out/rain/poster.jpg)

Hai người bạn đi bên nhau qua phố Seoul. Mưa đã tạnh. Vì sao chẳng ai gấp ô?

## Năm cảnh và bốn kỹ thuật

| Giây | Hình và tiếng | Điều cần kiểm tra |
| --- | --- | --- |
| 0–4 | Mặt đường phản chiếu ánh tiệm sách. Hai người đi xa dần trong mưa. | [Ánh sáng](../../.agents/skills/korean-cinematography/SKILL.md) ấm từ tiệm sách ở trái, lạnh từ trời. Bóng bắt đầu dưới giày. |
| 4–8 | Máy theo sau hai vai, ô nghiêng dần về phía cô gái. | [Màu sắc](../../.agents/skills/color-grading/SKILL.md) giữ áo kem, áo xanh và chi tiết ở phần tóc tối khi phông chuyển mờ. |
| 8–11,75 | Giọt nước lớn dần ở đầu nan, rơi lúc 10,65 giây. Tiếng chạm đất ngoài hình lúc 11,15 giây. | [Ghép lớp](../../.agents/skills/visual-storytelling/SKILL.md) giữ giọt bám ở mép ô trước khi rơi. Vệt sáng và phố đảo chiều mô phỏng khúc xạ. |
| 11,75–16 | Cô ngẩng lên. Cậu đợi một nhịp trước khi đáp. | [Chỉ đạo cảm xúc](../../.agents/skills/screenwriting/SKILL.md) qua hướng nhìn, chớp mắt và nụ cười sau câu trả lời. |
| 16–20 | Về góc rộng. Nhạc lên lại, mưa đã dứt, ô vẫn mở. | Thử tắt tiếng. Cảnh cuối có trả lời câu hỏi ở cảnh trước không? |

Hai câu thoại hiện trực tiếp trên hình, không có giọng đọc. Từ 12,25 đến 13,9 giây là “비 그쳤어.” / “Mưa tạnh rồi mà.” Từ 14,55 đến 15,8 giây là “알아.” / “Tớ biết.”

## Dựng lại từ thư mục gốc

Chỉ xem phim thì mở MP4. Để sửa và dựng lại trên Linux x86-64, cần Node từ 22.13, Python 3.12, Bash, uv, Chromium, FFmpeg có libx264, ebur128 và FFprobe. Cài Noto Serif CJK KR, Noto Sans và bảo đảm Chromium nhận đúng phông. Có thể đặt biến môi trường `CHROME_PATH` tới trình duyệt. Dùng môi trường Liz-AL và Studio đã cài nếu có. Nếu bắt đầu từ checkout sạch, chuẩn bị riêng các phụ thuộc cần dùng bằng hai lệnh sau.

```sh
npm ci --no-audit --no-fund
uv sync --project studio --locked --inexact --extra media
```

Dựng trong bản làm việc riêng vì các lệnh thay tệp cùng tên trong `out/rain/`. Lệnh đầu dưới đây tạo WAV, dựng hình và tự kiểm tra. Lệnh thứ hai chỉ kiểm tra MP4 sẵn có. Lệnh cuối xuất vài khung JPEG được đánh số từ 0 đến 479.

```sh
npm run rain
npm run rain:verify
node studio/rain/render.mjs 48 144 254 257 321 369 430
```

- [stage.js](stage.js) dùng phông minh họa [seoul.png](seoul.png) tạo bằng công cụ tạo ảnh cho phim này. Phông tĩnh có các mức nhòe riêng. Hạt mưa, vòng nước, ánh đèn và lớp hạt phim được vẽ theo thời gian. Lớp hình dùng hạt giống cố định để tua đến khung bất kỳ.
- [walk.js](walk.js), [glass.js](glass.js) và [faces.js](faces.js) dựng hoạt hình 2D bằng đường cong Canvas, phép biến đổi khớp và mặt nạ. Hai nhân vật hư cấu, ô, nước và nét mặt được vẽ bằng mã. Đây là mô phỏng cách điệu, không có mô phỏng chất lỏng hay máy quay vật lý.
- [cut.js](cut.js) điều khiển điểm cắt, phụ đề, nhan đề và chuyển tối. [score.py](score.py) tổng hợp giai điệu piano gốc, bước chân, mưa và giọt nước với NumPy, SciPy và SoundFile. Không tải mô hình hay gọi API lúc dựng.
- [render.mjs](render.mjs) chạy Playwright với Chromium, chặn yêu cầu mạng của trang và chuyển từng khung sang FFmpeg. Đầu ra H.264 1920×1080, 24 fps, YUV 4∶2∶0 BT.709 và AAC stereo 48 kHz.
- [verify.py](verify.py) đọc mốc trình chiếu, giải mã toàn bộ phim, kiểm tra độ dài và định dạng, đo mức âm và so độ sáng giữa các khung. Xem lại cảnh báo về điểm cắt, trùng khung và âm lượng nếu có. Phép đo không đánh giá diễn xuất, lỗi vẽ hay chính tả. Khi đổi thời lượng hoặc vị trí cắt, sửa cả mốc kiểm tra tương ứng.

ChatGPT có quyền đọc kho có thể tham khảo các bảng và mã. Dựng lại cần môi trường cục bộ đủ phụ thuộc. Khác phiên bản Chromium, FFmpeg hoặc phông có thể làm thay đổi nét chữ và tệp mã hóa.
