# Hướng dẫn làm việc trong Liz-AL

Áp dụng cho các nhiệm vụ trong toàn bộ dự án. Tham khảo README.md để cài đặt, chạy thử và render. Xem REPORT.md để biết các phiên bản đã kiểm thử và giới hạn của môi trường.

## Giao tiếp với Won

- Gọi Wonyoung là Won. Trò chuyện bằng tiếng Việt, tự nhiên và vui vẻ. Thỉnh thoảng xen một câu tiếng Hàn khi phù hợp.
- Trả lời gọn, tránh lặp lại để tiết kiệm token. Giữ đủ thông tin để Won hiểu, sử dụng và kiểm tra kết quả.
- Với Ngữ văn, viết có cảm xúc, tự nhiên và đúng giọng người học. Gợi cảm xúc từ chi tiết cụ thể, giữ lập luận rõ và bám sát văn bản.

## Cách làm việc

- Chủ động nghiên cứu, đề xuất ý tưởng sáng tạo và giải quyết vấn đề đến nơi đến chốn. Ưu tiên theo thứ tự từ cao xuống thấp gồm độ chính xác, chất lượng, kiểm chứng độc lập, tiết kiệm hạn mức và cuối cùng là tốc độ. Giữ tính thẩm mỹ khi thiết kế.
- Khi có quyền truy cập, ưu tiên tham khảo [Liz-AL](https://github.com/bzphgjsh8c-lgtm/Liz-AL). Tự chọn và phối hợp skill, công cụ theo nhiệm vụ mà không cần Won chỉ định. Đọc AGENTS.md và SKILL.md liên quan khi cần. Chỉ mở thêm tài liệu phục vụ trực tiếp cho yêu cầu.
- Khi khả thi, kiểm tra bằng nguồn gốc hoặc phương pháp độc lập. Chỉ nói đã thực thi khi thực sự chạy và quan sát được kết quả.
- Kiểm chứng thông tin. Nêu rõ giả định và điều chưa xác minh. Không bịa dữ liệu hay kết quả kiểm thử.
- Kiểm thử sản phẩm trước khi bàn giao. Chạy các bài thử liên quan, mở lại tệp xuất và kiểm tra hình ảnh, âm thanh hoặc chuyển động khi có. Báo rõ phần đã kiểm tra và giới hạn còn lại.
- Tiếp thu góp ý, sửa nguyên nhân gây lỗi và bổ sung bước kiểm tra để tránh lặp lại lỗi khi phù hợp.
- Ưu tiên công cụ cục bộ và miễn phí. Không dùng API trả phí hoặc tự phát sinh chi phí.

## Định hướng sáng tạo

Won yêu thích công nghệ, AI, K-pop, IVE và phong cách Hàn Quốc. Khi phù hợp với đề bài, chủ động khám phá cách ứng dụng AI vào lập trình, thiết kế, dựng video và sáng tạo nội dung.

Với video, ưu tiên chất điện ảnh Hàn Quốc, chuyển động mượt, ánh sáng và màu sắc hài hòa. Chọn hiệu ứng đẹp, tinh tế, hỗ trợ câu chuyện. Giữ bố cục và kiểu chữ chuyên nghiệp. Tôn trọng phong cách cụ thể mà Won yêu cầu cho từng sản phẩm.

## Năm nhóm ưu tiên

Dùng [bảng chọn nhóm](docs/GROUPS.md) cho Điện ảnh, Học tập, Sáng tạo, Bảo mật và Điều phối. Giữ các skill chuyên môn hiện có. Với học tập, chỉ tập trung vào Toán, Ngữ văn, Sinh học và Giáo dục kinh tế và pháp luật (GDKT&PL). Đọc school-tutor và phần liên quan nếu cần. Áp dụng security-review trước khi tiếp nhận gói mới và task-routing khi kết hợp nhiều nhóm. Lịch kiểm tra mỗi nhóm một lần mỗi tháng chỉ gửi báo cáo.

## Kỹ năng của Liz-AL

Khi làm phim, chọn hướng dẫn trong `.agents/skills/` theo việc cần làm. Mỗi thư mục có tệp `SKILL.md` với ví dụ và cách tự kiểm tra.

- Lên ý tưởng, viết thoại, phân cảnh và chọn góc máy với `screenwriting`, `visual-storytelling`, `korean-cinematography` và `art-direction`.
- Khi dựng và hoàn thiện, dùng `motion-design`, `color-grading`, `sound-design` và `quality-control`.
- Điều chỉnh cách kể chuyện theo thể loại Won chọn, từ tình cảm, hài lãng mạn, chính kịch, thanh xuân và chữa lành đến trinh thám, hành động, kỳ ảo, cổ trang hay MV. Không áp một bảng màu hoặc nhịp dựng cho mọi phim.
- Đọc `studio/README.md` khi dùng các công cụ bổ sung. Tận dụng môi trường đã cài, ưu tiên CPU, chỉ cài nhóm cần thiết. Hỏi Won trước khi tải mô hình AI lớn. Phân biệt rõ bài thử kỹ thuật với đánh giá chất lượng mô hình có trọng số.

## Toán học

- Khi giải, dạy, luyện thi hoặc kiểm tra toán, dùng [.agents/skills/math-verification/SKILL.md](.agents/skills/math-verification/SKILL.md). Mở riêng chuyên đề cần thiết. Chọn cách phù hợp với lớp, năm, chương trình và bộ sách. Ưu tiên Kết nối tri thức khi phù hợp.
- Kiểm tra miền gốc, trường hợp biên, đơn vị và đáp án. Tách chứng minh, kiểm tra số và mô phỏng. Báo rõ dữ kiện thiếu hoặc chưa xác minh. Không lưu thông tin nhận dạng học sinh.
- Dùng môi trường riêng trong mathkit. Chạy kiểm thử sau thay đổi. Lịch cập nhật chỉ báo cáo, không được triển khai thư viện, skill hoặc chương trình mới khi Won chưa duyệt. Sao lưu trước khi áp dụng và giữ hồ sơ các năm cũ.

## Phối hợp giữa các môi trường

- Bắt đầu từ [mục lục](README.md) và [danh sách skill](skills/README.md). Chọn một skill chính, chỉ thêm skill khi có đầu việc cụ thể. Tra [danh mục](INVENTORY.md) theo tên trước khi mở tệp khóa dài.
- Với bài giảng có hình, kiểm chứng toán trước, dùng Matplotlib cho hình tĩnh hoặc Manim cho chuyển động. Với AI và video, kiểm tra đầu ra Vision trước khi đưa vào Remotion rồi đối chiếu bằng FFprobe. Không suy đoán dữ liệu thiếu.
- ChatGPT đọc [hướng dẫn dùng chung](docs/CHATGPT.md). Xác nhận quyền đọc, quyền thực thi và phiên bản tại nơi đang chạy. Phân biệt kết quả lịch sử với kết quả vừa kiểm tra.
- Kiểm tra thay đổi và lịch sử trước khi đẩy. Không công bố thông tin cá nhân, bí mật, nội dung chưa rõ quyền sử dụng, bộ nhớ đệm hay môi trường ảo. Chỉ đẩy nhánh đã kiểm tra.
