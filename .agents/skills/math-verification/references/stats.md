# Thống kê phổ thông

## Nhận dạng số liệu

Ghi biến quan sát, đơn vị, phạm vi khảo sát, cỡ mẫu và dữ liệu còn thiếu. Đọc nhãn trục, mốc 0, chú giải, hệ số “nghìn”, “triệu” và quy ước nhận đầu mút của lớp. Phân biệt tần số, tần suất, tần số tích lũy. Một ô trống chưa chắc bằng 0. Nếu bảng dùng phần trăm đã làm tròn, ghi rõ sai số trước khi suy ra số lượng.

- Với giá trị hoặc lớp i có tần số cᵢ, tính n = Σ cᵢ, tần suất fᵢ = cᵢ/n. Tần số tích lũy đến i là Σ cⱼ với j ≤ i.
- Dùng biểu đồ cột cho nhóm rời rạc, biểu đồ đường cho diễn biến thời gian. Histogram có các cột liền nhau. Nếu độ rộng lớp khác nhau, chiều cao nên là mật độ cᵢ/độ rộng để **diện tích** biểu diễn tần số.
- Trước khi so sánh hai mẫu, thống nhất đơn vị và cách chia lớp. Cỡ mẫu khác nhau nên so tần suất. Mô tả sự liên hệ trong dữ liệu, tránh suy ra quan hệ nhân quả khi thiết kế khảo sát chưa cho phép.

## Mẫu chưa ghép nhóm

1. Sắp tăng dần. Trung vị Q₂ là số ở giữa hoặc trung bình hai số giữa. Theo quy ước phổ thông dùng ở đây, khi n lẻ bỏ phần tử chính giữa rồi lấy trung vị nửa dưới và nửa trên làm Q₁, Q₃. Nếu đề quy định cách khác, làm theo đề. Không mặc định dùng phương pháp nội suy của phần mềm.
2. Khoảng biến thiên R = max − min. Khoảng tứ phân vị IQR = Q₃ − Q₁. Khi đề dùng quy tắc 1,5 IQR, điểm nằm **ngoài** [Q₁−1,5 IQR, Q₃+1,5 IQR] được đánh dấu để xem xét, không tự động xóa.
3. Mốt là giá trị có tần số lớn nhất. Báo các mốt đồng hạng nếu có. Hàm `raw` quy ước không có mốt nổi bật khi mọi giá trị xuất hiện một lần.
4. Số trung bình x̄ = Σ fᵢxᵢ. Phương sai mô tả phổ thông s² = Σ fᵢ(xᵢ−x̄)² = Σ fᵢxᵢ² − x̄². Đẳng thức do khai triển bình phương và Σ fᵢ = 1. Chỉ dùng mẫu số n−1 nếu đề yêu cầu phương sai hiệu chỉnh. Độ lệch chuẩn s = √s² có cùng đơn vị với dữ liệu, còn phương sai mang đơn vị bình phương.
5. Trung vị và IQR ít nhạy với ngoại lệ hơn trung bình và R. Trung bình bằng nhau chưa đủ để kết luận hai mẫu ổn định như nhau. So sánh thêm độ phân tán.

## Mẫu ghép nhóm

Dùng trung điểm mỗi lớp làm giá trị đại diện để **ước lượng** trung bình và phương sai. Cách này coi các quan sát trong lớp cùng nhận giá trị giữa lớp nên không khôi phục được phương sai thật. Khoảng biến thiên ghép nhóm tính từ biên trái lớp đầu có dữ liệu đến biên phải lớp cuối có dữ liệu.

Tìm Qₖ với k = 1, 2, 3. Đặt t = kn/4. Chọn lớp đầu tiên có tần số tích lũy ≥ t. Gọi L là biên trái, h là độ rộng, B là tổng tần số trước lớp, c là tần số của lớp đó. Theo giả thiết phân bố đều trong lớp, t−B quan sát chiếm tỉ lệ (t−B)/c chiều rộng. Suy ra

**Qₖ ≈ L + h(t−B)/c.**

Khi t trùng tần số tích lũy cuối lớp thì kết quả đúng tại biên phải của lớp đó theo quy ước này. Đối chiếu cách xử lý biên của bộ sách được yêu cầu, nhất là khi có lớp rỗng ở giữa. Nếu gặp lớp mở thiếu biên, không tự gán trung điểm.

Với các lớp rộng bằng nhau, lớp mốt duy nhất có tần số c và hai lớp kề có tần số a, b. Nội suy mốt ≈ L + h(c−a)/[(c−a)+(c−b)]. Ở đầu dãy, dùng tần số lớp kề ngoài bằng 0 nếu quy ước bài học cho phép. Lớp rộng không đều hoặc đồng hạng cần xem lại yêu cầu, không dùng máy móc công thức này.

## Ví dụ kiểm chứng

Thời gian đọc sách mỗi ngày (phút) có ba lớp [0,10), [10,20), [20,30) với tần số 2, 5, 3. Cỡ mẫu 10. Trung điểm 5, 15, 25 cho trung bình ước lượng (10+75+75)/10 = 16 phút. Phương sai ước lượng (2×25 + 5×225 + 3×625)/10 − 16² = 49 phút². Độ lệch chuẩn ước lượng 7 phút. Kiểm tra bằng bình phương độ lệch, (2×121 + 5×1 + 3×81)/10 = 49.

Tích lũy 2, 7, 10. Q₁ ≈ 10 + 10(2,5−2)/5 = 11, Q₂ ≈ 16, Q₃ ≈ 20 + 10(7,5−7)/3 = 65/3 phút. Kiểm tra thứ tự Q₁ ≤ Q₂ ≤ Q₃ và vị trí từng giá trị trong lớp.

```python
from fractions import Fraction as F
from lizmath.stats import raw, grouped

a = raw([1, 2, 2, 3, 3, 5, 30])
assert (a.q1, a.median, a.q3, a.modes) == (2, 3, 5, (2, 3))
b = grouped([0, 10, 20, 30], [2, 5, 3])
assert (b.n, b.mean, b.variance, b.q3) == (10, 16, 49, F(65, 3))
```

`raw` trả về tần số ứng với các giá trị phân biệt xếp tăng dần. Với một quan sát, Q₁, Q₃ và IQR là None. `grouped` yêu cầu biên tăng, tần số nguyên không âm và hai lớp ngoài có dữ liệu. Với lớp rộng không đều, lớp duy nhất hoặc đỉnh đồng hạng, `modes` rỗng chỉ có nghĩa hàm không nội suy một mốt. Các phân số của `grouped` giữ chính xác phép tính trên mô hình ước lượng, không biến số liệu đã ghép nhóm thành số liệu gốc. `std_approx` là số thực gần đúng.
