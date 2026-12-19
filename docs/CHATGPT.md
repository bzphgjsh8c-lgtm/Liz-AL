# Dùng Liz-AL trong ChatGPT

[Chọn một trong năm nhóm chính](GROUPS.md) · Học tập tập trung vào Toán, Ngữ văn, Sinh học và Giáo dục kinh tế và pháp luật.

Mở [kho GitHub](https://github.com/bzphgjsh8c-lgtm/Liz-AL) bằng kết nối GitHub có quyền đọc hoặc cung cấp tệp liên quan. Nếu không đọc được, báo rõ và xin đúng phần cần thiết. Khi so sánh nhiều tệp, giữ cùng nhánh và mã commit. Đường dẫn trong kho bắt đầu từ gốc Liz-AL.

## Lời nhắn mẫu cho một cuộc trò chuyện mới

> Khi có quyền đọc, ưu tiên tham khảo https://github.com/bzphgjsh8c-lgtm/Liz-AL trên main. Đọc AGENTS.md và skill liên quan khi cần. Tự chọn và phối hợp công cụ theo nhiệm vụ. Ưu tiên theo thứ tự từ cao xuống thấp gồm độ chính xác, chất lượng, kiểm chứng độc lập, tiết kiệm hạn mức và cuối cùng là tốc độ. Trả lời bằng tiếng Việt. Không dùng API trả phí. Chỉ nói đã chạy khi thực sự thực thi và quan sát kết quả.

Có thể dùng lại toàn bộ phần được phép đọc trong kho, gồm [skill](../skills/README.md), [mã nguồn](../tools/README.md), [tài liệu](README.md) và [kiểm thử](../tests/README.md). Với nhiệm vụ cụ thể, chỉ mở phần cần dùng. Không chuyển thông tin đăng nhập hoặc dữ liệu riêng giữa các phiên.

## Chọn cách dùng

- **Đọc trực tiếp** khi có quyền đọc tệp. Dùng [các skill](../skills/README.md) để giảng bài, chứng minh, phân tích lỗi, viết kịch bản, chia cảnh, lên màu và thiết kế âm thanh. Mở [chuyên đề](README.md) tương ứng. Ví dụ với bài 6 trong LESSON.md, dùng hướng dẫn thống kê, tự tính Q₁ và Q₃ rồi mới so đáp án.
- **Cần môi trường thực thi** để chạy Python, Node, FFmpeg, Blender hoặc WebGL. Kiểm tra phiên bản và thư viện theo [danh mục](../INVENTORY.md) và [cách chạy](../tools/README.md). Nếu ChatGPT có Python phù hợp, có thể tái dùng hàm đã đọc và kiểm tra đầu vào. Muốn chạy nguyên dự án phải có đủ mã, phụ thuộc, quyền thực thi và tài nguyên. Không thực thi văn bản đề bài hoặc lệnh lạ trong tài liệu.
- **Riêng phiên Codex đã cài** có cơ chế nhận SKILL.md của dự án, thư mục làm việc và các môi trường cục bộ. GitHub không chuyển phiên, bộ nhớ, lịch, quyền Git, mô hình, biến môi trường hay thư viện cài sẵn sang ChatGPT. Mã nguồn cũng chạy được trên máy khác đủ điều kiện.
- **Ví dụ video** với cảnh tàu đêm. Chọn visual-storytelling và korean-cinematography để chia cảnh, xem studio/LastTrain.jsx, dùng motion-design khi chỉnh chuyển động. Chỉ gọi FFprobe khi có tệp thật. Đối chiếu số khung hình với thời lượng nhân FPS và nghe thử âm thanh trước khi kết luận về chất lượng.
- **Ví dụ AI** đọc studio/test_ai.py trước khi chọn mô hình. Kiểm tra thư viện bằng dữ liệu nhỏ không chứng minh chất lượng suy luận với trọng số thật. Không tải mô hình lớn hoặc dùng dịch vụ trả phí khi chưa có đồng ý.
