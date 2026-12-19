# Liz-AL Studio · Chuyến tàu cuối

[Xem phim](../out/studio/last-train.mp4) · [Phụ đề Việt](../out/studio/last-train.vi.srt) · [Phân cảnh PDF](../out/studio/print/shots.pdf) · [Word](../out/studio/print/shots.docx) · [Bảng tương tác](web/README.md)

Phim ngắn 10 giây kể chuyện bằng ba hình ảnh. Tàu đi qua cầu, máy tiến gần tấm vé cũ rồi trở về cây cầu đã vắng. Đồng xu, tấm vé và hãng tàu là đạo cụ hư cấu. Nhạc và tiếng mưa được tổng hợp tại chỗ. Lời nhắn xuất hiện dưới dạng phụ đề có thể bật tắt.

![Khung tiêu đề phim](../out/studio/title.jpg)

## Cài và chạy

Chạy từ thư mục gốc Liz-AL. Đã thử trên Debian 13 amd64 với Bash, Node.js 24, npm 11, Python 3.12 và uv 0.13.9. Node.js tối thiểu cho phần web là 22.13. Cần RAM và dung lượng đĩa cho các gói gốc, môi trường ảo và bộ nhớ đệm. Nếu chỉ xem sản phẩm mẫu thì mở các liên kết phía trên.

1. Chuẩn bị [môi trường gốc](../README.md). Dùng `npm ci` nếu đã có Blender, FFmpeg, FFprobe và Chromium. Để kiểm thử cả Manim và Remotion Agent Skills, dùng `npm run setup`. Cài Vision độc lập bằng `npm run vision:setup`.
2. Để dựng phim và xuất tài liệu, chuẩn bị Inkscape, Pandoc, XeLaTeX với fontspec, graphicx, geometry, xcolor, pdftotext, fontconfig và phông Noto CJK. Trên Debian có thể dùng các gói inkscape, pandoc, texlive-xetex, poppler-utils, fontconfig, fonts-noto-cjk và fonts-dejavu-core.
3. Chọn một trong hai cách chạy dưới đây. Lần đầu cần mạng để tải thư viện. Mọi lệnh tạo lại sản phẩm trong `out/studio/` có thể ghi đè bản thử trước, nên sao lưu bản đã chỉnh tay.

### Chỉ làm phim và tài liệu

```bash
npm run studio:setup
npm run studio:film
```

Mặc định chỉ cài nhóm media và geometry. Các gói AI, giọng nói, Krita và web có thể để dành đến khi cần. Lệnh setup giữ các nhóm đã cài trước đó.

### Cài đủ và kiểm tra cả 26 công cụ bổ sung

Cần thêm xauth, Xvfb và Krita. Trên máy Cloud Debian 13 thử nghiệm, [trình cài Krita cục bộ](krita/README.md) có thể bổ sung các gói thiếu dựa trên danh sách SHA-256 đã ghim. Cần cho phép tạo socket cho FastAPI TestClient, Chromium, Xvfb và máy chủ nội bộ của bài thử web.

```bash
npm run studio:setup -- full
npm run studio:test
```

Lệnh thứ hai dựng cả phim và tài liệu rồi kiểm tra AI, xử lý tiếng nói, chuyển đổi Krita, Vitest, bản dựng Next.js và giao diện bằng Playwright. Muốn kiểm tra cả 14 công cụ trước đó, chạy thêm `npm test`, `npm run verify` và `npm run vision` sau bước cài đặt tương ứng. Không cần tải mô hình.

### Chạy từng phần

| Công việc | Lệnh |
| --- | --- |
| Chỉ kiểm tra tệp MP4 đã xuất | `npm run studio:verify` |
| Bản in, SVG và Word | `bash studio/python.sh -m pytest -q studio/test_print.py` |
| Mô hình đồng xu | `bash studio/python.sh -m pytest -q studio/test_geometry.py` |
| Kiểm tra mô hình thu nhỏ, khuếch tán và âm vị | `bash studio/python.sh -m pytest -q studio/test_ai.py studio/test_speech.py` |
| Chuyển đổi PNG sang KRA và ngược lại | `bash studio/krita/test.sh` |
| Bảng phân cảnh tương tác | `npm --prefix studio/web test` rồi `npm --prefix studio/web start` |

Dùng `uv sync --project studio --locked --inexact --extra media` nếu chỉ cần nhóm media. Đổi media thành geometry, ai hoặc speech cho các nhóm khác. Môi trường riêng nằm ở `studio/.venv`. Không trộn với `.venv` của Manim hoặc `vision/.venv`. PySceneDetect sử dụng opencv-python trong Studio, còn Vision dùng opencv-contrib-python. Hai gói cung cấp cùng mô-đun cv2. MoviePy và Manim cũng sử dụng các bản Pillow khác nhau.

Bản toàn bộ tốn thêm khoảng 3,1 GiB cho Python trên máy đã có Vision và dùng chung tệp qua uv, 417 MiB cho phần web và khoảng 281 MiB cho Krita cục bộ. Dung lượng có thể tăng nếu hệ thống sao chép thay vì liên kết cứng. Riêng phụ thuộc Triton của OpenAI Whisper trên Linux x86-64 đã chiếm khoảng 996 MiB. Có thể bỏ nhóm speech khi không cần. Giới hạn một luồng cho các thư viện tính toán, một tiến trình render Remotion và hai luồng Blender. PyTorch lấy từ kho CPU chính thức. Không có CUDA hay dịch vụ AI trả phí trong quy trình thử.

## Thay nội dung

- [test_geometry.py](test_geometry.py) tạo mặt cắt đồng xu rồi kiểm tra thể tích và lỗ xuyên tâm. [ticket.py](ticket.py) vẽ bề mặt vé. [prop.py](prop.py) nhập lưới PLY vào Blender, dàn đèn và chụp cận cảnh.
- [test_media.py](test_media.py) tạo bản chỉnh màu từ ảnh Blender, ghi phụ đề và kiểm tra nhạc của [score.py](score.py). Chạy theo thứ tự trong [run.sh](run.sh) để có đủ tệp đầu vào.
- [LastTrain.jsx](LastTrain.jsx) vẽ chuyển động qua sông và tiêu đề. [render.sh](render.sh) ghép nhạc 48 kHz cùng phụ đề Việt bằng FFmpeg. [verify_film.py](verify_film.py) giải mã lại ba luồng. Khi đổi thời lượng, sửa đồng bộ mốc cắt, bản nhạc, phụ đề, bản in và các giá trị mong đợi trong bài thử.
- [test_print.py](test_print.py) xuất bản phân cảnh Việt–Hàn. Phần web là bài thực hành phân cảnh riêng, cho phép thay đổi thời lượng và fps. Không đồng bộ tự động sang phim.

Các ví dụ AI chạy ngoại tuyến với dữ liệu do mã tạo. Không có trọng số huấn luyện sẵn. Xem [báo cáo](../REPORT.md#studio) để biết giới hạn.
