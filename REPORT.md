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

## Studio

**Cả 26 công cụ bổ sung đã chạy qua các bài thử dưới đây.** Tổng cộng có 40 công cụ tính theo danh sách của dự án. Các bộ hướng dẫn chuyên môn được tính riêng. Kết quả chỉ áp dụng cho Debian 13 x86-64, CPU, Python 3.12.14, Node 24.22.3. Không có trọng số huấn luyện sẵn, không gọi API trả phí.

### Hình ảnh và sản xuất

| Công cụ | Phiên bản | Công việc đã kiểm tra |
| --- | --- | --- |
| MoviePy | 2.2.1 | Cắt đoạn 1 giây từ clip hai màu, thu nhỏ và đối chiếu pixel ở hai phía điểm cắt. |
| PySceneDetect | 0.7.4 | Phát hiện khung cắt 24 của clip thử. Tìm đúng giây 3 và 6 trên MP4 cuối. |
| OpenColorIO | 2.6.0 | Dùng CDL điều chỉnh màu ảnh từ Blender, kiểm tra giá trị hữu hạn và thay đổi đo được rồi dùng ảnh trong phim. |
| Inkscape | 1.4 | Xuất hình SVG gốc thành PDF vector và nhúng vào tài liệu XeLaTeX. |
| Krita | 5.2.9 | Đổi PNG Blender → KRA → PNG. Kiểm tra lớp, CRC và từng giá trị RGB khớp nguồn. |
| CairoSVG | 2.9.1 | Kết xuất hình SVG thành PNG 1500 × 560 cho bản Word. |
| Open3D CPU | 0.20.0 | Đọc lưới PLY, kiểm tra kín, thể tích và giảm mật độ đám mây 4.096 điểm. |
| Trimesh | 5.2.5 | Tạo đồng xu từ mặt cắt xoay, kiểm tra thể tích, đặc trưng Euler và xuất STL. |
| PyVista | 0.49.3 | Cắt xuyên lưới, kiểm tra hai đường bao và thể tích. Xuất PLY 2.048 mặt để nhập vào Blender. |

### Âm thanh, phụ đề và AI

| Công cụ | Phiên bản | Công việc đã kiểm tra |
| --- | --- | --- |
| Librosa | 1.0.1 | Đo RMS theo thời gian, kiểm tra nhạc nhỏ dần ở hai đầu. |
| SoundFile | 0.14.0 | Ghi và đọc lại WAV 24 bit, hai kênh, 480.000 mẫu mỗi kênh. |
| SciPy | 1.18.1 | Lọc nhiễu bằng Butterworth để tạo tiếng mưa và tiếng đường ray trong nhạc phim. |
| pysubs2 | 1.9.1 | Xuất SRT tiếng Việt, đối chiếu lời và thời gian sau khi trích từ MP4. |
| Transformers | 5.27.1 | Mã hóa câu Việt–Hàn qua BERT 2.496 tham số khởi tạo ngẫu nhiên. Kiểm tra kích thước tensor. |
| Diffusers | 0.43.0 | Thêm nhiễu đã biết vào ma trận 64 × 64 rồi kiểm tra DDIM khôi phục với sai số tối đa 0,000001. |
| Accelerate | 1.16.0 | Đưa BERT thu nhỏ lên CPU và kiểm tra gradient của lớp nhúng sau lan truyền ngược. |
| OpenAI Whisper | 20250625 | Tính phổ log-Mel kích thước 80 × 100 từ âm chuông 1 giây, mã hóa và giải mã tựa phim Việt–Hàn bằng tokenizer. |
| Piper | 1.9.2 | Chuyển một câu tiếng Việt thành âm vị bằng phần xử lý văn bản của Piper và eSpeak NG. |

Chưa thử nhận giọng nói, tổng hợp giọng đọc, sinh ảnh, chất lượng hiểu ngôn ngữ hay tăng tốc GPU. DDIM được kiểm tra bằng nhiễu đã biết. BERT chưa học ngữ nghĩa. Các phép thử này không huấn luyện lại trợ lý.

