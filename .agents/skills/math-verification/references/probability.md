# Tổ hợp và xác suất

## Chọn phép đếm

Viết một kết quả mẫu cụ thể rồi thử đổi chỗ hai đối tượng. Nếu kết quả đổi theo, phải tính thứ tự. Xác định các vật có phân biệt được không, có lặp hay hoàn lại không, từng kết quả có đồng khả năng không. Đề thiếu quy tắc rút thì nêu các cách hiểu có thể cho kết quả khác nhau, hỏi lại trước khi chốt.

- Cộng số cách giữa các nhánh rời nhau. Nếu hai nhánh chồng lấn thì trừ phần đếm trùng. Nhân số lựa chọn qua các bước khi số lựa chọn ở bước sau như nhau với mọi lịch sử hợp lệ. Nếu khác nhau, tách nhánh rồi cộng.
- Xếp hết n vật phân biệt có n! cách, với 0! = 1. Nếu không phân biệt trong mỗi nhóm cùng loại thì chia cho tích các giai thừa số phần tử từng nhóm.
- Chọn k từ n vật phân biệt, không lặp, có thứ tự được A(n,k) = n!/(n−k)! với 0 ≤ k ≤ n. Bỏ thứ tự thì mỗi nhóm được đếm k! lần, nên C(n,k) = A(n,k)/k!. Chọn theo thứ tự, được lặp, có n^k dãy.
- Trong (a+b)^n, hạng chọn b ở k trong n nhân tử là C(n,k) a^(n−k) b^k. Muốn tìm hệ số, giải điều kiện số mũ rồi cộng các hạng phù hợp. Kiểm tra tổng hệ số đa thức bằng giá trị tại 1.

## Dựng biến cố và kiểm tra giả thiết

Với không gian mẫu hữu hạn đồng khả năng, P(A) = |A|/|Ω|. Khi các phần tử không đồng khả năng phải cộng trọng số. Thử biến cố đối cho dạng “ít nhất một”, P(Aᶜ) = 1−P(A). P(A∪B) = P(A)+P(B)−P(A∩B).

| Bảng 2 × 2 | B | Bᶜ |
| --- | --- | --- |
| A | c | a−c |
| Aᶜ | b−c | 1−a−b+c |

Ở đây a = P(A), b = P(B), c = P(A∩B). Mỗi ô phải không âm, tổng bằng 1. Nếu b > 0, chia ô chung cho tổng cột để được P(A|B) = c/b. Đổi điều kiện là đổi mẫu số. Độc lập khi c = ab. Xung khắc khi A∩B rỗng, vì thế c = 0. Chiều đảo cần mọi kết quả sơ cấp đều có xác suất dương trong mô hình hữu hạn. Hai biến cố xung khắc có xác suất dương thì không độc lập.

## Sơ đồ cây và Bayes

Cho các nhánh Hᵢ tạo thành phân hoạch. Ghi pᵢ = P(Hᵢ) và ℓᵢ = P(E|Hᵢ) trên hai tầng. Bỏ nhánh xác suất 0 trước khi chia. Nhân dọc đường được P(Hᵢ∩E) = pᵢℓᵢ. Cộng các đường tới E được P(E) = Σ pᵢℓᵢ. Khi tổng dương, chia từng đường cho tổng để có P(Hᵢ|E). Các hậu nghiệm cộng lại bằng 1.

Ví dụ một trường có 60% học sinh thuộc khối A, 40% thuộc khối B. Tỉ lệ tham gia câu lạc bộ lần lượt là 10% và 25%. Chọn đều một học sinh. Biết bạn đó có tham gia, xác suất thuộc A là bao nhiêu?

- Khối A đóng góp 0,6 × 0,1 = 0,06. Khối B đóng góp 0,4 × 0,25 = 0,10.
- Tỉ lệ cần tìm là 0,06/0,16 = 3/8. Kiểm tra bằng cách quy về 100 bạn, có 6 bạn A trong 16 người tham gia.

## Phân phối và lấy mẫu

Với X rời rạc hữu hạn, lập các giá trị xᵢ và xác suất pᵢ. Kiểm tra Σ pᵢ = 1. Trung bình theo trọng số E(X) = Σ xᵢpᵢ, Var(X) = E(X²) − E(X)².

Có N vật, M vật được đánh dấu, r lượt rút đều. Gọi X là số vật đánh dấu được rút.

- Không hoàn lại, đếm cách chọn k vật đánh dấu và r−k vật còn lại. P(X=k) = C(M,k) C(N−M,r−k) / C(N,r). Nếu k ngoài đoạn từ max(0, r−N+M) tới min(r,M) thì kết quả bằng 0.
- Có hoàn lại, mỗi lần rút độc lập, p = M/N không đổi. Với 0 ≤ k ≤ r, P(X=k) = C(r,k) p^k (1−p)^(r−k). Kỳ vọng rp, phương sai rp(1−p). Với cả hai mô hình, kỳ vọng bằng tổng xác suất được vật đánh dấu ở từng lượt, tức rM/N.

## Kiểm chứng cục bộ

Từ thư mục `mathkit`, dùng Python trong môi trường riêng. Dùng phân số hoặc chuỗi phân số cho dữ liệu chính xác.

```python
from fractions import Fraction as F
from lizmath.probability import Draw, bayes, event_pair, moments

tree = bayes(["3/5", "2/5"], ["1/10", "1/4"])
assert tree.posterior[0] == F(3, 8)
assert event_pair("3/5", "1/2", "1/4").a_given_b == F(1, 2)
assert moments([0, 1], ["1/4", "3/4"]) == (F(3, 4), F(3, 16))

draw = Draw(total=5, marked=2, draws=2, k=1, replace=False)
assert draw.exact() == draw.enumerate() == F(3, 5)
assert Draw(5, 2, 2, 1, replace=True).exact() == F(12, 25)
sample = draw.monte_carlo(trials=10000, seed=18)
```

`enumerate` đếm theo nhãn vật bằng itertools, giới hạn mặc định 100.000 đơn vị công việc để tránh bùng nổ tổ hợp. Khi vượt giới hạn, dùng phép đếm khác hoặc công thức truy hồi. `event_pair` trả về None cho hướng điều kiện có mẫu số 0. Thuộc tính `disjoint` chỉ diễn giải trong không gian hữu hạn có các xác suất sơ cấp dương.

**Mô phỏng chỉ cho ước lượng.** Khi thực sự chạy, ghi số lượt, hạt giống, số lần trúng và tần suất. Với các lần thử độc lập, sai số chuẩn ước lượng xấp xỉ √(p̂(1−p̂)/n) khi cả hai số đếm đủ lớn. Không kết luận xác suất bằng 0 chỉ vì chưa thấy biến cố, hoặc dùng mô phỏng làm chứng minh. Với bài khó, kiểm tra trước bằng trường hợp nhỏ có thể đếm tay.
