# Mã nguồn và điều kiện chạy

Dùng Linux x86-64, Bash, Node 22.13 trở lên, Python 3.12 và uv. Xem [điều kiện hệ thống](../README.md#cài-trên-linux) và [phiên bản](../INVENTORY.md). Chạy từ gốc. Chỉ cài nhóm cần dùng. Render lại có thể thay tệp mẫu, nên dùng checkout riêng.

| Tác vụ | Mã gốc | Cài và chạy ví dụ |
|---|---|---|
| Video, WebGL, Blender, Manim, âm thanh và slide | [src](../src) và [scripts](../scripts) | Cần Chromium và FFmpeg. Xem [README](../README.md) trước khi chạy npm run setup, npm run assets rồi npm run render |
| Thị giác máy tính | [vision](../vision) và [Vision.jsx](../src/Vision.jsx) | npm run vision:setup rồi npm run vision trên CPU |
| AI, âm thanh, hình ảnh, 3D, xuất bản | [studio](../studio) và [hướng dẫn](../studio/README.md) | npm run studio:setup rồi npm run studio:film. Nhóm bổ sung dùng tùy chọn -- full |
| Hoạt hình Sau cơn mưa | [Hình, nhạc và phụ đề](../studio/rain/README.md) | npm run rain dựng phim 20 giây bằng Chromium và FFmpeg |
| Bảng phân cảnh web | [studio/web](../studio/web) | npm --prefix studio/web ci rồi npm --prefix studio/web run unit |
| Toán và đọc đề | [lizmath](../mathkit/lizmath) và [ví dụ](../mathkit/README.md) | npm run math:setup rồi npm run math -- practice probability 2 --answer |
| Kiểm tra cập nhật | [updates.py](../scripts/updates.py) | npm run math:check chỉ kiểm tra math-verification. Git, curl và HTTPS cần thiết |
| Kiểm kê | [inventory.py](inventory.py) | Python 3.11 trở lên. Sau khi cài skill Remotion, chạy python3 tools/inventory.py để dựng lại ba mục lục. Thêm --check để chỉ đối chiếu |

Dùng tệp khóa gốc ở từng thư mục. Không cài chung môi trường Manim, Vision, Studio và Toán. Cài lại Remotion theo skills-lock.json với npm run setup. Kho lưu mã và thông tin cài đặt, không phân phối bộ cài, trọng số hoặc bản sao thư viện bên thứ ba.
