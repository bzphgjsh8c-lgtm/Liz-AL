# Giải tích và tối ưu

## Khảo sát hàm số thực

1. Ghi tập xác định trước khi biến đổi. Kiểm tra giới hạn trái, phải theo miền. Liên tục tại điểm trong miền đòi hỏi hai giới hạn bằng nhau và bằng giá trị hàm. Tại đầu mút chỉ xét phía có miền. Dạng $0/0$ cần khử nhân tử, liên hợp hoặc dùng giới hạn cơ bản. Không mặc định dùng L'Hôpital khi đề yêu cầu cách phổ thông.
2. Tiệm cận đứng $x=a$ cần ít nhất một giới hạn một phía bằng $+\infty$ hoặc $-\infty$. Kiểm tra riêng hai vô cực. Nếu $f(x)\to b$ hữu hạn, có tiệm cận ngang $y=b$. Với tiệm cận xiên, lấy $k=\lim f(x)/x$ hữu hạn khác 0, rồi $b=\lim(f(x)-kx)$ hữu hạn.
3. Tính đạo hàm trên từng khoảng. Dùng quy tắc dây chuyền $(g(u))'=g'(u)u'$. Với $u$ khả vi, $(e^u)'=u'e^u$, $(\ln u)'=u'/u$ khi $u>0$, $(\sin u)'=u'\cos u$ theo radian. Với $v\ne0$, $(u/v)'=(u'v-uv')/v^2$. Hệ số góc tiếp tuyến tại $a$ là $f'(a)$ khi hữu hạn.
4. Tách theo điểm gián đoạn, điểm đạo hàm bằng 0 hoặc không tồn tại. Dùng dấu đạo hàm để suy ra chiều biến thiên theo từng khoảng. Đạo hàm đổi từ dương sang âm cho cực đại tại điểm nối liên tục, chiều ngược lại cho cực tiểu. $f'(a)=0$ riêng lẻ không đủ, chẳng hạn $x^3$ tại 0.
5. Trên đoạn đóng với hàm liên tục, so sánh giá trị tại mọi điểm tới hạn và hai đầu mút. Trên miền mở, xét giới hạn và kiểm tra giá trị có đạt được không. Với biến nguyên, xét các số nguyên khả thi lân cận từng điểm đổi chiều và hai biên.
6. Tìm giao điểm bằng $f=g$ trên miền chung rồi tính tung độ. Kiểm tra bảng biến thiên, giao trục, tiệm cận và điểm khuyết trước khi vẽ. Tách nhánh qua điểm gián đoạn. Đồ thị hữu hạn có thể bỏ sót nghiệm tiếp xúc hoặc giao điểm ở xa.

**Ví dụ.** $(x^2-1)/(x-1)=x+1$ khi $x\ne1$. Giới hạn tại 1 bằng 2, đồ thị khuyết điểm $(1,2)$. Đây không phải tiệm cận đứng. Dùng `s.limit(f, x, 1, dir="-")` và `dir="+"` cho hai phía.

## Tích phân và ứng dụng

- Kiểm nguyên hàm bằng đạo hàm trên **từng khoảng** thuộc miền. Các hằng số cộng có thể khác nhau giữa các khoảng. $\int u'/u\,dx=\ln|u|+C$ khi $u\ne0$. Đổi biến tích phân xác định phải đổi cả hai cận, giữ đúng hướng.
- Nếu $f$ liên tục trên đoạn và $F'=f$, thì $\int_a^b f(x)\,dx=F(b)-F(a)$. Có điểm kỳ dị thì tách và xét hội tụ riêng hai phía. Không lấy hai phần vô hạn bù nhau.
- Từ tổng các dải cao $|f-g|$ và rộng $dx$, suy ra $S=\int_a^b|f-g|\,dx$ khi $a<b$. Chia theo giao điểm và kiểm tra thứ tự hai đường. Ví dụ hai miền của $y=x$ và $y=0$ trên $[-2,2]$ là hai tam giác, mỗi tam giác diện tích 2, trong khi tích phân có dấu bằng 0.
- Thể tích theo diện tích mặt cắt là $V=\int_a^b A(x)\,dx$. Khi quay quanh trục với lát cắt vuông góc dạng vành khăn, $A=\pi(R^2-r^2)$ với $R\ge r\ge0$ là khoảng cách. Nếu lát cắt đi qua trục thì $r=0$. Kiểm tra đơn vị bình phương và lập phương.
- Tích phân số bằng `mpmath` hoặc tìm cực trị bằng `scipy.optimize` chỉ là đối chiếu số. Báo miền, sai số, độ chính xác và giữ kết quả chính xác đến bước làm tròn.

## Ví dụ tối ưu có kiểm tra biên

Cắt bốn ô cạnh $x$ cm ở các góc một hình vuông cạnh 12 cm rồi gấp hộp. Đáy cạnh $12-2x$, chiều cao $x$, nên $V=x(12-2x)^2$ với $0<x<6$. Mở rộng liên tục tới hai biên suy biến cho $V(0)=V(6)=0$. Đạo hàm $(12-2x)(12-6x)$ đổi từ dương sang âm tại 2. Hộp lớn nhất có thể tích $2\times8^2=128$ cm³. Kiểm tra khác bằng AM–GM cho ba số $4x,12-2x,12-2x$ có tổng 24 và tích $4V$, đạt dấu bằng khi $x=2$.

```python
import sympy as s
from lizmath.calculus import area_between, extrema, primitive_check

x = s.Symbol("x", real=True)
assert area_between(x, 0, x, -2, 2) == 4
audit = extrema(x * (12 - 2*x)**2, x, 0, 6)
assert audit.maximum == 128 and (2, 128) in audit.samples
assert primitive_check(1/x, s.log(x), x, 0, 4) is True
```

Các hàm trên nhận cận hữu tỉ tăng nghiêm ngặt. `area_between` và `extrema` chỉ xử lý đa thức hệ số hữu tỉ. `samples` liệt kê các điểm so sánh, không liệt kê mọi điểm đạt cực trị của hàm hằng. `primitive_check` kiểm tra trên khoảng mở, giới hạn ở biểu thức trơn đơn giản. Kết quả `None` yêu cầu xét tiếp bằng tay, nhất là căn thức, điểm gián đoạn, hàm từng đoạn hoặc đồng nhất thức chưa xác định.
