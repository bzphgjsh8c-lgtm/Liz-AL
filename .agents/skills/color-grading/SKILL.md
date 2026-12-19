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
