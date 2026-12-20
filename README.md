# Liz-AL

[Chọn một trong năm nhóm chính](docs/GROUPS.md) · Học tập tập trung vào Toán, Ngữ văn, Sinh học và Giáo dục kinh tế và pháp luật.

[ChatGPT bắt đầu ở đây](docs/CHATGPT.md) · [Kiểm kê](INVENTORY.md) · [Skill](skills/README.md) · [Mã công cụ](tools/README.md) · [Chuyên đề](docs/README.md) · [Kiểm thử](tests/README.md) · [Điều phối AI](AGENTS.md)

Bộ công cụ dựng video, làm đồ họa 3D, mô phỏng toán học và tạo bài trình chiếu. Các ví dụ chạy trên máy cục bộ, không cần khóa API hay dịch vụ trả phí.

## Toán học · Math Verification

[Hướng dẫn dùng](mathkit/README.md) · [Mười bài tự luyện](mathkit/LESSON.md) · [Kết quả kiểm thử](mathkit/REPORT.md) · [Skill cho Codex](.agents/skills/math-verification/SKILL.md)

Giải và kiểm chứng toán lớp 6–12 bằng Python cục bộ. Có hướng dẫn Olympic, hồ sơ chương trình và cấu trúc thi theo năm. Cài riêng bằng `npm run math:setup`, chạy `npm run math:test`. Xem [đường tròn ngoại tiếp](out/math/circumcircle.png) và [đồ thị có điểm loại](out/math/function.png).

## Phim ngắn · Sau cơn mưa

[Phim hoạt hình 20 giây](out/rain/sau-con-mua.mp4) · [Năm cảnh và cách dựng lại](studio/rain/README.md)

[![Sau cơn mưa · 비가 그친 뒤](out/rain/poster.jpg)](out/rain/sau-con-mua.mp4)

Hai người bạn đi dưới một chiếc ô trong suốt. Khi giọt nước cuối cùng rơi xuống, cô ngẩng đầu nói “Mưa tạnh rồi mà.” Chạy `npm run rain` để dựng bản Full HD 24 fps có phụ đề Hàn–Việt, nhạc piano và tiếng phố.

## Studio · Chuyến tàu cuối