### Web, tài liệu và kiểm thử

| Công cụ | Phiên bản | Công việc đã kiểm tra |
| --- | --- | --- |
| Next.js | 16.5.3 | Dựng bản production của bảng phân cảnh, phục vụ trên loopback, thao tác bằng Playwright. |
| Tailwind CSS | 4.3.5 | Kiểm tra CSS sau biên dịch và bố cục ở chiều rộng 1.240 và 375 px. |
| FastAPI | 0.168.3 | Dùng TestClient gọi /timing, kiểm tra 10 giây × 24 fps và lỗi HTTP 422 khi fps bằng 0. |
| Pandoc | 3.1.11.1 | Chuyển bản phân cảnh Markdown thành DOCX có minh họa. |
| LaTeX | XeLaTeX, TeX Live 2025 | Xuất một trang A4, trích văn bản kiểm tra chữ Hàn, kiểm tra nhật ký tràn dòng và thiếu ký tự. |
| python-docx | 1.2.0 | Đặt kiểu chữ, màu, khổ giấy, kích thước ảnh, mở lại kiểm tra tiêu đề và ảnh nhúng. |
| Pytest | 9.2.0 | 11 bài thử đạt, gồm 2 hình học và in ấn, 5 đa phương tiện và API, 4 AI và tiếng nói. |
| Vitest | 5.1.2 | 5 bài thử đạt cho mốc khung, thay đổi thời lượng và đầu vào không hợp lệ. |

### Kiểm tra tích hợp

- Đã chạy `npm run studio:setup -- full` và `npm run studio:test`. uv kiểm tra 156 gói tương thích. Playwright kiểm tra ba cảnh, thay đổi thời lượng, fps, hiển thị dọc và ngang, không nạp tài nguyên bên ngoài.
- [Chuyến tàu cuối](out/studio/last-train.mp4) dài 10 giây. Đã giải mã 240 khung hình khác nhau ở 1280 × 536, 24 fps, H.264. Hai phụ đề Việt khớp cả nội dung và mốc thời gian. Âm thanh AAC stereo 48 kHz đo được −15,1 LUFS, đỉnh thực −2,7 dBTP. Đã xem các khung đại diện, chưa đánh giá bản phối bằng tai.
- Đã chạy lại `npm test`, `npm run verify` và `npm run vision` trên bản sao dùng chung các môi trường cũ. Bộ gốc xuất ảnh, tạo PPTX, kiểm tra lại phim 1080p60 đã có. Vision đã render lại đủ 120 khung, đánh dấu 24 điểm và kiểm tra chênh lệch PyTorch với ONNX Runtime dưới 0,00001.
- Đã đọc lại phần khai báo YAML của 8 kỹ năng mới. `npm run check` kiểm tra tên thư mục, tên kỹ năng, mô tả, tiêu đề và cặp dấu mở đóng khối mã. Kỹ năng là tài liệu hướng dẫn, không phải gói mô hình.

### Cảnh báo còn lại

Krita báo 137 ô ảnh còn trong bộ nhớ lúc thoát mỗi lệnh xuất. Inkscape cảnh báo khởi tạo đối tượng Pango và GTK khi chạy không giao diện. MoviePy dùng thao tác gán shape bị NumPy 2.5 đánh dấu sẽ ngừng hỗ trợ. Các tệp đầu ra và bài thử nêu trên đều đạt. Chưa kiểm tra phiên làm việc đồ họa kéo dài hay bản NumPy tương lai. Môi trường hạn chế socket cần cấp quyền phù hợp để chạy FastAPI TestClient, Xvfb và Chromium.

Nguồn chính thức và phiên bản được ghi trong [tệp khóa Python](studio/uv.lock), [tệp khóa npm](studio/web/package-lock.json) và [danh sách Krita từ kho Debian](studio/krita/debian.sha256). Inkscape, Pandoc và XeLaTeX dùng gói Debian đã có sẵn. Xem [cách cài từng nhóm](studio/README.md).
