# Đại số và lượng giác

## Chọn cách giải

1. Ghi tập số, điều kiện ban đầu và lượng từ. Tách mệnh đề "mọi" và "tồn tại". Phủ định đổi lượng từ và phủ định vị từ. Một phản ví dụ đủ bác bỏ mệnh đề phổ quát. Muốn chứng minh hai tập bằng nhau, chứng minh hai chiều bao hàm. Với tập hữu hạn, kiểm tra bằng bảng chân trị hoặc liệt kê.
2. Đánh dấu các bước chỉ có một chiều suy ra. Khử mẫu giữ mọi điểm bị loại. Chia cho biểu thức chứa ẩn phải xét trường hợp nó bằng 0. Nhân bất phương trình với số âm phải đổi chiều. Khi dấu chưa biết, lập bảng xét dấu theo nghiệm tử, nghiệm mẫu và bội. Nghiệm bội chẵn không đổi dấu.
3. Ưu tiên nhân tử chung, hằng đẳng thức hoặc hoàn thành bình phương. Với hệ, thử cộng đại số, thế hoặc đặt ẩn phụ cùng miền giá trị. Kiểm tra lại từng phương trình bằng **cùng một bộ** nghiệm. Định thức hệ vuông bằng 0 chưa đủ kết luận vô nghiệm.
4. Nếu giải trắc nghiệm, chỉ loại bằng mâu thuẫn có căn cứ. Một nghiệm đúng chưa chứng minh tập nghiệm đã đủ. Với bất đẳng thức, xét cả miền và điều kiện đẳng thức.

## Công thức và lỗi dễ gặp

- **Căn và trị tuyệt đối.** $\sqrt{u^2}=|u|$. Điều kiện tương đương của $\sqrt{u}=v$ là $v\ge0$ và $u=v^2$. Với $|u|\le v$, cần $v\ge0$ và $-v\le u\le v$. Trước khi bỏ trị tuyệt đối ở hai vế, tách dấu theo khoảng.
- **Bậc hai.** Nếu $a\ne0$, từ $(2ax+b)^2=b^2-4ac$ suy ra công thức nghiệm và số nghiệm thực theo dấu biệt thức. Nếu $a=0$, xét $b=0$ và $c=0$. Viète cho $x_1+x_2=-b/a$ và $x_1x_2=c/a$, có tính bội. Muốn hai nghiệm dương phân biệt, cần cả biệt thức dương, tổng dương, tích dương.
- **Mũ và logarit.** $a>0$, $a\ne1$, từng đối số logarit phải dương. Đổi cơ số bằng $\log_a b=\ln b/\ln a$. Cả hai hàm $a^x,\log_a x$ đều nghịch biến khi $0<a<1$. Bởi vậy $(1/2)^x\ge4$ cho $x\le-2$. Khi đặt $t=a^x$ phải có $t>0$.
- **Lượng giác.** Kiểm tra đơn vị. Dưới đây dùng radian, $k\in\mathbb Z$. Từ đối xứng trên đường tròn, $\sin x=\sin u$ cho $x=u+2k\pi$ hoặc $x=\pi-u+2k\pi$. $\cos x=\cos u$ cho $x=\pm u+2k\pi$. $\tan x=\tan u$ cho $x=u+k\pi$ khi hai tang xác định. Lọc khoảng đề bài, kiểm tra đầu mút và gộp họ nghiệm trùng. Trước khi chia cho sin hay cos, thử giá trị 0 riêng.
- **Dãy số.** Cộng $n-1$ lần công sai cho $u_n=u_1+(n-1)d$. Ghép cặp đầu và cuối cho $S_n=n(u_1+u_n)/2$. Với cấp số nhân, $u_n=u_1 q^{n-1}$ nếu $n>1$. Lấy $S_n-qS_n$ cho $S_n=u_1(1-q^n)/(1-q)$ nếu $q\ne1$. Nếu $q=1$, tổng là $nu_1$. Nêu rõ nếu chỉ số bắt đầu từ 0.
- **Cực trị đại số.** $a+b\ge2\sqrt{ab}$ với $a,b\ge0$ vì $(\sqrt a-\sqrt b)^2\ge0$. Tìm khi hai số bằng nhau và xem có thỏa ràng buộc không. Cận chưa đạt không phải giá trị nhỏ nhất.
- **Số phức khi phù hợp.** $z=u+iv$ cho $\bar z=u-iv$, $|z|^2=z\bar z=u^2+v^2$. Khi chia, kiểm tra mẫu khác 0, nhân cả tử và mẫu với liên hợp của mẫu. Không áp dụng quan hệ thứ tự thực lên $\mathbb C$.

## Ví dụ tự kiểm

Với $\sqrt{x+2}=x$, vế trái không âm nên $x\ge0$. Bình phương cho $(x-2)(x+1)=0$. Giá trị $-1$ bị loại vì $1\ne-1$, còn $2$ thỏa $2=2$. Chỉ có nghiệm $2$ vì hai bước sau khi giới hạn miền đều tương đương.

Từ thư mục `mathkit`, chỉ đưa đối tượng SymPy đã dựng và kiểm tra vào hàm. Giữ riêng miền gốc nếu thư viện đã rút gọn biểu thức.

```python
import sympy as s
from lizmath.algebra import audit_roots, quadratic_cases, progression

x, m = s.symbols("x m", real=True)
a = audit_roots(s.sqrt(x + 2), x, x, [-1, 2], domain=s.Interval(-2, s.oo))
assert a.accepted == (2,) and a.rejected == (-1,)
assert quadratic_cases(m, 2, 1, m)["one"] == s.FiniteSet(0, 1)
assert progression(5, 1, 6, geometric=True) == (5, 30)
```

- `accepted`, `rejected`, `unresolved` phân loại từng ứng viên. `complete` xét danh sách đã nộp. Chỉ xác nhận đủ nghiệm hữu hạn cho hai vế đa thức hệ số hữu tỉ có hiệu khác 0 trên miền đã cung cấp. `None` nghĩa là chưa xác nhận. Dùng biến thực không ràng buộc thêm và truyền mọi điều kiện bằng `domain`. Việc thế từng nghiệm không tự tìm ra miền xác định đã mất.
- `quadratic_cases(a,b,c,m)` chia miền tham số thực thành `none`, `one`, `two`, `infinite` cho phương trình $ax^2+bx+c=0$ với hệ số đa thức hữu tỉ theo $m$. Trong ví dụ, $m=0$ cho phương trình bậc nhất, $m=1$ cho nghiệm kép. Hai trường hợp đều có một nghiệm phân biệt.
- `progression(first, step, n)` trả cặp số hạng thứ $n$ và tổng $n$ số hạng, đếm từ 1. Mặc định là cấp số cộng.
