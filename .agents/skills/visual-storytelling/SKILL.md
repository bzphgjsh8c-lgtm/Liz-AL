---
name: visual-storytelling
description: Chuyển kịch bản hoặc ý tưởng thành storyboard, phân cảnh, nhịp dựng và chuyển cảnh kể chuyện. Dùng khi cần truyền cảm xúc qua hình, kể chuyện không lời, dựng trailer, MV hoặc kiểm tra tính liên tục.
---

# Kể chuyện bằng hình ảnh

## Lập phân cảnh

1. Viết một câu mô tả điều khán giả hiểu ở đầu và cuối đoạn. Chọn người dẫn điểm nhìn. Đánh dấu khi khán giả biết nhiều hơn hoặc ít hơn người này.
2. Với từng cảnh quay, ghi mã, mốc đầu và cuối, điều mắt thấy trước, thông tin mới, hướng di chuyển và lý do cắt. Để chi tiết có thời gian được nhận ra trước khi cắt sang phản ứng.
3. Chọn một vật, cử chỉ hoặc hình dáng có thể trở lại với nghĩa khác. Trong MV, dùng một động tác lặp lại có biến đổi để nối hai không gian. Với phim thanh xuân, một chỗ trống ở bàn ăn có thể kể chuyện người bạn vừa chuyển trường.
4. Phân bổ nhịp theo giây rồi quy đổi từng **mốc** bằng `round(giây × fps)`. Dùng khoảng gồm khung đầu và loại khung cuối. Tính độ dài bằng hiệu hai mốc liên tiếp để tránh cộng dồn sai số. Lấy fps từ dự án đang dựng. Orbit và Vision có thể chạy ở tốc độ khác nhau.

## Ví dụ gốc · Chuyến xe cuối

Đoạn phim chữa lành không thoại. Một người từ bỏ ý định che mưa cho riêng mình để chia ô với người lạ.

| Mã | Giây | Khung ở 30 fps | Hình ảnh và điểm cắt |
| --- | --- | --- | --- |
| A | 0–2 | 0–59 | Toàn cảnh trạm xe. Người cầm ô ở trái, người ôm hộp đàn ở phải. Cắt khi nước bắt đầu nhỏ lên hộp. |
| B | 2–3,5 | 60–104 | Cận tay lau nước trên hộp đàn. Bóng chiếc ô lướt vào từ trái. |
| C | 3,5–6 | 105–179 | Trung cảnh chung. Ô nghiêng về phải, vai trái người cầm ô ướt dần. |
| D | 6–8 | 180–239 | Trở về góc A. Người ôm đàn bước sát lại, nâng cán ô vào giữa hai người. |

Với **thriller**, giữ nguyên góc A nhưng giấu người cầm ô ngoài khuôn hình ở B. Cho bóng ô dừng trước khi lộ chủ nhân. Để khoảng chờ tạo nghi vấn rồi trả lời bằng góc rộng.

## Duyệt bản dựng

- Xem đoạn phim tắt tiếng ở kích thước điện thoại. Có thể chỉ ra ai hành động, ai đáp lại và quan hệ thay đổi thế nào không?
- Xem hai khung sát mỗi điểm cắt. Kiểm tra bàn tay, hướng nhìn, phía đặt vật, mực nước hoặc trạng thái ánh sáng. Nếu đổi phía máy, thiết lập lại không gian trước.
- Đối chiếu khung đầu, cuối và tổng thời lượng. Ghi riêng phần đã kiểm trên storyboard và phần đã xem từ video render.

## Ghép lớp để kể chuyện · Giọt nước trên ô

1. **Chốt điểm bám.** Với cảnh cận trong *Sau cơn mưa*, đánh dấu vị trí giọt nước trên mép ô và một điểm thứ hai trên cùng nan để kiểm tra hướng. Theo chuyển động của ô đến lúc giọt tách ra. Sau đó cho giọt rơi theo trọng lực trong không gian cảnh và chiếu lại qua máy. Kiểm tra vận tốc ngay lúc tách để tránh giọt đột ngột đứng yên.
2. **Phân lớp theo độ sâu.** Bắt đầu từ cảnh phố, phản xạ mặt đường, nhân vật, các phần trước và sau của tán ô rồi tới giọt nước. Tạo mặt nạ che đúng thứ tự khi nan ô đi ngang giọt. Lấy phần nền nhìn qua nước để tạo khúc xạ, thêm phản sáng theo nguồn đèn và thay đổi độ nét cùng mặt phẳng lấy nét.
3. **Giữ viền trong.** Đưa các lớp về cùng không gian màu tuyến tính. Với nền đục và RGB tiền cảnh đã nhân alpha, phép [Source Over của W3C](https://www.w3.org/TR/compositing-1/#porterduffcompositingoperators_srcover) cho `C = C_trước + (1 − alpha) × C_nền`. Nếu RGB chưa nhân, nhân với alpha đúng một lần trước khi lọc hoặc thu phóng. Ví dụ kênh sáng 0,8 với alpha 0,25 trên nền 0,2 cho 0,35. Nhân alpha hai lần chỉ còn 0,20 ở ví dụ này và làm mất viền sáng.
4. **Duyệt chuyển động.** Xem riêng mặt nạ, ghép thử trên nền đen rồi trắng, phóng to viền ở khung trước và sau lúc tách. Kiểm tra bóng mờ, nhiễu và độ nhòe chuyển động ở tốc độ thật. Tắt lớp hiệu ứng để xem ánh mắt hoặc nhịp ngập ngừng còn là trọng tâm của cảnh không.
