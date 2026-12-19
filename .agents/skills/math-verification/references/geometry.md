# Hình học phẳng, không gian và tọa độ

## Chọn đường giải

1. Đọc giả thiết và ký hiệu trên hình. Chỉ ghi nhận độ dài, góc vuông, bằng nhau hay tiếp xúc khi có dữ kiện hoặc đã chứng minh. Kiểm tra điểm phân biệt, thẳng hàng, đồng phẳng và đơn vị.
2. Ưu tiên đồng dạng, định lý Pythagore, đường tròn và hệ thức lượng khi đề có góc, tiếp tuyến hoặc tỉ số. Dùng vectơ khi có trung điểm, hình chiếu hay trực giao. Tọa độ hóa khi đã có trục vuông góc tự nhiên hoặc lời giải tổng hợp phải dựng nhiều đường phụ.
3. Chọn gốc tại điểm đặc biệt, dựng hệ trục trực chuẩn cùng đơn vị. Khi A là gốc, B = (c,0), AB = c > 0, AC = b, ta có C = (b cos A, ±b sin A). Hai dấu ứng với hai nửa mặt phẳng. Trong không gian thêm tọa độ cao **có dấu**. Chỉ đặt S = (0,0,h) khi gốc là chân đường cao của S.
4. Kiểm tra cấu hình ngược bằng độ dài, tích vô hướng và phương trình ban đầu. Dùng bình phương khoảng cách để giảm căn. Với hình dựng, nêu cách dựng, chứng minh thỏa đề, chứng minh đã xét hết và đếm số hình. Hình minh họa cần đúng tỉ lệ trục.

## Tam giác và dựng hình

Với a, b, c đối diện A, B, C, kiểm tra cả ba cạnh dương và tổng hai cạnh bất kỳ lớn hơn cạnh còn lại. Đặt s = (a+b+c)/2.

- Từ bình phương độ dài hiệu hai vectơ suy ra $a^2=b^2+c^2-2bc\cos A$. Trường hợp $A=90^\circ$ cho định lý Pythagore.
- Từ diện tích $S=bc\sin A/2=abc/(4R)$ suy ra $a/\sin A=b/\sin B=c/\sin C=2R$. Khi biết hai cạnh và góc không xen giữa, kiểm tra cả hai góc bù nhau và điều kiện tổng ba góc.
- $S=ah_a/2=rs=\sqrt{s(s-a)(s-b)(s-c)}$, với r và R là bán kính nội tiếp và ngoại tiếp. Thể tích chóp bằng diện tích đáy nhân chiều cao chia 3, lăng trụ bằng diện tích đáy nhân chiều cao. Phân biệt cạnh bên và chiều cao.

**Ví dụ.** Dựng tâm đường tròn qua A(0,0), B(6,0), C(2,4). Điểm cách đều hai đầu đoạn nằm trên đường trung trực. Trung trực AB đi qua H(3,0) nên x = 3. Trung trực AC đi qua K(1,2), có pháp tuyến (2,4), nên x + 2y = 5. Giao duy nhất O(3,1) thỏa $OA^2=OB^2=OC^2=10$. Vậy đường tròn có phương trình $(x-3)^2+(y-1)^2=10$.

## Vectơ, góc và khoảng cách

Đặt $u=B-A$, $v=C-A$. Đường thẳng qua A có dạng $X=A+tu$ với $u\ne 0$. Đường thẳng Oxy có pháp tuyến $(-u_y,u_x)$. Mặt phẳng Oxyz qua A, B, C không thẳng hàng có pháp tuyến $n=u\times v$. Cả hai trường hợp đều viết được $n\cdot X+d=0$, $d=-n\cdot A$.

- Tích vô hướng $u\cdot v=\sum_i u_iv_i=\|u\|\|v\|\cos\theta$. Tích có hướng trong Oxyz là $(u_yv_z-u_zv_y,u_zv_x-u_xv_z,u_xv_y-u_yv_x)$. Độ lớn bằng diện tích hình bình hành. Tứ diện ABCD có $V=|(u\times v)\cdot(D-A)|/6$.
- Hai hướng khác 0 vuông góc khi tích vô hướng bằng 0. Hai hướng cùng phương khi tỉ lệ, tương đương tích có hướng bằng 0 trong không gian. Kiểm tra thêm điểm chung để phân biệt trùng và song song. Đường thẳng có $u\cdot n=0$ thì song song hoặc nằm trong mặt phẳng, tùy A có thuộc mặt phẳng hay không.
- Góc giữa vectơ thuộc $[0,\pi]$. Góc nhỏ giữa hai đường hoặc hai mặt dùng trị tuyệt đối của cosin giữa hai chỉ phương hoặc hai pháp tuyến tương ứng. Góc đường–mặt có $\sin\alpha=|u\cdot n|/(\|u\|\|n\|)$. Góc nhị diện xác định bởi hai **nửa** mặt phẳng có thể tù, cần chọn đúng hai tia trong thiết diện vuông góc với cạnh.
- Chân H từ P xuống đường hoặc mặt $n\cdot X+d=0$ có $H=P-\frac{n\cdot P+d}{n\cdot n}n$. Khoảng cách bằng PH, ảnh đối xứng $P'=2H-P$. Với đường AB dùng $H=A+tu$, $t=(P-A)\cdot u/(u\cdot u)$. Muốn khoảng cách tới **đoạn** AB phải chặn t trong [0,1].
- Khoảng cách giữa hai đường có điểm A, B và hướng u, v bằng $|(B-A)\cdot(u\times v)|/\|u\times v\|$ khi hai hướng không cùng phương. Nếu cùng phương, tính khoảng cách từ B đến đường thứ nhất.

