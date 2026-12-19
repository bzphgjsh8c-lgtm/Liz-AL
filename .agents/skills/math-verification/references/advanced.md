# Chứng minh, Olympic và mô hình hóa

Chọn đúng mục cần dùng. Với THCS, thử xét tính chẵn lẻ, phân tích nhân tử, đếm trực tiếp hoặc vẽ hình phụ. Với lớp 10–12, thêm quy nạp, đánh giá, biến đổi tương đương hoặc tối ưu hóa. Khi cần phương pháp ngoài chương trình, ghi tên và giải thích vì sao dùng được. Không gán một chuyên đề cho năm thi nếu chưa đối chiếu [chương trình](curriculum.md).

## Đọc mệnh đề và tìm chỗ sai

- Ghi miền của từng biến. Để bác “với mọi”, đưa một phản ví dụ đúng miền. Để bác “tồn tại”, chứng minh không phần tử nào thỏa. Hai mệnh đề $∀x∃y$ và $∃y∀x$ có thể khác nhau.
- $P⇒Q$ tương đương $¬Q⇒¬P$. Mệnh đề đảo $Q⇒P$ cần chứng minh riêng. Ví dụ, chia hết cho 4 thì chẵn, nhưng 6 chẵn và không chia hết cho 4. Muốn chứng minh $A=B$ với hai tập hợp, xét cả $A⊆B$ lẫn $B⊆A$.
- Phản chứng cần giả thiết phủ định đúng và một mâu thuẫn rõ. Để chứng minh $√2$ vô tỉ, giả sử $√2=p/q$ với $p,q$ nguyên dương nguyên tố cùng nhau. Từ $p²=2q²$ suy ra $p$ chẵn vì bình phương số lẻ vẫn lẻ. Thay $p=2k$ được $q²=2k²$, nên $q$ cũng chẵn, trái với tối giản.
- Khi chữa bài, đánh dấu **bước đầu tiên không suy ra được**. Nêu điều kiện bị thiếu, cho phản ví dụ nếu có, rồi sửa riêng bước đó trước khi tiếp tục.

## Quy nạp và đẳng thức

Muốn chứng minh $S(n)=∑_{k=m}^n f(k)$ cho mọi $n≥m$ nguyên, kiểm hai nghĩa vụ độc lập.

1. $S(m)=f(m)$.
2. Giả sử công thức đúng tại $n$. Thêm $f(n+1)$ vào tổng cũ, chứng minh kết quả là $S(n+1)$.

Ví dụ, tổng $n$ số lẻ dương đầu tiên bằng $n²$. Tại $n=1$, hai vế đều là 1. Trong bước chuyển, $n²+(2n+1)=(n+1)²$. Có thể kiểm tra lần hai bằng cách ghép thêm một hàng và một cột, đếm ô góc chung đúng một lần. Nếu truy hồi dùng hai số hạng trước, kiểm cả hai mốc đầu.

Bẫy thường gặp là thử $n=1,2,3,4$ rồi kết luận. Biểu thức $n²+(n-1)(n-2)(n-3)(n-4)$ qua cả bốn phép thử nhưng lệch 24 tại $n=5$.

## Bất đẳng thức và cực trị

1. Ghi miền và tính đối xứng. Muốn đồng bậc hóa phải kiểm tra đại lượng dùng để chia khác 0. Chỉ nhân hai vế với đại lượng biết dấu.
2. Với tổng cố định và số không âm, thử trung bình cộng – trung bình nhân. Với tổng bình phương, thử Cauchy–Schwarz. Với phân thức có mẫu dương, thử $∑x_i²/y_i ≥ (∑x_i)²/(∑y_i)$ bằng Cauchy cho $x_i/√y_i$ và $√y_i$.
3. Tìm điều kiện bằng nhau ở **mọi bước**. Phải có điểm đạt đồng thời và thỏa ràng buộc. Ví dụ $x²>0$ trên $x>0$ có cận dưới đúng 0 nhưng không có giá trị nhỏ nhất.

**Ví dụ Olympic.** Với $a,b,c>0$, chứng minh $a/(b+c)+b/(c+a)+c/(a+b)≥3/2$. Viết hạng đầu là $a²/[a(b+c)]$ và làm tương tự cho hai hạng sau. Theo công thức trên, tổng ít nhất bằng $(a+b+c)²/[2(ab+bc+ca)]$. Vì $(a+b+c)²-3(ab+bc+ca)=[(a-b)²+(b-c)²+(c-a)²]/2≥0$, cận cần tìm là $3/2$. Đẳng thức buộc $a=b=c$, và thay ba số dương bằng nhau cho đúng $3/2$.

## Số học và tổ hợp

