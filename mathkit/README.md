# Math Verification cho Liz-AL

[Skill Codex](../.agents/skills/math-verification/SKILL.md) · [Đề tự luyện](LESSON.md) · [Báo cáo và giới hạn](REPORT.md) · [Danh mục nguồn](curriculum/sources.json)

Dùng cho Toán lớp 6–12, trọng tâm lớp 10–12 và thi tốt nghiệp. Codex đọc đề, chọn cách giải, trình bày và kiểm tra theo 12 bước. Các hàm Python kiểm tra từng phép tính và từng dạng lập luận đã định nghĩa. Một hàm trả về `None` hoặc từ chối đầu vào chưa đủ căn cứ để kết luận bài toán vô nghiệm.

## Chạy lần đầu

Mở gốc Liz-AL trong Codex. Nếu phiên hiện tại chưa thấy skill mới, mở phiên mới tại cùng thư mục. Có thể gọi trực tiếp bằng `$math-verification`. Ví dụ “Giải câu 6 trong mathkit/LESSON.md theo lớp 12, giải thích vị trí hai tứ phân vị và chỉ ra lỗi làm tròn”. Với đề thật hãy kèm đủ trang và mã đề, che tên và số báo danh.

Trên Linux cần Bash, Git, [uv](https://docs.astral.sh/uv/) và Python 3.12. uv có thể chuẩn bị Python 3.12 khi cần. Cần Poppler với `pdfinfo`, `pdftoppm` để đọc PDF và chạy đủ kiểm thử. Bộ kiểm tra cập nhật cần Python hệ thống 3.11 trở lên, curl hỗ trợ write-out stderr và mạng HTTPS. Các lệnh npm dưới đây chỉ gọi script cục bộ. Không cần cài gói video để học toán.

```bash
npm run math:setup
npm run math -- plan optimization 10 --form short
npm run math -- practice probability 2 --answer
npm run math:test
bash mathkit/run.sh demo.py
```

Không có npm thì dùng `bash mathkit/run.sh setup`, `bash mathkit/run.sh -m lizmath --help` và `bash mathkit/run.sh bench.py`. Môi trường `mathkit/.venv` tách khỏi Studio, Vision và Manim. `uv.lock` khóa phiên bản, nguồn PyPI và mã băm. Chỉ dùng wheel, không biên dịch gói từ mã nguồn. Chạy đơn luồng BLAS, Matplotlib Agg, không cần GPU, mô hình AI hoặc khóa API. Khi cài xong có thể chạy bài toán ngoại tuyến. Tránh đặt biến môi trường uv trỏ sang kho gói bên thứ ba.

## Chọn cách giải và kiểm chứng

- `plan` nhận một trong 16 chủ đề được liệt kê bằng `npm run math -- plan --help`, lớp 6–12 và dạng written, mcq, tf hoặc short. Chỉ bật `--advanced` khi được yêu cầu. Việc nhận dạng đề tự do do Codex thực hiện. Kiểm tra lại phạm vi kiến thức thực học.
- `practice` có ba mức cho từng dạng equation, probability và optimization. Bỏ `--answer` để chỉ nhận gợi ý. Với chủ đề khác dùng quy trình [chữa bài và ra đề tương tự](../.agents/skills/math-verification/references/tutoring.md).
- `run.sh` chuyển thư mục làm việc vào mathkit. Chỉ chạy mã do người giải viết sau khi kiểm tra dữ kiện. Không đưa đề vào hàm thực thi mã hoặc bộ phân tích biểu thức. Không lưu thông tin cá nhân.

```bash
bash mathkit/run.sh - <<'PY'
import sympy as s
from lizmath.algebra import audit_roots
from lizmath.probability import Draw
from lizmath.curriculum import exam_format
x = s.Symbol("x", real=True)
print(audit_roots(s.sqrt(x+6), x, x, [-2, 3]))
draw = Draw(7, 3, 3, 1)
print(draw.exact(), draw.enumerate(), draw.monte_carlo(seed=18))
print(exam_format(2026, "2018"))
PY
```

Phương trình nhận 3, loại −2. Cần chứng minh không mất nghiệm bằng điều kiện và các bước biến đổi. Hai cách đếm cho 18/35. Dòng mô phỏng chỉ ước lượng xác suất.

| Mô-đun trong lizmath | Chức năng và điểm cần lưu ý |
|---|---|
| algebra, calculus | Thế vào đề gốc, xét tham số bậc hai, dãy số, kiểm tra nguyên hàm, diện tích và cực trị. Truyền miền gốc trước khi khử mẫu. Các phép xác nhận đầy đủ có phạm vi giới hạn. |
| geometry, plots | Hình học Oxy và Oxyz, góc, khoảng cách, hình chiếu, conic chính tắc, dựng đường tròn và vẽ phân thức. Truyền riêng tử và mẫu gốc. |
| probability, stats | Bảng biến cố, Bayes, tổ hợp, mô phỏng có hạt giống, mômen, tứ phân vị, phương sai với mẫu số n, nội suy số liệu ghép nhóm. |
| numeric, advanced | Kiểm tra hệ thực, tăng độ chính xác, quy nạp đa thức, tổng bình phương, đếm, phản ví dụ logic, mô hình tăng trưởng và pha trộn. |
| documents, exam | Xem từng trang ảnh/PDF, cảnh báo ảnh mờ, đối chiếu mã câu và dữ kiện, chấm từ đáp án đã xác minh, làm tròn một lần. [Giới hạn và ví dụ](../.agents/skills/math-verification/references/exam.md). |
| curriculum, guide | Ghi ngữ cảnh lớp, sách, chương trình và năm. Dữ liệu thi không có thì từ chối suy đoán. Hướng dẫn chọn cách giải và bài luyện. |

![Ví dụ đường trung trực và tâm đường tròn](../out/math/circumcircle.png)

## Cập nhật an toàn

[Danh mục chung](../updates.json) đăng ký skill đầu tiên. Các dự án uv khác có thể đăng ký nếu dùng cùng giao diện kiểm thử. Chạy từ gốc một checkout Git sạch. Bản ZIP không có lịch sử Git nên không đủ để so Git hoặc sao lưu bằng bundle.

```bash
python3 scripts/updates.py check math-verification
npm run math:check -- --rehearse
```

- Lệnh đầu kiểm tra nhánh main, thẻ `math-verification-vX.Y.Z`, nguồn Bộ GD&ĐT, CSDL pháp luật, Cổng Chính phủ, phiên bản ổn định trong giới hạn pyproject và khuyến cáo bảo mật PyPI. Mã chạy từ checkout hiện tại. Không tải về chạy mã skill từ nhánh mới. Khi khác main, so riêng các tệp của skill và mathkit.
- Tệp PDF đối chiếu SHA-256 của byte gốc. Các trang Chính phủ đối chiếu phần văn bản và liên kết đã chọn. Một thay đổi chỉ là tín hiệu để đọc lại. Kiểm tra hướng dẫn đúng năm tại [Bộ GD&ĐT](https://moet.gov.vn/) và [CSDL pháp luật](https://vbpl.vn/bogiaoducdaotao/Pages/home.aspx), phân biệt bản ký và dự thảo. Theo [quy trình chương trình](../.agents/skills/math-verification/references/curriculum.md), lập hồ sơ nháp và dùng `diff_profiles` để so phần thêm, bớt, sửa. Không thay mốc, hồ sơ hay áp quy chế mới khi chưa được duyệt.
- Khi khóa thay đổi, tạo hai bản sao tạm, kiểm tra phụ thuộc và chạy cùng bộ pytest trên từng môi trường. Nếu gói mới có cảnh báo, bị thu hồi hoặc không kiểm tra được thì dừng thử gói đó. Cờ `--rehearse` diễn tập cả khi khóa giữ nguyên. Môi trường ảo cô lập thư viện, không cách ly mã độc như máy ảo. Chỉ chạy mã nguồn đã tin cậy.
- Đọc `out/updates/math-verification/<UTC>/report.json` cùng candidate.lock và nhật ký nếu có. Mã thoát 0 cho biết quy trình chạy được, vẫn cần đọc risks, unknown và kiểm tra nguồn. Xem thay đổi từng ca, thời gian, RAM, bảo mật và chi phí. Lịch chỉ báo cáo. Nếu không có tác vụ tự động, đặt một lịch hằng tháng vào ngày 21 trong trình lập lịch của máy, thư mục làm việc là gốc Liz-AL, lệnh là `python3 scripts/updates.py check math-verification`. Tránh đặt hai lịch.
- Trước khi đưa bản đã duyệt vào dùng, sao lưu bản ổn định đã commit. Đối chiếu nội dung và mã băm tệp khóa với bản đã được duyệt. Dùng nhánh riêng để áp đúng thay đổi, chạy setup, test và kiểm tra lại. Nếu có khác biệt ngoài phần được duyệt, dừng và báo lại.

### Sao lưu và khôi phục

```bash
python3 scripts/updates.py backup math-verification
# Thay đường dẫn bằng stable.bundle được in ở bước trên.
python3 scripts/updates.py restore /path/to/stable.bundle ../Liz-AL-restored
cd ../Liz-AL-restored
npm run math:setup
npm run math:test
```

Giữ cùng nhau stable.bundle và stable.txt trong vùng lưu trữ tin cậy. Đối chiếu commit với bản đã duyệt. Bản sao gồm HEAD và lịch sử Git đi tới HEAD, không gồm môi trường ảo, tệp bị bỏ qua hay thay đổi chưa commit. Giữ bản sao ngoài máy nếu cần chống mất máy. Phục hồi vào thư mục mới, kiểm tra SHA và dùng checkout đó sau khi xác nhận. Không ghi đè thư mục đang dùng, không tự đổi main. Nếu cần dùng lại các công cụ sáng tạo, làm theo hướng dẫn cài riêng trong README gốc.