**Ví dụ Oxyz.** Cho chóp S.ABC với A(0,0,0), B(2,0,0), C(0,3,0), S(1,1,4). Đáy vuông tại A, diện tích 3. Chân đường cao H(1,1,0) cho SH = 4. Thể tích $3\cdot4/3=4$ đơn vị khối. Đối chiếu bằng định thức có trị tuyệt đối 24 rồi chia 6.

## Đường tròn, mặt cầu và conic

Đường tròn hoặc mặt cầu tâm I thỏa $\sum_i(x_i-I_i)^2=R^2$. Hoàn thành bình phương, xét $R^2>0$ trước khi kết luận. Trừ hai phương trình cách đều để triệt tiêu ẩn bậc hai và tìm tâm. Kiểm số giao điểm với đường thẳng hoặc mặt phẳng bằng cách so sánh khoảng cách từ tâm với R. Mặt phẳng cách tâm cầu một đoạn h < R cắt cầu theo đường tròn bán kính $\sqrt{R^2-h^2}$.

| Dạng chính tắc trong Oxy | Điều kiện | Kiểm tra tiêu điểm |
| --- | --- | --- |
| Elip $x^2/a^2+y^2/b^2=1$ | a > b > 0 | $F_{1,2}=(\pm\sqrt{a^2-b^2},0)$, tổng hai khoảng cách bằng 2a |
| Hypebol $x^2/a^2-y^2/b^2=1$ | a, b > 0 | $F_{1,2}=(\pm\sqrt{a^2+b^2},0)$, trị tuyệt đối hiệu bằng 2a |
| Parabol $y^2=2px$ | p > 0 | $F=(p/2,0)$, đường chuẩn $x=-p/2$ |

Đổi gốc, đổi trục hoặc xoay hệ trực chuẩn trước khi dùng các dạng trên nếu cần.

## Công cụ

Từ thư mục `mathkit`, dùng Python trong `.venv`. Nhập tọa độ bằng số nguyên, Fraction hoặc biểu thức SymPy thực chính xác. Dữ liệu đo có sai số phải xử lý riêng. Các hàm từ chối số thực dấu phẩy động, chuỗi, tham số chưa xác định và cấu hình không đủ điều kiện. Nếu đề cho phép hình suy biến, xét riêng bằng tay.

```python
from lizmath import geometry as g

a, b, c, s = (0, 0, 0), (2, 0, 0), (0, 3, 0), (1, 1, 4)
n, d = g.equation(a, b, c)
h = g.project(s, n, d)
assert g.dot(h, n) + d == 0
assert g.volume(a, b, c, s) == g.area(a, b, c)*g.distance(s, h)/3 == 4
assert g.circumsphere((0, 0), (6, 0), (2, 4)) == ((3, 1), 10)
g.draw_circumcircle("../out/math/circumcircle.png")
```

- `equation(A,B)` cho đường Oxy, `equation(A,B,C)` cho mặt phẳng Oxyz. Dùng `project(P,n,d,reflect=True)` cho ảnh đối xứng. `project_line(P,A,B)` chiếu lên đường thẳng vô hạn.
- `angle(u,v)`, `angle(u,v,unoriented=True)` và `line_plane_angle(u,n)` trả radian. `cross(u,v)` và `line_distance(A,u,B,v)` dùng trong Oxyz.
- `circumsphere(*points)` nhận ba điểm Oxy hoặc bốn điểm Oxyz, trả tâm và **bình phương** bán kính. `conic_residual(P,kind,a,b)` bằng 0 nếu P thuộc conic. Dùng `"ellipse"`, `"hyperbola"` hoặc `"parabola"` với a = p và bỏ b.
- `draw_circumcircle(path)` xuất PNG cho ví dụ cố định ở trên. Không suy kết luận tổng quát từ phép thử số hoặc hình vẽ.
