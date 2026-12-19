import '@fontsource/be-vietnam-pro/400.css';
import '@fontsource/be-vietnam-pro/600.css';
import '@fontsource/ibm-plex-mono/latin-500.css';
import './styles.css';

export const metadata = {
  title: 'Liz-AL · Seoul qua ô cửa',
  description: 'Bảng phân cảnh cho phim ngắn về một chuyến tàu ở Seoul.',
};

export default function Layout({children}) {
  return <html lang="vi"><body>{children}</body></html>;
}
