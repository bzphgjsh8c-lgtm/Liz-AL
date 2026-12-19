# Báo cáo kiểm thử Liz-AL

**9/9 công cụ gốc đạt các bài thử.** Xem thêm [kết quả Vision](#vision) cho năm công cụ bổ sung. Đã cài và kiểm tra trên Debian 13 x86-64 với 2 CPU, 8 GiB RAM, Node.js 24.22.3, npm 11.19.1, Python 3.12.14 và uv 0.13.9. Không dùng API trả phí.

| Công cụ và nguồn | Phiên bản | Kiểm tra thực tế |
| --- | --- | --- |
| [Remotion Agent Skills](https://github.com/remotion-dev/skills/tree/5aa7ec5dea3e3f8dcb97345393b05a4f43648e1a) | 4.0.550 | Đã cài remotion-best-practices cho Codex, khôi phục lại bằng tệp khóa, khớp SHA-256 của 129 tệp và đủ 13 hướng dẫn. |
| [Remotion](https://www.npmjs.com/package/remotion) | 4.0.550 | CLI, renderer và thư viện cùng phiên bản. Đã xuất ảnh bìa và 480 khung hình H.264 bằng Chromium. |
| [FFmpeg và FFprobe](https://packages.debian.org/trixie/ffmpeg) | 7.1.5 | Gói Debian có sẵn. Ghép nhạc, đọc thông số, giải mã hình và tiếng, kiểm tra số khung. |
| [Blender](https://packages.debian.org/trixie/blender) | 4.3.2 | Gói Debian có sẵn. Dựng nút ba lá trong Cycles bằng CPU, xuất PNG 960 × 540. |
| [Three.js](https://www.npmjs.com/package/three) | 0.187.0 | Vẽ mô hình 8.640 tam giác bằng WebGL 2, không có lỗi WebGL. Dùng phép quay và phép chiếu 3D cho phim chính. |
| [GSAP](https://www.npmjs.com/package/gsap) | 3.15.1 | Tua đến giữa chuyển động xoay 1,6 radian. Góc đo được 0,8 radian, ảnh sau khác ảnh trước. |
| [Manim Community](https://pypi.org/project/manim/0.22.1/) | 0.22.1 | Đã cài trong .venv, kiểm tra tương thích 32 gói Python, render cảnh Orbit 2,4 giây gồm 144 khung 1920 × 1080 ở 60 fps. |
| [PptxGenJS](https://www.npmjs.com/package/pptxgenjs) | 4.0.1 | Xuất ba trang 16∶9. Đã kiểm tra CRC, XML, chữ và dữ liệu ảnh nhúng, mở bằng LibreOffice và xem bản PDF. |
| [Playwright](https://www.npmjs.com/package/playwright) | 1.66.1 | Chạy Chromium 156.0.8078.79 của Debian ở chế độ headless. Nạp Three.js và GSAP từ đĩa, kiểm tra cảnh và lưu ảnh chụp. |

## Phim chính

[MP4](out/Liz-AL.mp4) có độ phân giải 1920 × 1080, 60 khung/giây, dài 8,000 giây. Bộ mã hóa H.264 High, định dạng điểm ảnh yuv420p, hệ màu BT.709. FFmpeg giải mã trọn vẹn 480 khung. Cả 480 ảnh thu nhỏ để kiểm tra đều có giá trị băm khác nhau. Âm thanh AAC stereo 48 kHz dài 8 giây, mức đỉnh đo được −3,8 dBFS.

Khung hình dùng Remotion, Three.js, GSAP và phông cục bộ. Node.js tổng hợp nhạc, FFmpeg ghép nhạc vào MP4. Blender, Manim và Playwright có sản phẩm riêng, đồng thời cung cấp hình cho bài trình chiếu.

## Khả năng cài lại và giới hạn

- Đã thử `npm run setup` rồi `npm test` trong thư mục sạch. Cả hai thành công. Đã render phim chính trong thư mục dự án và kiểm tra bằng `npm run verify`.
- Không có công cụ nào trong danh sách bị môi trường chặn hoàn toàn. Trình duyệt cần quyền tạo socket và chạy tiến trình con. Trong sandbox hạn chế của workspace, đã phải chạy Chromium ngoài lớp hạn chế đó.
- Bản Blender Debian ở đây thiếu Open Image Denoise. Mẫu dùng bộ lọc song phương với dữ liệu pháp tuyến. Đã thử CPU, chưa xác nhận tăng tốc GPU phần cứng.
- Máy thiếu tệp phát triển Cairo và Pango. Script Manim dùng tệp từ kho Debian đã xác minh trong thư mục riêng. Đã kiểm thử cảnh không dùng LaTeX.
- Chỉ xác nhận tổ hợp phiên bản và hệ điều hành nêu trên. Các bước cài lại và lệnh sử dụng nằm trong [README](README.md).

## Vision

**5/5 công cụ bổ sung đạt bài thử trên CPU.** Đã chạy `npm run vision:setup` và `npm run vision` trên Debian 13 x86-64, Python 3.12.14. uv kiểm tra thành công 33 gói của Vision và 32 gói của Manim trong hai môi trường riêng.

| Công cụ và nguồn | Phiên bản | Bài thử và kết quả |
| --- | --- | --- |
| [OpenCV Contrib](https://pypi.org/project/opencv-contrib-python/) | 5.1.0.95 | Tìm 24 điểm đặc trưng trên bản đồ biên, giải mã đủ 120 khung hình của video. |
| [MediaPipe](https://pypi.org/project/mediapipe/) | 1.5.0 | Đọc PNG bằng Image, kiểm tra dữ liệu RGB trùng với Pillow và vẽ các điểm OpenCV cung cấp. |
| [PyTorch CPU](https://download.pytorch.org/whl/cpu/torch/) | 2.16.0+cpu | Tính hai thành phần gradient bằng tích chập 3 × 3 trên ảnh Blender. |
| [ONNX Runtime](https://pypi.org/project/onnxruntime/) | 1.32.0 | Chạy bộ lọc 371 byte tạo bằng ONNX 1.24.0. Sai số tuyệt đối lớn nhất so với PyTorch là 9,54 × 10⁻⁷, dưới giới hạn 10⁻⁵. |
| [Pillow](https://pypi.org/project/pillow/) | 13.0.0 | Chuyển ảnh Blender thành RGB 960 × 540, ghi và đọc lại ảnh đánh dấu, khớp từng giá trị pixel. |

[Video Vision](out/vision/vision.mp4) dùng cấu hình nhẹ, H.264, 960 × 540, 30 fps, 4 giây, không âm thanh. FFmpeg trích [khung 30](out/vision/preview.png). Sai số tuyệt đối trung bình của vùng ảnh so với nguồn tại khung 0, 60 và 119 lần lượt là 2,744, 3,847 và 2,763 trên thang 255, dưới ngưỡng 10.

Đã chạy lại `npm test` và `npm run verify` trên bản sao có mã tích hợp để tránh ghi đè sản phẩm gốc. Remotion xuất ảnh, Blender và Manim render thành công, Playwright chạy cảnh Three.js và GSAP, PptxGenJS tạo đủ ba trang, bộ kỹ năng khớp tệp khóa. FFmpeg kiểm tra lại phim gốc có sẵn, đủ 480 khung hình khác nhau ở 1080p60.

Giới hạn đã gặp là thiếu libGLESv2 khi MediaPipe mở ảnh. Đã khắc phục bằng libgles2 từ kho Debian đã kiểm tra chữ ký và SHA-256. Chỉ thử xử lý ảnh, vẽ điểm và suy luận bộ lọc cố định trên CPU. Chưa thử nhận diện khuôn mặt, tư thế, mô hình học sâu hay GPU. Không tải trọng số học sẵn.
