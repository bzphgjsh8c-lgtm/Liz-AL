# Kiểm chứng Math Verification 1.0.0

Ngày 19/12/2026, Linux x86_64. [Hướng dẫn](README.md) · [Đề luyện](LESSON.md) · [Kết quả từng ca](evidence/cases.json) · [Báo cáo đối chiếu](evidence/check.json)

## Kết quả chạy cục bộ

| Nhóm | Đã chạy | Đạt | Sai | Bỏ qua |
|---|---:|---:|---:|---:|
| Đối chiếu đáp số | 85 | 85 | 0 | 0 |
| Kiểm tra bước lập luận, đẳng thức và điều kiện | 34 | 34 | 0 | 0 |
| Phát hiện lỗi hoặc từ chối dữ kiện không đủ | 104 | 104 | 0 | 0 |
| Hệ thống, tài liệu, hồ sơ và khôi phục | 27 | 27 | 0 | 0 |
| **Tổng** | **250** | **250** | **0** | **0** |

Trong 85 ca đáp số có **10/10 bài tự luyện** đã đối chiếu bằng mã. Đề thi được kiểm tra theo từng dạng câu. Số ca trên không thể dùng để ước lượng xác suất trả lời đúng cho đề mới hoặc mọi bài Olympic. Phần lập luận chỉ kiểm tra bước cụ thể và các phản ví dụ đã lập trình. Chưa có đánh giá mù của giáo viên, thử nghiệm với người học hay phép đo độ chính xác đầu cuối từ ảnh đến lời giải.

- Đo trong `bench.py` được 3,528 giây cả khâu thu thập, pytest báo 3,29 giây. Đỉnh RSS của tiến trình Python là 195,6 MiB, chưa gồm tiến trình con, thời gian cài hay truy cập mạng. Lệnh `npm run math:test` tạo kết quả mới ở `out/math/results.json`.
- Dùng `studio/.venv/bin/python mathkit/token_count.py` với bộ mã o200k_base kiểm tra SHA-256, đếm cục bộ **1.140 token** cho SKILL.md, từng hướng dẫn 834–2.386 token. Chỉ nạp phần cần thiết. Đây là kích thước văn bản theo bộ mã tham chiếu. Chưa đo token hội thoại thực, suy luận hoặc phí theo phiên. Nếu chưa có tiktoken và bảng mã, bỏ qua phép đo tùy chọn này.
- Đã kiểm tra thủ công hai ảnh minh họa. Đồ thị có điểm loại tại (1, −3) và tiệm cận đứng x = 2. Hình dựng có tâm (3, 1), bình phương bán kính bằng 10. Dữ liệu ví dụ không chứa bài làm cá nhân.

## Các lỗi đã phát hiện khi phát triển

- Trong đề luyện, lần đầu 8/10 đạt. Một phép so sánh SymPy khai triển thiếu một vế. Một đáp án tham chiếu lấy sai mẫu số của khoảng tứ phân vị. Khai triển cả hai vế và tính lại $105/4-90/7=375/28$ cho kết quả 13,39 phút. Đã chạy lại 10/10 đạt.
- Quá trình soát riêng phát hiện NumPy có thể bỏ phần ảo khi đổi sang số thực và phép thử nguyên hàm có thể chấp nhận hằng số ảo. Đã từ chối đầu vào hệ thực không phù hợp, trả về chưa xác minh với hằng số ảo và thêm ca hồi quy.
- Đã chuẩn hóa biểu thức logarithm trước khi đối chiếu và sửa khóa mẫu đúng/sai vì $-3+3=0$ đúng. Những lượt sửa không cộng dồn vào 250 ca của lượt cuối.

## Thư viện và mức tương thích

