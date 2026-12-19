# Mười bài tự luyện có kiểm chứng

Đề ngắn do Liz-AL biên soạn, không mô phỏng cấu trúc một kỳ thi cụ thể. Thử tự giải trước khi mở phần lời giải. [Bộ kiểm thử](tests/test_lesson.py) đối chiếu từng kết quả.

## Đề bài

1. **Chọn một đáp án.** Nghiệm thực của $\sqrt{2x+8}=x$ là A. $-3$, B. $2$, C. $4$ hay D. $5$?
2. **Tham số.** Tìm $m$ thực để $(m-1)x^2-2mx+m+1=0$ có đúng một nghiệm thực phân biệt.
3. **Đúng hay sai?** Từ tấm bìa vuông cạnh 18 cm, cắt bốn hình vuông cạnh $x$ ở bốn góc rồi gấp thành hộp không nắp. Với $0<x<9$, gọi thể tích theo cm³ là $V(x)$. Xét riêng từng ý. a) $V(2)=392$. b) $V'(3)=0$. c) Thể tích lớn nhất bằng 432. d) $V(4)>432$.
4. **Trả lời ngắn.** Tính khoảng cách từ $P(3,-1,2)$ đến mặt phẳng $2x-2y+z-5=0$, làm tròn đến hàng phần trăm.
5. **Bayes.** Chọn ngẫu nhiên một học sinh trong trường. Nhóm A chiếm 40%, nhóm B gồm các bạn còn lại. Tỉ lệ đi xe buýt trong A và B lần lượt là $3/4$ và $1/3$. Biết bạn được chọn đi xe buýt, xác suất bạn ấy thuộc A là bao nhiêu?
6. **Ghép nhóm.** Thời gian đọc sách theo phút có bốn lớp $[0,10)$, $[10,20)$, $[20,30)$, $[30,40)$ và tần số lần lượt 3, 7, 8, 2. Nội suy tuyến tính để ước lượng khoảng tứ phân vị, làm tròn hai chữ số thập phân.
7. **Diện tích.** Tính diện tích giữa hai đồ thị $y=x^3$ và $y=x$ trên $[-1,1]$.
8. **Tổ hợp nâng cao.** Có 8 ghế đánh số quanh bàn tròn. Chọn 3 ghế sao cho không có hai ghế kề nhau. Có bao nhiêu cách?
9. **Chứng minh.** Với hai số thực có tổng bằng 10, tìm giá trị nhỏ nhất của tổng bình phương và chỉ ra lúc đạt được.
10. **Tăng trưởng.** Một mô hình bắt đầu với 100 đơn vị. Mỗi kỳ giá trị tăng 10% rồi được thêm 20 đơn vị vào cuối kỳ. Tính giá trị sau ba kỳ.

<details>
<summary><strong>Mở lời giải và cách kiểm tra</strong></summary>

1. **C.** Cần $x\ge0$. Bình phương cho $(x-4)(x+2)=0$. Loại $-2$ vì sai dấu và thử $4$ được $\sqrt{16}=4$.
2. **$m=1$.** Tách $(x-1)((m-1)x-(m+1))=0$. Với $m=1$, thừa số sau bằng $-2$. Các $m$ khác cho thêm một nghiệm khác 1 vì $(m+1)-(m-1)=2$. Nếu dùng biệt thức, phải xét hệ số bậc hai bằng 0 trước.
3. **Đ, Đ, Đ, S.** Đáy có cạnh $18-2x$ nên $V=x(18-2x)^2$. Thay 2 được 392, thay 4 được 400. Đạo hàm $12(9-x)(3-x)$ đổi dấu từ dương sang âm tại 3. Kiểm tra độc lập bằng $432-V=4(12-x)(x-3)^2\ge0$, dấu bằng tại 3.
4. **1,67.** Lấy trị tuyệt đối khi thế vào phương trình và chia cho độ dài pháp tuyến, được $|6+2+2-5|/3=5/3$. Kiểm tra bằng hình chiếu $H=P-(5/9)(2,-2,1)$. Điểm H thuộc mặt phẳng và $PH=5/3$.
5. **$3/5$.** Với 100 phần bằng nhau để minh họa, A có 30 phần đi xe và B có 20 phần. Trong nhóm đi xe, A chiếm $30/(30+20)$. Mẫu số phải tính cả hai nhóm.
6. **13,39 phút.** Tần số tích lũy là 3, 10, 18, 20. Vị trí 5 thuộc lớp thứ hai, vị trí 15 thuộc lớp thứ ba. $Q_1=10+10(5-3)/7=90/7$ và $Q_3=20+10(15-10)/8=105/4$. Hiệu ước lượng là $375/28$ phút. Chỉ làm tròn sau phép trừ.
7. **$1/2$ đơn vị diện tích.** Hiệu đổi dấu ở 0. Dùng đối xứng, diện tích là $2\int_0^1(x-x^3)\,dx=1/2$. Tích phân trực tiếp trên toàn đoạn cho 0 vì hai miền triệt tiêu về dấu.
8. **16 cách.** Nếu không chọn ghế 1, chọn 3 ghế trong hàng 7 ghế, có $\binom{5}{3}=10$ cách. Nếu có ghế 1, loại ghế 2 và 8, còn $\binom{4}{2}=6$ cách. Trên một hàng, trừ lần lượt $0,1,\dots,k-1$ khỏi các chỉ số đã xếp tăng để bỏ khoảng trống bắt buộc. Kiểm tra bằng liệt kê cả cặp kề 8 và 1.
9. **50**, khi cả hai số bằng 5. Từ $2(x^2+y^2)-(x+y)^2=(x-y)^2\ge0$ suy ra cận dưới. Kiểm tra lại bằng $x^2+(10-x)^2=2(x-5)^2+50$.
10. **199,3 đơn vị.** Truy hồi $u_{n+1}=1{,}1u_n+20$ cho 130, 163 rồi 199,3. Kiểm tra bằng $100(1{,}1)^3+20(1+1{,}1+1{,}1^2)$. Khoản cuối chưa tăng trưởng.

</details>
