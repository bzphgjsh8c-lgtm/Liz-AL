---
name: sound-design
description: Dùng khi xây dựng không gian âm thanh, đồng bộ hiệu ứng với hình, phối thoại và nhạc, hoặc đo độ lớn và đỉnh âm trên video đã mã hóa.
---

# Thiết kế âm thanh và kiểm tra bản phối

1. Xem phim một lượt không tiếng. Đánh dấu hành động đồng bộ, câu thoại quan trọng, khoảng lặng và thời điểm chuyển góc nghe. Lập bảng có thời gian, lớp âm, vị trí, thao tác tăng giảm âm lượng và nguồn tư liệu.
2. Tách thoại, âm nền liên tục, âm hành động và nhạc. Ưu tiên nguồn tự thu, tự tổng hợp hoặc có quyền sử dụng. Đặt mức thoại trước rồi kiểm tra từng lớp khi thêm vào. Giảm nhạc có chọn lọc ở câu thoại bị che. Nối âm nền bằng đoạn chuyển mượt ngắn, nghe lại để tránh tiếng bật.
3. Giữ phối cảnh phù hợp với vị trí máy. Trong cảnh sân ga đêm, cho tiếng chuông tàu vang trước khi cắt tới sân ga khoảng 0,3 giây. Sau câu tạm biệt, kéo tiếng mưa qua góc máy mới và hoãn nhạc đến khi nhân vật rời khung. Với cảnh hài, thử dừng nhạc ngay trước phản ứng và so hai độ dài khoảng nghỉ.
4. Dùng cùng mốc thời gian với hình. Với tốc độ khung cố định, vị trí mẫu của khung `f` là `round(f * sampleRate / fps)`. Ở 48 kHz và 60 fps, khung 120 ứng với mẫu 96.000 mỗi kênh. Tính từng mốc từ đầu để tránh tích lũy sai số. Với nguồn có tốc độ khung biến thiên, bám theo dấu thời gian thực.
5. Xuất và nghe lại tệp đã mã hóa. Kiểm tra tiếng đầu, đuôi vang, phụ âm, tiếng nền qua điểm cắt và khả năng nghe thoại trên loa nhỏ. Nghe thêm bản gộp mono để phát hiện triệt tiêu pha. Nếu chỉ đo bằng phần mềm, nói rõ phần chưa nghe được.

## Đo và bàn giao

Âm nhạc mẫu của Orbit được tổng hợp trong `scripts/sound.mjs` rồi ghép bằng FFmpeg. Chạy từ thư mục gốc để đo bản MP4 cuối.

```bash
ffmpeg -hide_banner -nostats -i out/Liz-AL.mp4 -vn -af ebur128=peak=true -f null -
```

Đọc phần Summary, ghi mức tích hợp I theo LUFS và đỉnh thực theo dBTP. Chọn mục tiêu theo nơi phát. Ví dụ, nếu bản xem web đặt trần −1 dBTP và đỉnh đo được là −0,3 dBTP, giảm ít nhất 0,7 dB rồi mã hóa và đo lại. Đối với bản phim chiếu rạp, lấy quy cách của nơi chiếu. Giữ riêng bản phối gốc và ghi các thay đổi khi xuất.
