---
name: color-grading
description: Dùng khi cân màu, đồng bộ các góc máy, tạo sắc thái phim Hàn hoặc kiểm tra sai màu giữa Blender, ảnh đồ họa và bản video xuất từ Liz-AL.
---

# Chỉnh màu theo diễn biến cảnh

1. Chọn một khung tham chiếu cho mỗi bối cảnh và một khung trước, sau mỗi điểm cắt. Ghi điều khán giả cần nhìn thấy, nguồn sáng chính và cảm xúc cần giữ.
2. Xác định không gian màu, hàm truyền và dải tín hiệu của từng nguồn. Xem cả thiết lập render. Nếu thiếu thông tin, ghi rõ giả định và thử trên một đoạn ngắn. Với EXR tuyến tính từ Blender, xác nhận cấu hình OCIO của cảnh trước khi chọn phép biến đổi hiển thị. Với PNG đã qua biến đổi hiển thị, tránh áp dụng cùng phép biến đổi lần thứ hai.
3. Cân phơi sáng và cân bằng trắng trước. So khớp độ sáng của chủ thể và vật trung tính giữa các góc máy, rồi mới chỉnh tương phản và độ bão hòa. Giữ các khác biệt ánh sáng có chủ ý. Chỉnh màu chân dung theo từng người trong cảnh.
4. Thử hai phương án trên cùng đoạn ngắn. Chẳng hạn, cảnh đợi chuyến xe cuối ở Seoul có thể giữ ánh đèn ấm trên khuôn mặt khi nhân vật còn hy vọng. Đến lúc xe rời bến, để ánh xanh từ biển báo lấn dần vào hậu cảnh. Nếu cảnh chuyển thành trinh thám, giữ đủ chi tiết để đọc manh mối ở mép khung.
5. Xuất thử, đối chiếu cùng khung giữa bản gốc và bản mã hóa. Kiểm tra chuyển sắc bầu trời, chi tiết áo tối, đèn neon, viền chữ và độ ổn định khi cắt cảnh.

## Đo trên bản xuất

Chạy từ thư mục gốc, thay đường dẫn và giây lấy mẫu theo cảnh.

```bash
ffprobe -v error -select_streams v:0 -show_entries stream=pix_fmt,color_range,color_space,color_transfer,color_primaries -of default=nw=1 out/Liz-AL.mp4
ffmpeg -v error -ss 1 -i out/Liz-AL.mp4 -vf 'signalstats,metadata=mode=print:file=-' -frames:v 1 -an -f null -
```

Đầu ra Remotion mặc định dùng BT.709. Với YUV 8 bit dải TV, mức Y danh định là 16–235. Khi YMIN hoặc YMAX vượt khoảng này, kiểm tra vùng bị ảnh hưởng qua nhiều khung và xem có mất chi tiết hay không. Tránh ép toàn bộ cảnh theo một điểm sáng lẻ. Gắn nhãn màu cho tệp không tự chuyển đổi giá trị pixel.

Khi bàn giao, ghi lại khung tham chiếu, thứ tự biến đổi, thông số đã chỉnh và giả định còn lại để tái tạo màu cho cảnh kế tiếp.

## So màu giữa toàn cảnh và cận cảnh

- **Ghép màu trước khi tạo sắc thái.** Chọn một vật xuất hiện ở cả hai góc máy trong cùng điều kiện sáng. Với *Sau cơn mưa*, có thể dùng mảng áo dưới ô. Tránh giọt nước và biển hiệu đang phản chiếu. Điều chỉnh độ sáng trước, sau đó cân lệch màu. Giữ thay đổi có chủ đích khi nhân vật rời vùng đèn tiệm.
- **Thử một biến mỗi lần.** Giữ bản A đã cân. Ở bản B, thử giảm bão hòa vùng tối để ánh ấm còn lại trên mặt nổi lên. Dùng vùng chọn có biên mềm, theo dõi qua chuyển động và kiểm tra viền tóc. So hai bản cùng thời điểm trên một màn hình ở cùng độ sáng.
- **Đo vùng tương ứng.** Thay thông số cắt theo vị trí vật ở mỗi góc máy. Ví dụ sau lấy ô trung tâm rộng và cao bằng một phần tư khung hình từ video mẫu.

```bash
ffmpeg -v error -ss 1 -i out/Liz-AL.mp4 -vf 'crop=iw/4:ih/4:iw*3/8:ih*3/8,signalstats,metadata=mode=print:file=-' -frames:v 1 -an -f null -
```

Trong [signalstats của FFmpeg](https://ffmpeg.org/ffmpeg-filters.html#signalstats), YLOW và YHIGH là phân vị 10% và 90% của luma. So cả hai cùng YAVG qua vài khung có cùng dải tín hiệu và độ sâu bit. Nếu chỉ YMAX nhảy, kiểm tra xem ánh lóe có đi qua vật hay không. Khi cả vùng cùng nhảy, kiểm tra phơi sáng, lớp chỉnh màu và điểm cắt. Dùng RGB parade để xem lệch kênh và kiểm tra bản xuất ở tốc độ thật trước khi quyết định.
