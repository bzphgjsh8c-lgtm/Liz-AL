---
name: korean-cinematography
description: Lên phương án quay hoặc dựng máy ảo cho phim và MV mang cảm hứng điện ảnh Hàn Quốc. Dùng khi cần bố trí diễn viên, chọn góc máy, tiêu cự, chuyển động, ánh sáng và kiểm tra cảnh trong Blender hay footage thật.
---

# Quay phim theo cảm xúc và không gian

## Quyết định trước khi đặt máy

- Xác định điểm nhìn của cảnh và khoảnh khắc khiến khán giả đổi cảm xúc. Chọn hai hoặc ba chi tiết đời sống có căn cứ theo địa điểm, mùa và thời đại. Với cổ trang, kiểm tra nguồn về kiến trúc và tập tục trước khi khẳng định độ chính xác.
- Vẽ sơ đồ từ trên xuống gồm vị trí người, hướng nhìn, lối ra vào, trục hành động và nguồn sáng. Sắp chuyển động của nhân vật trước khi chọn đường máy.
- Chọn khoảng cách máy theo phối cảnh mong muốn. Từ đó chọn tiêu cự để lấy đúng cỡ cảnh. Ghi kích thước cảm biến hoặc tiêu cự quy đổi. Khi đổi từ ngang sang dọc, thử lại vị trí chủ thể và khoảng nhìn.
- Ghi một dòng cho mỗi cú máy gồm cỡ cảnh, vị trí, chuyển động, điểm lấy nét đầu và cuối, nguồn sáng và dấu hiệu cắt. Chỉ chuyển động khi có thứ cần hé lộ, theo dõi hoặc nhấn mạnh.

## Ba cách quay một hành lang chung cư

Các tiêu cự dưới đây giả định cảm biến ngang 36 mm. Hiệu chỉnh theo bối cảnh thực.

| Sắc thái | Dàn cảnh và máy | Ánh sáng, điểm dừng |
| --- | --- | --- |
| Tình cảm | Máy ngang mắt, 50 mm. Giữ khung hai người cách nhau bởi mép cửa thang máy. Khi một người chặn cửa, tiến chậm đến khi cả hai chung khung. | Đèn trần trong thang máy và ánh hắt mềm từ hành lang. Giữ nét trên người nhận ra cử chỉ ấy. |
| Chính kịch gia đình | 35 mm, máy tĩnh nhìn qua cửa bếp. Một người ở tiền cảnh, người con xách vali đi ngang cuối hành lang. | Ánh sáng bếp ấm, cuối hành lang dịu hơn. Giữ thêm một nhịp sau khi vali khuất. |
| Hành động | 28 mm, góc rộng xác lập khoảng cách đến cầu thang. Theo ngang nhân vật qua hai cột. Cắt khi cột che khung rồi trả về góc rộng. | Dùng đèn tầng làm mốc phương hướng. Giữ hướng chạy nhất quán qua điểm cắt. |

## Kiểm tra tại hiện trường hoặc trong Blender

- Đối chiếu độ sáng ở vùng da, cửa sổ và chi tiết quan trọng bằng waveform hoặc histogram. Kiểm tra màu dưới nguồn sáng pha trộn. Giữ một ảnh tham chiếu trước khi chỉnh màu.
- Với máy ảo, thử khung đầu, giữa, cuối và đoạn đi sát vật cản. Kiểm tra đường cong vận tốc, va chạm, nhảy nét và các vật bị cắt bởi mặt phẳng gần.
- Xem bản thử ở đúng tốc độ phát, gồm cả chuyển động nhanh. Nếu giật, xem lại độ dịch chuyển mỗi khung và nhòe chuyển động. Nếu chưa quay hoặc render, ghi rõ đây là phương án dự kiến.

## Ánh sáng sau mưa · Một nguồn sáng có lý do cho mỗi vùng

Trong *Sau cơn mưa*, thử chọn cửa tiệm làm nguồn ấm, bầu trời chạng vạng làm nguồn lạnh. Vẽ mũi tên từ tiệm tới hai nhân vật trên sơ đồ mặt bằng. Khi đổi góc máy, giữ đèn ở cùng vị trí trong phố. Ánh sáng có thể đổi bên trong khung hình.

1. **Tách từng nguồn.** Khóa phơi sáng và cân bằng trắng. Thử riêng ánh trời để thấy nếp áo trong bóng, rồi bật đèn tiệm. Trong Blender, tăng kích thước đèn Area để bóng mềm hơn ở cùng khoảng cách. Kiểm tra lại độ sáng sau khi đổi kích thước. Với cảnh thật, thử tấm tản sáng hoặc hắt từ tường sáng màu.
2. **Dẫn mắt.** Đặt một dải sáng hẹp phía sau, lệch trục máy để giọt nước bắt sáng trên nền tối. Dịch dải sáng hoặc xoay ô từng chút cho tới khi vệt phản chiếu rời khỏi mắt nhân vật. Nếu mặt bị phẳng, thử một tấm đen bên tối để giảm ánh hắt.
3. **Đọc mặt đường.** Hạ máy để thử vệt sáng kéo dài trên đường ướt. Quan sát vệt dịch theo máy và bị ngắt bởi chỗ nhám. Giảm độ chói của phản xạ nếu nó lấn át cử chỉ chính.

**Thử nhanh.** So ba khung trước, dưới và sau khi đi qua đèn. Bật tắt từng nguồn ở khung giữa, xem bản xám thu nhỏ và chỉ ra chi tiết dẫn mắt. Nếu có ảnh tuyến tính, tỉ số độ chói 2∶1 trên hai mảng cùng chất liệu tương ứng một stop. Không lấy tỉ số trực tiếp từ mã màu của ảnh đã qua biến đổi hiển thị.
