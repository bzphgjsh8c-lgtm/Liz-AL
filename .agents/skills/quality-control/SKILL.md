---
name: quality-control
description: Dùng trước khi bàn giao phim, hoạt hình, ảnh, slide hoặc thay đổi bộ công cụ Liz-AL. Chọn kiểm thử theo sản phẩm, kiểm tra tệp xuất và báo cáo phạm vi đã xác minh.
---

# Kiểm soát chất lượng trước khi bàn giao

## Xác định tiêu chí

Ghi tệp đích, nơi phát, ngôn ngữ, thời lượng, độ phân giải, tốc độ khung, âm thanh và yêu cầu riêng của Won. Đánh dấu chủ ý như cảnh đứng hình, tắt tiếng hoặc đổi màu đột ngột trong hồi tưởng. Với phim Hàn có phụ đề, kiểm tra dấu tiếng Việt, ghép âm Hangul, xuống dòng và khoảng trống quanh mặt nhân vật.

## Chọn bài kiểm thử đúng phạm vi

Chạy từ thư mục gốc. Các lệnh tạo sản phẩm có thể ghi đè tệp trong `out/`. Bảo toàn bản người dùng đang chỉnh trước khi chạy. Đối chiếu lệnh với `package.json` nếu dự án đã đổi.

| Trường hợp | Kiểm tra | Giới hạn |
| --- | --- | --- |
| Thư viện và hướng dẫn Remotion | `npm run check` | Xác nhận cấu hình và phụ thuộc, chưa render phim. |
| Thay đổi bộ công cụ gốc | `npm test` | Xuất một ảnh Remotion và thử các công cụ tạo tài sản. |
| Thay đổi phim Orbit | `npm run render` | Dựng lại cả hình lẫn tiếng và kiểm tra phim mới. |
| MP4 Orbit có sẵn | `npm run verify` | Áp dụng riêng cho tiêu chuẩn phim mẫu Orbit. |
| Hiệu ứng Vision | `npm run vision` hoặc `npm run vision:verify` nếu đã có tệp | Bài mẫu này không có âm thanh. |

Ngưỡng trên 95% khung thu nhỏ khác nhau của Orbit phù hợp với mẫu chuyển động liên tục. Với cảnh tĩnh có chủ ý, kiểm tra đoạn giữ hình theo kịch bản. Đừng sửa ngưỡng chung chỉ để vượt bài thử.

## Kiểm tra tệp thật

Thay đường dẫn dưới đây bằng tệp cần bàn giao. Kiểm tra thông số và giải mã cả phim để tìm lỗi.

```bash
ffprobe -v error -show_entries stream=codec_type,codec_name,width,height,pix_fmt,avg_frame_rate,nb_frames,duration,sample_rate,channels -of compact out/Liz-AL.mp4
ffmpeg -v error -xerror -i out/Liz-AL.mp4 -map 0:v:0 -map '0:a?' -f null -
```

- So dữ liệu luồng với tiêu chí. Với video tốc độ cố định, kiểm tra số khung bằng thời lượng nhân fps khi tích là số nguyên. Nếu thiếu `nb_frames`, dùng FFprobe với `-count_frames` và đọc `nb_read_frames`. Nếu yêu cầu có tiếng thì phải xác nhận luồng âm thanh tồn tại và có tín hiệu.
- Mở bản xuất. Xem đầu, cuối, giữa và hai phía mỗi điểm cắt. Kiểm tra phản ứng nhân vật đúng nhịp lời, hướng nhìn, đổi trục máy, độ sáng, mất tiếng và lỗi đồng bộ. Xem toàn bộ bản ngắn ở tốc độ thật khi có thể.
- Với ảnh, xem cả ở 100% và kích thước sử dụng. Với slide, mở bằng ứng dụng trình chiếu hoặc kết xuất PDF rồi xem từng trang để phát hiện tràn chữ, lỗi phông hay ảnh thiếu.
- Khi phát hiện lỗi, lưu mốc thời gian hoặc số trang, sửa nguyên nhân, xuất lại và kiểm tra cả vị trí lỗi lẫn phần liên quan. Báo tệp đã kiểm, phép đo, bước đạt, lỗi còn lại và phần chưa xác minh. Phân biệt kết quả tự động với phần đã trực tiếp xem hoặc nghe.
