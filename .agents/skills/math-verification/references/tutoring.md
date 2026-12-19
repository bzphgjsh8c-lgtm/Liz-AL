# Dạy, chữa bài và tự kiểm tra

## Điều chỉnh lời giải

- **Nhận biết** — gọi tên dữ kiện, giải nghĩa ký hiệu, cho một ví dụ thay số và một kiểm tra đơn vị.
- **Thông hiểu** — giải thích tại sao công thức đúng. Ví dụ, hai bản sao ngược chiều của dãy cộng ghép thành các cặp cùng tổng nên $2S_n=n(u_1+u_n)$.
- **Vận dụng** — cho người học đặt biến, phát biểu miền và dự đoán dạng đáp số. Hỏi vì sao loại một nghiệm hoặc chọn đầu mút. Khi chữa bài, chỉ ra dòng đầu tiên mất tương đương, minh họa bằng phản ví dụ và sửa ngay tại dòng đó.
- **Nâng cao** — nêu rõ bổ đề, chứng minh đủ các trường hợp, thử biên và trường hợp đẳng thức. Chỉ bổ sung cách thứ hai dài hơn khi có giá trị học tập hoặc người học muốn.
- **Luyện công thức** — che phần kết quả, yêu cầu nêu điều kiện và tự dựng lại công thức. Sau đó đổi một giả thiết để người học nhận ra lúc công thức không còn đúng. Với bài tương tự, thay số rồi thay bản chất câu hỏi ở mức cao hơn. Không suy ra năng lực từ một lỗi riêng lẻ.

## Ví dụ chữa phương trình

Một bạn giải $\sqrt{x+6}=x$ được $x=3$ và $x=-2$. Bước bình phương chỉ cho điều kiện cần khi chưa xét dấu. Vì căn không âm, cần $x\ge0$. Khi ấy $x^2-x-6=0$ tương đương $(x-3)(x+2)=0$. Thế vào đề cho $3=3$ và $2\ne -2$. Chỉ nhận $3$. Đã đủ vì mọi nghiệm ban đầu đều phải là nghiệm của phương trình bậc hai.

Câu gợi ý trước khi chữa là “Vế trái có thể âm được không?”. Bài luyện gần là $\sqrt{x+12}=x$. Mức tiếp theo thay vế phải bằng $x-2$ để luyện việc xác định lại miền.

## Kiểm tra chéo

Chạy từ thư mục mathkit bằng Python của .venv. Các số đầu vào có nguồn gốc thập phân nên được đọc từ chuỗi qua Decimal hoặc Fraction. Đừng biến sai số nhị phân thành dữ liệu chính xác.

```python
from lizmath.numeric import check_linear, refine
from lizmath.guide import plan, practice
print(plan("optimization", 10, "short"))
print(practice("probability", 2))
print(check_linear([[2, 1], [1, -1]], [5, 1], [2, 1]))
print(refine(lambda m: m.quad(lambda x: 4/(1+x*x), [0, 1]), 30))
```

- `check_linear` chỉ so dư và lời giải số cho hệ vuông. Với hệ suy biến hoặc kém điều kiện, kết quả None yêu cầu quay lại khử đại số, so hạng và xét nghiệm chính xác.
- `refine` tính ở hai mức chính xác. Hai giá trị gần nhau không đảm bảo sai số được chặn. Tách khoảng tại điểm kỳ dị, kiểm tra hội tụ trước và dùng chứng minh hoặc khoảng kẹp khi cần.
- Với bài rào ba mặt ven sông dài $L$, $0<x<L/2$. Từ $A=x(L-2x)=L^2/8-2(x-L/4)^2$, diện tích lớn nhất là $L^2/8$ tại $x=L/4$. Kiểm tra bằng đạo hàm $A'=L-4x$ đổi dấu từ dương sang âm và giới hạn ở hai biên bằng 0. Nếu độ dài bắt buộc nguyên, xét lại miền rời rạc.
