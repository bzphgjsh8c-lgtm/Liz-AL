---
name: motion-design
description: Dùng khi dựng tiêu đề, chuyển cảnh, đồ họa 2D hoặc 3D, đồng bộ nhịp MV và sửa chuyển động giật hoặc lệch khung trong Remotion, GSAP và Three.js.
---

# Dựng chuyển động theo khung hình

1. Đánh dấu điểm nhìn đầu, điểm cần nhấn và tư thế kết thúc. Chọn một chuyển động dẫn mắt cho mỗi nhịp. Với tiêu đề phim tình cảm, thử để chữ đi lên nhẹ sau khi nhân vật ngẩng đầu. Với MV 120 BPM, mỗi phách dài 0,5 giây. Ở 60 fps, đặt nhấn chính cách nhau 30 khung và dùng những phách còn lại để giữ bố cục.
2. Tính khung từ giây bằng tốc độ thực của từng composition. Orbit lấy cấu hình từ `video.json`. Vision có nhịp riêng trong `src/Vision.jsx`. Tính từng mốc từ thời gian tuyệt đối, tránh cộng lặp số khung đã làm tròn.
3. Trong Remotion, lấy `frame` từ `useCurrentFrame()` và `fps` từ `useVideoConfig()`. Điều khiển GSAP bằng tiến độ hoặc hàm easing thuần. Giữ hướng máy, phối cảnh và điểm tiếp xúc khi chuyển động trong 3D. Tính trạng thái từ khung hiện tại để render được cả khi tua ngược hoặc chia luồng.
4. Đồng bộ kiểu chữ và vùng an toàn. Dùng phông hỗ trợ đầy đủ tiếng Việt hoặc Hangul theo nội dung. Cho người xem đủ thời gian đọc ở cỡ màn hình nhỏ trước khi chuyển cảnh.

## Ví dụ tiêu đề

Trong component React, nhập `Easing` và `interpolate` từ `remotion`. Cho tiêu đề đi từ dưới lên 18 px trong 0,4 giây, hãm nhẹ ở cuối. Điều chỉnh khoảng dịch chuyển theo độ phân giải của bố cục.

```jsx
const y = interpolate(frame, [0, Math.max(1, Math.round(0.4 * fps))], [18, 0], {
  easing: Easing.bezier(0.22, 1, 0.36, 1),
  extrapolateLeft: 'clamp',
  extrapolateRight: 'clamp',
});
return <div style={{translate: '0px ' + y + 'px'}}>{title}</div>;
```

## Kiểm tra

- Ở 60 fps, kiểm tra khung 0, 12, 24 và 25. Chữ bắt đầu tại 18 px, còn khoảng 0,7 px giữa nhịp và đứng yên ở 0 px từ khung 24.
- Xem ba khung quanh mỗi điểm cắt, sau đó phát ở tốc độ thực. Tìm giật hình, bóng chữ, chi tiết rung và chuyển động cạnh tranh với lời thoại.
- Với vòng lặp dài N khung, tính pha bằng `frame / N` cho các khung 0 đến N−1. Xem nối tiếp hai vòng để kiểm tra cả vị trí lẫn vận tốc qua điểm nối.
