# Xuất ảnh bằng Krita

Chạy từ thư mục gốc Liz-AL trên Linux có Bash, Python 3, FFmpeg và xauth. Cần cho phép tạo socket Unix cục bộ để Xvfb mở màn hình ảo riêng. Xvfb mặc định tắt lắng nghe TCP.

```bash
bash studio/krita/setup.sh
bash studio/krita/test.sh
```

`test.sh` đọc `out/blender.png` có sẵn. Nếu thiếu, chạy `npm run blender`. Krita lưu ảnh thành tài liệu `out/studio/krita.kra`, mở lại và xuất `out/studio/krita.png`. Bài thử kiểm tra CRC, định dạng và lớp trong tệp KRA rồi dùng FFmpeg để đối chiếu từng giá trị RGB. Kiểm thử dùng ảnh Blender 960 × 540, 8 bit. Chưa kiểm thử biên tập tương tác hay bảo toàn kênh alpha.

Nếu hệ thống đã có Krita và xvfb-run, script dùng bản hệ thống. Trên máy Cloud Debian 13 amd64 có sẵn Qt 5.15, X11, xserver-common, MLT và các thư viện đồ họa, script có thể bổ sung [Krita 5.2.9](https://packages.debian.org/trixie/krita), Xvfb và phụ thuộc vào `.cache/krita/` bằng curl, sha256sum và dpkg-deb. Dung lượng sau khi chạy thử khoảng 281 MiB, tính cả hồ sơ riêng. Script không sửa cơ sở dữ liệu gói hệ thống.

[Danh sách SHA-256](debian.sha256) được lấy từ chỉ mục Debian trixie main/amd64 đã xác minh chữ ký InRelease bằng sqv và khóa Debian. Nếu Debian đã thay gói hoặc thiếu thư viện nền, cài Krita và Xvfb từ kho chính thức của bản phân phối. Giữ nguyên bước xác minh SHA-256.

Krita 5.2.9 trên máy thử báo `some tiles have leaked` (137 ô ảnh) lúc thoát từng tiến trình xuất. Hai lần chạy thử đều kết thúc thành công với ảnh RGB khớp hoàn toàn. Chưa đánh giá mức dùng bộ nhớ trong phiên dài.