[Phim mẫu 10 giây](out/studio/last-train.mp4) · [Phân cảnh Việt–Hàn PDF](out/studio/print/shots.pdf) · [Word](out/studio/print/shots.docx) · [Hướng dẫn Studio](studio/README.md) · [Kết quả thử 26 công cụ bổ sung](REPORT.md#studio)

[![Chuyến tàu cuối · 막차](out/studio/title.jpg)](out/studio/last-train.mp4)

Liz-AL gồm 9 công cụ gốc, 5 công cụ Vision và 26 công cụ Studio. Mỗi phần có thể cài riêng. Lệnh `npm run setup` chỉ chuẩn bị bộ gốc. Để làm phim mẫu sau khi chuẩn bị các [gói hệ thống](studio/README.md), chạy `npm run studio:setup` rồi `npm run studio:film`. Khi cần đủ các nhóm AI, tiếng nói, đồ họa và web, dùng `npm run studio:setup -- full` rồi `npm run studio:test`.

Khám phá [bảng phân cảnh tương tác](studio/web/README.md) hoặc xem ảnh [máy tính](out/studio/storyboard.png) và [điện thoại](out/studio/storyboard-mobile.png).

### Tám hướng dẫn sáng tạo

| Công đoạn | Kỹ năng |
| --- | --- |
| Ý tưởng và nhịp kể | [Biên kịch](.agents/skills/screenwriting/SKILL.md) · [Kể chuyện bằng hình ảnh](.agents/skills/visual-storytelling/SKILL.md) |
| Dàn cảnh | [Quay phim phong cách Hàn](.agents/skills/korean-cinematography/SKILL.md) · [Chỉ đạo mỹ thuật](.agents/skills/art-direction/SKILL.md) |
| Dựng hình | [Chuyển động](.agents/skills/motion-design/SKILL.md) · [Chỉnh màu](.agents/skills/color-grading/SKILL.md) |
| Hoàn thiện | [Thiết kế âm thanh](.agents/skills/sound-design/SKILL.md) · [Kiểm soát chất lượng](.agents/skills/quality-control/SKILL.md) |

## Sản phẩm gốc

- [Phim chính](out/Liz-AL.mp4) dài 8 giây, gồm bốn phần với nhạc tổng hợp stereo. Mỗi phần kéo dài hai giây.
- [Phim Manim](out/manim/videos/manim_scene/1080p60/Orbit.mp4) mô phỏng một điểm vẽ nút ba lá.
- [Ba trang trình chiếu](out/Liz-AL.pptx) dùng hình từ [Manim](out/manim.png), [Three.js](out/webgl.png) và [Blender](out/blender.png). Bạn có thể sửa chữ trực tiếp trong PowerPoint.
- [Báo cáo kiểm thử](REPORT.md) ghi phiên bản, nguồn, kết quả và giới hạn.

Các sản phẩm mẫu nằm trong thư mục out/. Mã nguồn dùng các tệp khóa để cài lại thư viện và bộ kỹ năng. ZIP không chứa node_modules, .venv hoặc phần mềm hệ thống.

## Cài trên Linux

Đã thử với Debian 13 x86-64 và Bash. Cần Node.js 22 trở lên (đã dùng 24), npm, Git, [uv](https://docs.astral.sh/uv/getting-started/installation/), trình biên dịch C/C++, pkg-config, FFmpeg kèm FFprobe và Blender. uv có thể cài Python 3.12 khi thiếu. Dùng phông DejaVu Sans cho Manim. Ví dụ không cần LaTeX.

Trên Debian 13 có quyền quản trị, cài các gói hệ thống còn thiếu từ kho Debian. Kiểm tra phiên bản Node riêng nếu dùng bản phân phối cũ.

```bash
sudo apt-get update
sudo apt-get install --no-remove git build-essential pkg-config libcairo2-dev libpango1.0-dev ffmpeg blender chromium fonts-dejavu-core
```

Trong thư mục đã giải nén, chạy lần lượt các lệnh sau.

```bash
npm run setup
npm test
npm run render
```

- `setup` cài lại gói npm từ package-lock.json, khôi phục kỹ năng cho Codex từ skills-lock.json, tạo .venv và cài các gói Python từ requirements-manim.txt. Lần cài cần mạng. Nếu chưa có Chromium hệ thống, script dùng bộ cài Chromium của Playwright.
- `test` kiểm tra cấu hình và kỹ năng, render một khung Remotion, chạy Playwright, Three.js, GSAP, Blender và Manim, rồi tạo và kiểm tra PPTX.
- `render` xuất phim chính bằng Remotion, tổng hợp nhạc, ghép bằng FFmpeg và kiểm tra bằng FFprobe cùng bộ giải mã. Phim mới ghi đè out/Liz-AL.mp4. Hãy lưu bản cần giữ trước khi chạy.
- `npm run all` gộp hai bước kiểm thử và render. `npm run verify` chỉ kiểm tra phim đã có.

Nếu chỉ dựng phim chính, cần Node, FFmpeg, FFprobe và Chromium. Chạy `npm ci` rồi `npm run render`. Khi chưa có trình duyệt, chạy `npx playwright install chromium` sau khi cài gói npm. Không cần khởi động máy chủ bên ngoài.

## Tùy chỉnh

Sửa [video.json](video.json) để đổi tiêu đề ngắn, danh sách chương, màu, thời lượng, kích thước và tốc độ khung hình. Mỗi chương ứng với một màu dạng #RRGGBB. Chọn số giây nguyên dương và kích thước chẵn. Bố cục gốc dùng tỉ lệ 16∶9. Kiểm tra lại độ dài chữ khi thay tiêu đề.

| Lệnh | Công dụng |
| --- | --- |
| `npm run studio` | Mở máy chủ Remotion Studio để xem hình. Âm thanh được ghép ở bước xuất phim. |
| `npm run still` | Xuất ảnh bìa ở khung 30 với cấu hình mặc định. |
| `npm run browser` | Dùng Playwright và WebGL 2 kiểm tra chuyển động, xuất out/webgl.png. |
| `npm run blender` | Render ảnh 960 × 540 bằng Cycles trên CPU. |
| `npm run manim` | Render cảnh Orbit 1080p60 và trích ảnh cho slide. |
| `npm run slides` | Tạo lại PPTX từ ba ảnh trong out/. |
| `npm run assets` | Chạy lần lượt bốn lệnh tạo ảnh, phim Manim và PPTX. |

Đặt `CHROME_PATH` bằng đường dẫn tệp thực thi Chromium nếu dùng vị trí khác. Đặt `RENDER_JOBS=1 npm run render` khi thiếu bộ nhớ. Mặc định có hai tiến trình render đồng thời. Cấu hình codec nằm trong [remotion.config.ts](remotion.config.ts).

- [src/Orbit.jsx](src/Orbit.jsx) điều khiển bố cục và nhịp chữ. [src/sculpture.js](src/sculpture.js) tính hình học bằng Three.js, dùng hàm nội suy GSAP theo từng khung rồi vẽ lên Canvas 2D. Sửa mã để thay đổi các đường cong được tạo theo công thức.
- [scripts/sound.mjs](scripts/sound.mjs) tạo nhạc theo số chương. out/silent.mp4 và out/score.pcm là tệp trung gian.
- [scripts/manim_scene.py](scripts/manim_scene.py), [scripts/blender_scene.py](scripts/blender_scene.py) và [scripts/slides.mjs](scripts/slides.mjs) là các mẫu độc lập. Chạy từ thư mục gốc dự án.

Nếu không có quyền quản trị trên Debian 13 amd64 nhưng đã có thư viện chạy Cairo và Pango, [setup-manim.sh](scripts/setup-manim.sh) có thể lấy tệp phát triển vào .cache để biên dịch. Cần curl, sqv, bộ khóa Debian, xz, dpkg-deb và sha256sum. Script xác thực chữ ký danh mục Debian và đối chiếu SHA-256 trước khi giải nén. Trên hệ khác, cài gói phát triển Cairo và Pango của hệ trước khi chạy setup.

## Giấy phép

Không có API trả phí trong quy trình này. Trước khi dùng cho tổ chức, xem [điều kiện cấp phép Remotion](https://www.remotion.dev/docs/license) và giấy phép của các thư viện liên quan. Việc chạy cục bộ không thay đổi điều kiện cấp phép.

## Xử lý ảnh với Vision

[Xem video quét đường biên](out/vision/vision.mp4) · [Xem ảnh so sánh](out/vision/preview.png)

Đây là phần mở rộng tùy chọn cho Linux x86-64, Python 3.12. Chạy từ thư mục gốc sau khi cài dự án bằng `npm run setup`. Nếu chỉ dùng Vision, cài Node, uv, Blender, Chromium, FFmpeg và FFprobe như trên rồi chạy `npm ci`. Không cần cài Manim riêng cho Vision.

```bash
npm run vision:setup
npm run vision
```

Lệnh đầu dùng uv để khôi phục 33 gói trong `vision/.venv` từ [tệp khóa](vision/uv.lock). Môi trường này chiếm khoảng 1,5 GiB trên máy thử, chưa tính bộ nhớ đệm. PyTorch lấy từ kho CPU chính thức. Các gói còn lại dùng PyPI. MediaPipe đã yêu cầu OpenCV Contrib, tránh cài thêm gói khác cùng cung cấp `cv2`.

MediaPipe cần thư viện hệ thống libGLESv2 ngay cả khi dùng CPU. Nếu thiếu, cài gói `libgles2` từ Debian. Trên Debian 13 amd64 có sẵn libGLdispatch, script có thể tự lấy gói đã xác minh vào `.cache/vision` bằng các công cụ kiểm tra chữ ký Debian nêu ở phần Manim. Các hệ khác cần chuẩn bị thư viện hệ thống tương ứng.

Lệnh thứ hai tạo lại các tệp trong `out/vision/`. Sao lưu trước nếu đã chỉnh sửa sản phẩm mẫu. Các bước chính gồm

1. Blender Cycles render nút ba lá. [analyze.py](vision/analyze.py) dùng Pillow chuẩn hóa ảnh RGB, MediaPipe đọc lại để kiểm tra dữ liệu.
2. PyTorch tính đạo hàm Sobel theo hai trục. ONNX Runtime chạy cùng bộ lọc tạo tại chỗ trên CPU. Mã kiểm tra sẽ dừng nếu sai số tuyệt đối vượt 0,00001.
3. OpenCV chọn tối đa 24 điểm đặc trưng. MediaPipe vẽ dấu theo tọa độ chuẩn hóa. Hai ảnh đầu vào Remotion nằm trong `out/vision/assets/`.
4. [Remotion](src/Vision.jsx) tạo hiệu ứng quét qua lại trong 4 giây. FFprobe kiểm tra luồng, FFmpeg trích ảnh xem trước, OpenCV giải mã và đối chiếu khung hình.

Dùng `npm run vision:assets` để tạo lại ảnh và bộ lọc, hoặc `npm run vision:verify` để kiểm tra MP4 với hai ảnh nguồn. Khi chỉnh sửa tích hợp, chạy thêm `npm test` và `npm run verify` cho phần gốc. Bài thử Vision không dùng mô hình huấn luyện sẵn, CUDA hay API trả phí. Các lệnh của dự án gốc vẫn hoạt động khi chưa cài Vision.
