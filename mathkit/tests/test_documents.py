from PIL import Image, ImageDraw, ImageFilter
import pytest

from lizmath.documents import review_page


@pytest.fixture
def exam_pdf(tmp_path):
    path = tmp_path / "exam.pdf"
    first = Image.new("RGB", (300, 500), "red")
    second = Image.new("RGB", (300, 500), "blue")
    first.save(path, save_all=True, append_images=[second])
    return path


@pytest.mark.system
def test_pdf_select_second_page_and_close(exam_pdf):
    with review_page(exam_pdf, 2, expected_pages=2) as preview:
        assert (preview.number, preview.total) == (2, 2)
        assert preview.image.getpixel((100, 100))[2] >= 245
    with pytest.raises(ValueError):
        preview.image.getpixel((0, 0))
    assert list(exam_pdf.parent.iterdir()) == [exam_pdf]


@pytest.mark.detection
def test_reject_truncated_exam(exam_pdf):
    with pytest.raises(ValueError, match="không khớp"), review_page(exam_pdf, expected_pages=3):
        pass


@pytest.mark.detection
def test_reject_bad_page_number(exam_pdf):
    with pytest.raises(ValueError, match="Số trang"), review_page(exam_pdf, page=0):
        pass


@pytest.mark.system
def test_phone_photo_orientation(tmp_path):
    path = tmp_path / "capture.jpg"
    frame = Image.new("RGB", (900, 700), "white")
    exif = frame.getexif()
    exif[274] = 6
    frame.save(path, exif=exif)
    with review_page(path) as preview:
        assert preview.image.size == (700, 900)
        assert "exif" not in preview.image.info or 274 not in preview.image.getexif()


@pytest.mark.system
def test_transparent_photo_readable(tmp_path):
    path = tmp_path / "capture.png"
    frame = Image.new("RGBA", (220, 330), (0, 0, 0, 0))
    ImageDraw.Draw(frame).text((5, 5), "2x + 1 = 3", fill="black")
    frame.save(path)
    with review_page(path) as preview:
        assert preview.image.getpixel((120, 200)) == (255, 255, 255)
        assert any("600 px" in w for w in preview.warnings)


@pytest.mark.detection
def test_soft_focus_warning(tmp_path):
    frame = Image.new("L", (800, 1000), 255)
    pen = ImageDraw.Draw(frame)
    for y in range(50, 900, 75):
        pen.text((100, y), "x^2 - 5x + 6 = 0", fill=0, font_size=30)
    path = tmp_path / "scan.png"
    frame.save(path)
    with review_page(path) as sharp:
        assert not sharp.warnings
    frame.filter(ImageFilter.GaussianBlur(8)).save(path)
    with review_page(path) as blurred:
        assert any("mờ" in w for w in blurred.warnings)
