# Đọc đề, ôn thi và kiểm tra đáp án

## Nhận đề

1. Ghi năm thi, mã đề, chương trình, lớp, phần, số câu, số trang **từ tài liệu**. Tách đề thi thật khỏi đề luyện. Khi cần khẳng định cấu trúc thi hoặc quy tắc tính điểm, đối chiếu [hồ sơ chương trình](curriculum.md) và văn bản chính thức có hiệu lực cho năm đó. Nếu chưa xác minh, vẫn giải câu đủ dữ kiện, không suy ra điểm thi hoặc áp quy chế của năm khác.
2. So trang in với tổng số trang, đối chiếu câu đầu và cuối mỗi trang, phần tiếp nối ở trang sau và mã đề trên phiếu đáp án. Không ghép lời giải của đề khác mã. Dùng khóa gồm phần và số câu như `I.1`, `II.1.a`, giữ thứ tự gốc kể cả khi số câu bắt đầu lại.
3. Chép nguyên miền, dấu âm, số mũ, phạm vi dấu căn, tử và mẫu, ngoặc, chỉ số, dấu phẩy thập phân, ký hiệu góc, đơn vị, mốc bảng và mọi phương án. Đọc lại từ ảnh, nhất là «không», «sai», «ít nhất», «đúng một» và «làm tròn». Đối chiếu chú giải hình. Chỉ sử dụng quan hệ đã cho hoặc suy ra được, không ước lượng theo tỉ lệ hình vẽ.
4. Nếu khuyết dữ kiện, nêu đúng chỗ không đọc được và yêu cầu bổ sung vùng bị thiếu. Ví dụ «Won gửi lại góc phải câu II.3 giúp mình nhé, dấu mũ của mẫu số đang bị cắt». Có thể giải riêng phần chắc chắn. Không tự sửa ký hiệu. Khi phát hiện mâu thuẫn, giữ nguyên đề và chỉ rõ vì sao chưa kết luận được.

### Xem từng trang tại chỗ

Từ thư mục `mathkit`, dùng Python của môi trường riêng. Chỉ mở tệp bài tập được phép đọc. PDF cần hai lệnh Poppler `pdfinfo` và `pdftoppm`.

```python
from lizmath.documents import review_page
from lizmath.exam import check_order, require_data

# Ví dụ khi bìa ghi rõ tổng cộng 4 trang.
with review_page("de.pdf", page=2, expected_pages=4) as p:
    print(p.number, p.total, p.image.size, p.warnings)
    # Xem p.image trong môi trường hiển thị ảnh trước khi rời khối with.
check_order(["I.1", "I.2", "II.1.a"], ["I.1", "I.2", "II.1.a"])
require_data({"a": 0, "b": 2}, "a", "b")
```

- Với ảnh PNG, JPEG, WebP hoặc TIFF, thay đường dẫn trong ví dụ. Giới hạn 50 MiB/tệp và 25 triệu điểm ảnh/trang, mỗi cạnh từ 3 px. PDF chỉ kết xuất một trang theo yêu cầu với cạnh dài 2.000 px, thời gian chờ tối đa 20 giây mỗi lệnh. Ảnh được chỉnh hướng EXIF. Trình xem làm việc trong bộ nhớ, không gửi dữ liệu hoặc tự lưu bản chụp.
- Cảnh báo cạnh ngắn dưới 600 px hoặc độ tương phản đường nét thấp chỉ là gợi ý kiểm tra thủ công. Trang ít chữ có thể bị cảnh báo và trang mờ vẫn có thể lọt qua. Công cụ không OCR, không tự phát hiện vùng bị cắt, thứ tự in hoặc trang thiếu nếu không có mốc đối chiếu. Quan sát bản gốc phóng to khi cần. Không lưu tên, số báo danh, ảnh hay đáp án cá nhân vào kho.
- `check_order` đối chiếu hai danh sách mã có thứ tự, báo thiếu, thừa, lặp hoặc đảo thứ tự. `require_data` kiểm tra khóa thiếu, giá trị chưa biết và chuỗi trắng. Số 0 hợp lệ. Hai hàm không xác nhận nội dung đề đúng.

## Giải theo dạng câu

