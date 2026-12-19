# Chọn chương trình và đề thi môn Toán

## Trước khi giải

1. Tách **năm thi** khỏi **năm học**. Ghi lớp, chương trình, sách, tập, lần in và số trang nếu biết. Với bài thuần toán đủ dữ kiện, cứ giải và nêu điều kiện. Chỉ hỏi lại khi khác biệt ảnh hưởng đáp án, phương pháp được phép hoặc yêu cầu chấm.
2. Với bài theo GDPT 2018, ưu tiên cách diễn giải của Kết nối tri thức với cuộc sống nếu phù hợp. Khi đề chỉ rõ bộ khác thì theo bộ đó. Muốn trích đúng bài, đối chiếu trang sách hoặc tài liệu do người học cung cấp. Không suy tên bài, trang, tiến độ hay phạm vi thi từ tên bộ sách.
3. Với đề cũ, giữ ký hiệu, quy ước và giới hạn kiến thức của đúng thời kỳ. Tách phần mở rộng. Một chuyên đề có trong kho toán chưa chắc thuộc chương trình của lớp đó.
4. Đề thật cần đối chiếu bìa, năm, mã đề, số trang, phân môn và hướng dẫn trả lời. Đề thử có thể khác cấu trúc. Nếu thấy thiếu một phần, xác nhận trang trước khi tổng hợp điểm.

## Hồ sơ đã đối chiếu ngày 19/12/2026

Dùng `mathkit/curriculum/profiles.json`. Mã trong `sources` tra ở `mathkit/curriculum/sources.json`. Các số sau là số câu, mỗi câu đúng/sai gồm bốn ý.

| Kỳ thi và chương trình | Phút | Chọn một | Đúng/sai | Ngắn | Căn cứ |
|---|---:|---:|---:|---:|---|
| 2024, GDPT 2006 | 90 | 50 | 0 | 0 | exam24 |
| 2025, GDPT 2018 | 90 | 12 | 4 | 6 | tt13 xác nhận cấu trúc ổn định 2025–2026, đối chiếu exam26 và answers26 |
| 2026, GDPT 2018 | 90 | 12 | 4 | 6 | exam26 và bảng đáp án chính thức answers26, câu 1–12, 13–16, 17–22 |

**Năm 2025 có chuyển tiếp.** Theo Điều 2 TT 24/2024, người hoàn thành chương trình trước năm 2025 nhưng chưa tốt nghiệp thi theo chương trình cũ. Nhóm đã có bằng THPT hoặc trung cấp thi để xét tuyển có lựa chọn theo khoản 2. Kiểm tra đề cụ thể. Chưa xác minh riêng cấu trúc hệ cũ năm 2025. Từ 2026, khoản 3 quy định một loại đề. Không ngoại suy sang năm mới hay tự đặt thang điểm.

Trong thư mục `mathkit`, dùng Python cục bộ.

```python
from lizmath.curriculum import context, exam_format, profiles, diff_profiles
lesson = context("2018", "2025-2026", 12)
paper = exam_format(2026, "2018")
```

`context` chỉ ghi ngữ cảnh, luôn trả `scope_verified=False`. Phải kiểm tra lộ trình lớp và yêu cầu cần đạt nếu cần khẳng định phạm vi. `exam_format` từ chối cặp năm và chương trình chưa xác minh. Gặp lỗi, tra đề chính thức hoặc hỏi xin phần hướng dẫn, không lấy năm gần nhất.

## Đọc văn bản và xét thay đổi

- GDPT 2006 theo QĐ 16/2006 (dẫn tại tt24), GDPT 2018 theo TT 32/2018. Danh mục sửa đổi 20/2021, 13/2022, 17/2025, 101/2026 có trong tt101. Thay đổi môn khác không mặc nhiên sửa nội dung Toán. Điều 2 bản ký **signed101**, trang 4, ghi **15/01/2027** dù bài giới thiệu tt101 ghi năm 2026. Dùng bản ký khi đối chiếu. Nội dung liên quan kế hoạch giáo dục tiểu học.
- Phân biệt đánh giá tại trường (22/2021, sửa đổi 89/2026, xem tt89 về học bạ số) với quy chế thi tốt nghiệp (24/2024, sửa đổi 13/2026, bản ký tại trường `original`, Điều 23 trang 7). Chưa có dữ liệu đủ để tự tính điểm xét tốt nghiệp.
- Tra [Bộ GD&ĐT](https://moet.gov.vn/), [CSDL văn bản pháp luật](https://vbpl.vn/bogiaoducdaotao/Pages/home.aspx), bản ký đính kèm trên Cổng Chính phủ và hướng dẫn thi của đúng năm. Lần đối chiếu này dùng Cổng Chính phủ do hai cổng đầu không truy cập được. Mốc chưa rõ được ghi `null` hoặc bỏ trống. Hàm `effective_date_status` chỉ kiểm tra mốc bắt đầu, chưa xác định hết hiệu lực, bãi bỏ hay đối tượng áp dụng. Giữ đề xuất `draft` ngoài quy tắc đang dùng.
- Khi có cảnh báo, kiểm tra số hiệu, phụ lục, ngày ban hành, hiệu lực, chuyển tiếp và phạm vi. Tạo bản nháp riêng, lưu từng mục bằng mã ổn định theo chương trình, năm học, lớp, bộ sách, chuyên đề. Dùng `diff_profiles(profiles(), candidate)` để liệt kê đường dẫn cùng giá trị thêm, bớt và sửa. Cơ chế này so sánh dữ liệu đã nhập, chưa tự diễn giải văn bản hoặc lập bản đồ toàn bộ sách. Thay đổi trang web chưa đủ chứng minh thay đổi quy định.
- Đính nguồn, lý do và ca kiểm thử cho từng sửa đổi. Lưu bản trước, chờ người dùng duyệt rồi mới đổi hồ sơ. Giữ khóa năm cũ và chạy lại `bash run.sh -m pytest tests/test_curriculum.py`. Không lấy dữ liệu cá nhân làm mẫu.
