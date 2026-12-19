# Seoul qua ô cửa

Bảng phân cảnh minh họa một chuyến tàu qua sông Hàn, từ hoàng hôn tới đêm. Chọn một trong ba cảnh, chỉnh thời lượng 1–20 giây và thử 24, 30 hoặc 60 fps. Khoảng khung hình bắt đầu từ 0 và bao gồm cả hai đầu. Thay đổi chỉ có hiệu lực trong phiên xem. Chỉnh trực tiếp `app/scenes.mjs` để lưu thông số mặc định hoặc thay nội dung.

## Chạy thử

Thực hiện từ thư mục gốc Liz-AL sau khi cài gói npm của dự án chính cho phông chữ và Playwright. Cần Node.js 22.13 trở lên và Chromium tương thích. Có thể đặt `CHROME_PATH` như tài liệu dự án chính.

```bash
npm --prefix studio/web ci --no-audit --no-fund
npm --prefix studio/web test
npm --prefix studio/web start
```

Mở http://127.0.0.1:3000 trên máy chạy lệnh. Dừng bằng Ctrl+C. Nếu cổng đang dùng, đặt `PORT=3100` trước lệnh cuối và đổi cổng tương ứng trên trình duyệt.

## Kiểm tra

- [Vitest](https://www.npmjs.com/package/vitest) chạy 5 bài thử cho khoảng khung hình liên tục, thay đổi thời lượng và dữ liệu không hợp lệ. Có thể chạy riêng bằng `npm --prefix studio/web run unit`.
- [Next.js](https://www.npmjs.com/package/next) dựng trang bằng một worker. [Tailwind CSS](https://www.npmjs.com/package/tailwindcss) quét riêng mã giao diện ở `app/`. Phông chữ và minh họa SVG nằm trên máy.
- Playwright khởi động máy chủ tạm trên cổng loopback, kiểm tra CSS, thao tác với ba cảnh và thay đổi thời lượng, tốc độ khung hình. Bài thử chặn yêu cầu tài nguyên bên ngoài và tạo `out/studio/storyboard.png` cùng `out/studio/storyboard-mobile.png` ở thư mục gốc dự án.