- Với đa thức hệ số nguyên, $n≡r$ theo môđun $m$ kéo theo $P(n)≡P(r)$. Ví dụ mọi bình phương chia 4 dư 0 hoặc 1, nên tổng hai bình phương nguyên không thể có dạng $4k+3$. Không chia tùy ý hai vế đồng dư cho cùng một số.
- Với bài nguyên dương, thử ước chung, chia có dư, chặn khoảng rồi xét hữu hạn khả năng. Ví dụ $xy=x+y+5$ cho $(x-1)(y-1)=6$. Hai thừa số nguyên không âm có tích dương, nên các cặp có thứ tự là $(1,6),(2,3),(3,2),(6,1)$. Cộng 1 vào mỗi thành phần rồi thay lại.
- **Bồ câu.** Hơn $mt$ đối tượng trong $m$ ngăn thì có ngăn ít nhất $t+1$ đối tượng. Nếu không, tổng nhiều nhất $mt$. Nêu rõ ngăn, đối tượng và vì sao mỗi đối tượng được đếm một lần.
- **Song ánh.** Chọn $k$ chỗ không kề nhau trên hàng $n$ ghế đánh số. Nếu $i_{j+1}≥i_j+2$, đặt $u_j=i_j-j+1$. Dãy $u$ tăng nghiêm ngặt trong $[1,n-k+1]$. Phép ngược $i_j=u_j+j-1$ cho lại đúng một cách ngồi. Vậy có $C(n-k+1,k)$ cách khi đủ chỗ. Nếu xếp vòng tròn, chia hai nhánh dùng hay không dùng ghế 1. Với $n=10,k=4$ có $C(6,3)+C(6,4)=25$ cách. Nếu các phép quay được đồng nhất thì đây là bài khác.
- **Bất biến và cực hạn.** Tô bàn cờ $8×8$ xen kẽ. Bỏ hai góc đối diện cùng màu khiến số ô hai màu lệch nhau 2. Mỗi domino luôn phủ một ô mỗi màu, nên không thể lát kín. Khi dùng nguyên lý cực hạn, chứng minh phần tử nhỏ nhất hay lớn nhất thực sự tồn tại.

## Liên môn, tăng trưởng và tài chính

Đặt biến có đơn vị, nêu giả định, viết phương trình từ định luật hoặc mốc thời gian, kiểm miền thực tế và độ nhạy. Chỉ làm tròn theo quy tắc đề cho. Không quy đổi lãi suất năm sang tháng bằng cách chia 12 nếu đề cho lãi suất hiệu dụng năm.

- Với tăng trưởng tỉ lệ $r$ mỗi kỳ, sau $n$ kỳ có $P(1+r)^n$ do lặp phép nhân cùng hệ số. Mỗi chu kỳ bán rã có $r=-1/2$. Từ 20 g sau ba chu kỳ còn 2,5 g.
- Nếu gửi thêm $d$ cuối mỗi kỳ thì $S_{k+1}=S_k(1+r)+d$. Cộng cấp số nhân cho $S_n=P(1+r)^n+d[(1+r)^n-1]/r$ khi $r≠0$. Gửi đầu kỳ thì nhân riêng phần tích lũy của các khoản gửi thêm với $1+r$. Nếu $r=0$, kết quả là $P+nd$. Với $P=0,d=100,r=10\%$ và hai kỳ, cuối kỳ được 210 còn đầu kỳ được 231. Đây là mô hình toán học không tính thuế, phí hay làm tròn từng kỳ.
- Trộn 200 g dung dịch 15% và 300 g dung dịch 5%, không phản ứng hoặc thất thoát. Khối lượng chất tan là $200·0{,}15+300·0{,}05=45$ g. Nồng độ $45/500=9\%$ nằm giữa hai nồng độ ban đầu. Trung bình cộng 10% bỏ qua chênh lệch khối lượng.

## Kiểm tra bằng Python

Dùng từ thư mục `mathkit`, với dữ liệu do người giải dựng lại sau khi đọc đề. Không chạy biểu thức hoặc mã lệnh chép từ nguồn không tin cậy.

```python
from fractions import Fraction as F
from sympy import symbols
from lizmath import advanced as av

n, a, b, c = symbols("n a b c", real=True)
certificate = av.check_sum(2*n - 1, n**2, n)
assert certificate.proved
gap = (a+b+c)**2 - 3*(a*b+b*c+c*a)
assert av.check_squares(gap, [(F(1, 2), p) for p in (a-b, b-c, c-a)], [a, b, c])
assert set(av.remainders(n**2, n, 4)) == {0, 1}
assert av.nonadjacent(10, 4, circle=True) == 25
assert av.balance(0, "0.10", 2, 100, due=True) == 231
assert av.mixture([(200, ".15"), (300, ".05")]) == F(9, 100)
assert av.logic_counterexample(["P", "Q"], lambda p, q: (not p or q) == (not q or p))
```

- `check_sum` trả độ lệch gốc và bước chuyển của **đa thức hệ số hữu tỉ**. `check_squares` chỉ kiểm đẳng thức tổng bình phương có trọng số hữu tỉ không âm trên biến thực. Nếu trả False, cần tìm cách chứng minh khác. Giữ riêng điều kiện của biểu thức gốc đã rút gọn.
- `remainders` xét đủ các lớp dư cho đa thức hệ số nguyên và môđun nhỏ. `logic_counterexample` duyệt $2^k$ bộ giá trị Boolean, chỉ nên dùng khi $k$ nhỏ. Nếu có thêm ràng buộc thì viết dưới dạng giả thiết của kéo theo.
- `balance` và `mixture` trả phân số. Nhập tỉ lệ bằng chuỗi thập phân như `"0.05"` hoặc phân số chính xác. Các hàm không tự suy ra đơn vị.
