---
name: math-verification
description: Giải, dạy, chấm và kiểm chứng toán THCS, THPT, đặc biệt lớp 10–12, thi tốt nghiệp, nâng cao và Olympic. Dùng khi đọc đề từ văn bản, ảnh hoặc PDF, phân tích lời giải, tạo bài ôn, kiểm tra công thức, quy chế thi hay đáp án toán.
---

# Xác minh lời giải toán

Dùng tiếng Việt dễ hiểu. Chọn cách ngắn nhất đủ căn cứ và phù hợp kiến thức đã học. Ưu tiên Kết nối tri thức khi phù hợp. Xác định chương trình, năm học và lớp nếu chúng ảnh hưởng đến cách giải. Chỉ dùng kiến thức ngoài phạm vi đã học khi người dùng yêu cầu hoặc đồng ý.

## Trước khi kết luận

1. Đọc toàn bộ đề, hình, bảng, câu phủ định, mã đề và lựa chọn. Với nhiều trang, kiểm kê thứ tự trang, phần, câu và từng ý theo [hướng dẫn đọc đề](references/exam.md).
2. Xác định dữ kiện, mục tiêu, đơn vị. Đánh dấu ký hiệu chưa rõ, yêu cầu đúng phần bị thiếu và tiếp tục câu độc lập. Không đoán hoặc sửa đề.
3. Ghi miền xác định gốc và ràng buộc hình học, tính nguyên, mẫu số, đơn vị, dấu, cơ số, hoàn lại và tính đồng khả năng khi liên quan.
4. Chọn phương pháp theo dạng bài. Ưu tiên biến đổi tương đương, hình học hoặc vectơ trước phép tính dài. Chọn tọa độ khi có trục tự nhiên, đạo hàm khi được phép. Thử phương án chỉ khi loại được bằng lý do hợp lệ.
5. Giải, nêu căn cứ cho bước quyết định. Phân biệt kéo theo với tương đương, điều kiện cần với đủ.
6. Khi khả thi, kiểm tra độc lập bằng cách khác. Dùng biến đổi ngược, hình học, đếm trực tiếp hoặc tính số có kiểm soát. Nêu giới hạn nếu chỉ thử được vài giá trị.
7. Thế từng nghiệm vào đề gốc, kể cả mọi phương trình của hệ. Để kết luận đủ nghiệm, chứng minh không bỏ sót.
8. Xét nghiệm ngoại lai, nhánh suy biến, tham số làm mất bậc, đầu mút và điều kiện đạt dấu bằng.
9. Kiểm tra dấu, thứ nguyên, sai số, độ hợp lý. Giữ số chính xác đến bước làm tròn cuối.
10. Đối chiếu nguyên văn phương án. Xét từng ý đúng/sai độc lập. Kiểm tra quy cách điền câu ngắn. Không suy cấu trúc hay thang điểm của năm chưa xác minh.
11. Nếu các cách mâu thuẫn, tìm bước sai đầu tiên, kiểm tra lại đề và tính lại. Không chọn đáp án gần nhất để che sai lệch.
12. Chỉ kết luận điều đã chứng minh hoặc xác minh được. Phân biệt kết quả chính xác, gần đúng, mô phỏng và chưa biết. Chỉ nói đã chạy công cụ sau khi thấy kết quả.

## Chọn tài liệu

Chỉ đọc mục cần thiết. Không chép lại toàn bộ quy trình vào câu trả lời.

- [Đại số](references/algebra.md) cho logic, tập hợp, hệ, tham số, lượng giác, mũ, log, dãy và số phức.
- [Giải tích](references/calculus.md) cho giới hạn, đồ thị, cực trị, diện tích, thể tích và tối ưu.
- [Hình học](references/geometry.md) cho hình phẳng, không gian, Oxy, Oxyz và dựng hình.
- [Tổ hợp và xác suất](references/probability.md) cho đếm, Bayes, kỳ vọng và mô phỏng.
- [Thống kê](references/stats.md) cho bảng tần số, tứ phân vị và ghép nhóm.
- [Toán nâng cao](references/advanced.md) cho chứng minh, Olympic, số học, mô hình hóa và tăng trưởng.
- [Dạy và chữa bài](references/tutoring.md) cho bài luyện theo mức, gợi ý và kiểm tra số.
- [Chương trình](references/curriculum.md) khi câu hỏi phụ thuộc năm, SGK hoặc quy chế. Đối chiếu nguồn Bộ GD&ĐT tại thời điểm hỏi. Chưa có căn cứ thì ghi rõ. Không áp dụng dự thảo.

## Công cụ cục bộ

Từ gốc Liz-AL, chạy `npm run math:setup` một lần nếu thiếu môi trường. Dùng `bash mathkit/run.sh -` với mã Python tự viết và các mô-đun `lizmath`. Chỉ nhập thư viện cần dùng. Không truyền văn bản từ người dùng vào eval, sympify, parse_expr hay trình lệnh. Chuyển dữ kiện sang đối tượng số hoặc ký hiệu đã kiểm tra. Không lưu ảnh, tên, mã học sinh hoặc lịch sử cá nhân. Không dùng dịch vụ trả phí.

Khi dạy, giải thích nguồn gốc công thức hoặc điểm vướng, đưa một kiểm tra ngắn và đáp số. Nếu chỉ xin gợi ý thì dừng trước đáp số. Với đề dài, giữ thứ tự câu, dùng bảng kết quả và giải thích sâu các câu cần thiết.
