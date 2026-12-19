export const scenes = [
  {
    title: 'Nắng cuối ngày',
    caption: 'Tàu rời ga khi mặt trời chạm mái nhà. Giữ đường chân trời ở một phần ba dưới khung hình.',
    sound: 'Chuông cửa tàu, tiếng bánh sắt bắt đầu lăn.',
    time: '18:42', seconds: 5,
    sky: ['#4b3c78', '#ec8180', '#ffce83'], sun: '#fff8bf', river: '#454671',
  },
  {
    title: 'Giờ xanh',
    caption: 'Tháp Namsan sáng đèn. Máy quay bám theo ngọn tháp trong khi những nhịp cầu lướt qua.',
    sound: 'Nhịp ray đều, một nốt piano ngân dài.',
    time: '19:05', seconds: 8,
    sky: ['#162257', '#5861ae', '#faa897'], sun: '#ffdfb0', river: '#252c60',
  },
  {
    title: 'Đèn bên sông',
    caption: 'Bóng thành phố rung trên sông Hàn. Chuyển nét từ đèn bờ xa về mặt kính rồi cắt sang đen.',
    sound: 'Động cơ dịu dần, tiếng loa báo ga đến.',
    time: '19:47', seconds: 6,
    sky: ['#0c0f30', '#24376a', '#a37391'], sun: '#ebf6ff', river: '#121937',
  },
];

export function shotRange(durations, index, fps) {
  if (!Number.isInteger(index) || index < 0 || index >= durations.length ||
      !Number.isInteger(fps) || fps < 1 ||
      durations.some(value => !Number.isInteger(value) || value < 1)) {
    throw new RangeError('Cần số giây và tốc độ khung hình nguyên dương, cùng chỉ số cảnh hợp lệ.');
  }
  const first = durations.slice(0, index).reduce((sum, d) => sum + d * fps, 0);
  return [first, first + durations[index] * fps - 1];
}
