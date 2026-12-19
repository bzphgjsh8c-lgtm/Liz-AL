"""Opt-in local page previews for visual inspection. No OCR or persistent copy."""
from contextlib import contextmanager
from dataclasses import dataclass
from io import BytesIO
from pathlib import Path
import os
import re
import subprocess

from PIL import Image, ImageOps, ImageStat, ImageFilter


@dataclass(frozen=True)
class Page:
    number: int
    total: int
    image: Image.Image
    warnings: tuple[str, ...]


def _poppler(tool, *args):
    try:
        return subprocess.run(
            [tool, *map(str, args)], capture_output=True, check=True,
            env={**os.environ, "LC_ALL": "C"}, timeout=20,
        ).stdout
    except FileNotFoundError as exc:
        raise RuntimeError(f"Cần Poppler ({tool}) để đọc PDF.") from exc
    except (subprocess.CalledProcessError, subprocess.TimeoutExpired) as exc:
        raise ValueError("Không đọc được PDF. Kiểm tra trang, mật khẩu hoặc tệp.") from exc


def _check_range(number: int, total: int, expected: int | None):
    if type(number) is not int or not 1 <= number <= total:
        raise ValueError(f"Số trang phải từ 1 đến {total}.")
    if expected is not None and (type(expected) is not int or expected != total):
        raise ValueError(f"Số trang không khớp. Nhận {total}, dự kiến {expected}.")


def _quality(image):
    warnings = []
    if min(image.size) < 600:
        warnings.append("Cạnh ngắn dưới 600 px. Kiểm tra số mũ và chỉ số.")
    # Uniform regions and defocused text can both have little edge contrast.
    gray = image.convert("L")
    edges = gray.filter(ImageFilter.FIND_EDGES)
    interior = edges.crop((1, 1, gray.width - 1, gray.height - 1))
    if ImageStat.Stat(interior).rms[0] < 6:
        warnings.append("Ít nét rõ. Trang có thể mờ, trống hoặc ít chữ.")
    return tuple(warnings)


@contextmanager
def review_page(path: str | Path, page: int = 1, *, expected_pages: int | None = None):
    """Yield one oriented RGB preview and close it on exit. Page numbers start at 1."""
    source = Path(path).resolve(strict=True)
    if not source.is_file() or source.stat().st_size > 50 * 1024**2:
        raise ValueError("Cần tệp cục bộ tối đa 50 MiB.")
    pdf = source.suffix.lower() == ".pdf"
    if pdf:
        metadata = _poppler("pdfinfo", source)
        match = re.search(rb"^Pages:\s+(\d+)\s*$", metadata, re.MULTILINE)
        if not match:
            raise ValueError("Không xác định được số trang PDF.")
        total = int(match[1])
        _check_range(page, total, expected_pages)
        # Render explicitly selected page only. Poppler writes to the pipe.
        source = BytesIO(_poppler("pdftoppm", "-f", page, "-l", page, "-singlefile",
                                  "-scale-to", "2000", "-png", source))
    with Image.open(source, formats=("PNG", "JPEG", "WEBP", "TIFF")) as raw:
        if not pdf:
            total = getattr(raw, "n_frames", 1)
            _check_range(page, total, expected_pages)
            raw.seek(page - 1)
        if min(raw.size) < 3 or raw.width * raw.height > 25_000_000:
            raise ValueError("Cần ảnh có mỗi cạnh từ 3 px và tối đa 25 triệu pixel.")
        frame = ImageOps.exif_transpose(raw)
        if frame.has_transparency_data:
            rgba = frame.convert("RGBA")
            preview = Image.new("RGB", frame.size, "white")
            preview.paste(rgba, mask=rgba.getchannel("A"))
        else:
            preview = frame.convert("RGB")
    preview.info.clear()  # Drop camera metadata from the in-memory preview.
    try:
        yield Page(page, total, preview, _quality(preview))
    finally:
        preview.close()