- **Chọn một đáp án.** Xác định tiêu chí, tự giải trước, sau đó đối chiếu từng phương án với đề gốc. Thử và loại bằng miền, dấu, đơn vị, phản ví dụ khi đủ căn cứ. Nếu không có hoặc có nhiều đáp án thỏa, kiểm tra lại cách đọc, phép biến đổi, biểu thức tương đương và yêu cầu làm tròn. Với câu «chọn phát biểu sai», gán `True` cho phương án **thỏa yêu cầu chọn sai**.
- **Đúng/sai.** Lập từng dòng gồm mã ý, kết luận, căn cứ hoặc phản ví dụ. Không dùng ý trước chưa chứng minh làm giả thiết. Một phản ví dụ hợp lệ bác bỏ được khẳng định phổ quát. Thử vài giá trị đúng chưa đủ chứng minh.
- **Trả lời ngắn.** Giữ dạng chính xác, đổi đơn vị rồi làm tròn đúng một lần theo đề. Ghi rõ đáp án cần điền và đơn vị ở lời giải. Nếu gần ranh giới, tăng độ chính xác hoặc dùng khoảng kẹp. Nếu quy định kiểu ô nhập, kiểm tra riêng số chữ số và định dạng.
- **Vận dụng thực tế.** Gọi biến cùng đơn vị, đưa các điều kiện vật lý và ràng buộc nguyên vào miền. Đánh giá nghiệm ở biên, thử các giá trị nguyên lân cận khi có căn cứ. Mua đủ vật liệu thường cần làm tròn lên, khác với làm tròn gần nhất.

### Ví dụ đối chiếu

Với `(x²−4)/(x−2)=5`, loại `x=2` trước khi rút gọn. Vì `x²−4=(x−2)(x+2)`, suy ra `x+2=5`, nên `x=3`. Thay lại được `(9−4)/(3−2)=5`. Nếu nhân chéo thẳng, nghiệm `2` của phương trình biến đổi làm mẫu ban đầu bằng 0.

```python
from fractions import Fraction
from lizmath.exam import check_short, check_true_false, mcq_answer, rounded

options = {"A": 2, "B": -2, "C": 4, "D": 3}
matches = {k: x != 2 and Fraction(x*x-4, x-2) == 5 for k, x in options.items()}
assert mcq_answer(matches) == "D"

# Với x = −3, ý a nói x² = 9, ý b nói x > 0.
verified = {"a": True, "b": False}
assert check_true_false(verified, {"a": False, "b": False}) == {"a": False, "b": True}
assert check_short(Fraction(25, 8), "3,13", places=2, unit="km", submitted_unit="km")
assert str(rounded("-3,145", 2)) == "-3.15"
```

`check_true_false` trả mức **khớp của từng ý**, không trả bảng chân trị hay điểm. `mcq_answer` đòi hỏi ít nhất hai phương án và đúng một lựa chọn hợp lệ. Dữ liệu đầu vào phải là giá trị logic đã xác minh. Kiểm tra đủ nhãn với đề gốc bằng `check_order` trước khi gọi.

`check_short` so sánh số, không xử lý biểu thức tùy ý hay tự quy đổi đơn vị. Dùng số nguyên, `Fraction`, `Decimal` hoặc chuỗi thập phân với dấu phẩy hoặc chấm. Khi có `places` (0–100), chỉ làm tròn chuẩn đối chiếu, đúng giữa thì làm tròn ra xa 0. Nếu quy định khác, tính theo đề rồi so với chuẩn chính xác. «3,0» và «3» bằng nhau về giá trị. Tính hợp lệ của ô điền cần kiểm riêng.

## Phản hồi cho người học

- Nhận biết: nêu quy tắc, điều kiện và một ví dụ ngắn. Thông hiểu: giải thích vì sao áp dụng được và hỏi lại điểm dễ nhầm. Vận dụng: cho người học tự đặt biến hoặc lập mô hình trước gợi ý tiếp theo.
- Khi chữa bài, chỉ dòng sai đầu tiên và hậu quả, sửa ngay tại dòng đó rồi kiểm tra lại. Ví dụ trên, lỗi là bỏ quên miền, không phải tính nhầm nghiệm.
- Luyện tăng dần với `(x²−9)/(x−3)=k`. Với `k=8`, nghiệm `x=5`. Với `k=6`, vô nghiệm. Tổng quát, `x=k−3` khi `k≠6`. Có thể ẩn phần kết quả nếu Won đang tự luyện.
- Bài nhiều trang nên chốt bằng danh sách mã đã giải, mã còn thiếu, số câu từng phần và các kết quả chưa kiểm chứng. Chỉ nói đã chạy công cụ khi thực sự chạy.