| Thành phần | Phiên bản đã chạy | Phạm vi đã thử |
|---|---|---|
| CPython, itertools | 3.12.14 | Liệt kê tổ hợp, tích Descartes, logic |
| SymPy | 1.14.0 | Đại số, tham số, giải tích và hình học chính xác |
| NumPy | 2.5.5 | Ma trận, lấy mẫu, kiểm tra sai số |
| SciPy | 1.18.1 | Phân phối siêu bội và đối chiếu tối ưu số |
| Matplotlib | 3.11.2 | Hai đồ thị PNG với backend Agg |
| mpmath | 1.3.0 | Tích phân và thay đổi độ chính xác |
| pytest | 9.2.0 | Chạy, phân loại và ghi từng ca |
| Pillow | 13.0.0 | Ảnh nhiều trang, hướng ảnh và kiểm tra độ nét |
| Poppler | 26.05.0 | Xem PDF từng trang bằng công cụ sẵn có |
| uv | 0.13.9 | Môi trường riêng và phiên bản khóa |

uv kiểm tra 18 gói đã cài trên Linux, không báo xung đột. Tệp khóa có 19 mục từ PyPI tính cả gói phụ thuộc theo nền tảng. Đã chạy `npm run check` kiểm tra cấu hình Remotion, mã băm skill Remotion, tám skill sáng tạo, metadata của math-verification và cây npm cấp đầu. CLI skills liệt kê tổng cộng 10 skill cho Codex. Chưa chạy lại toàn bộ quy trình dựng phim hoặc thử nền tảng khác.

## Cập nhật và giới hạn

- Tại lần diễn tập trước khi commit, 19/19 mục PyPI trả được dữ liệu, không có cảnh báo chưa rút hoặc bản bị thu hồi trong phản hồi. Không có bản ổn định khác trong khoảng phiên bản cho phép. Hai môi trường tạm dùng **cùng tệp khóa**, cùng đạt 250/250, lần lượt 7,263 và 6,186 giây, cùng đạt đỉnh 217,6 MiB. Chưa thử một đợt nâng phiên bản thật. Không suy ra đã loại trừ mọi lỗ hổng. Mã HEAD trong báo cáo mạng là commit nền trước khi thêm skill.
- Trong 15 địa chỉ theo dõi, 13 nguồn trên Cổng Chính phủ và máy chủ tệp đối chiếu được. Bộ GD&ĐT trả HTTP 503, CSDL pháp luật trả 403. Cần đọc lại nguồn gốc khi có quyền truy cập. Xem [căn cứ từng năm](../.agents/skills/math-verification/references/curriculum.md). Cấu trúc 2024 hệ 2006 và 2026 hệ 2018 đã đối chiếu. Hồ sơ 2025 hệ 2018 dựa trên công bố giữ ổn định định dạng và tài liệu 2026. Chưa xác minh hệ cũ 2025 hay những năm sau 2026. Một số mốc hiệu lực còn trống. Không tự chấm điểm xét tốt nghiệp.
- Hiện có hồ sơ theo chương trình, ngữ cảnh lớp và sách, đối chiếu văn bản và công cụ so sánh dữ liệu cấu trúc. Chưa lập bản đồ từng bài của mọi bộ sách, tự đọc luật mới hay bảo đảm phát hiện mọi thay đổi. Chỉ áp dụng thay đổi sau khi được duyệt.
- Ảnh và PDF cần đọc trực quan. Không có OCR toán tự động. Đánh giá mờ, thiếu trang hoặc đảo thứ tự phụ thuộc chất lượng và mốc so sánh. Đếm xác suất bằng liệt kê có giới hạn. Mô phỏng và đồ thị chỉ hỗ trợ kiểm tra. Hàm chứng nhận đủ nghiệm, tính cực trị và diện tích có giới hạn về đa thức, miền và hệ số. Xem từng chuyên đề.
- Đã kiểm tra sao lưu, phục hồi, chặn ghi đè và sai mã commit trên kho Git thử. Không tự thay thế cây mã đang dùng. Lịch hằng tuần được quản lý ngoài kho, không đi kèm tệp ZIP. Chưa có bằng chứng về một lượt chạy theo lịch trong tương lai.
- Không gọi API trả phí, không tải mô hình AI. Chi phí API dự kiến bằng 0. Lượt theo lịch có thể dùng hạn mức tác vụ hiện có, CPU, dung lượng và mạng. Không tự đăng ký dịch vụ hay mua thêm hạn mức.
