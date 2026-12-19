# Liz-AL

Bộ công cụ dựng video, làm đồ họa 3D, mô phỏng toán học và tạo bài trình chiếu. Các ví dụ chạy trên máy cục bộ, không cần khóa API hay dịch vụ trả phí.

## Xem ngay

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
