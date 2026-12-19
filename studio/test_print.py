"""One shot list, two exports: an editable DOCX and a typeset A4 PDF."""
import os
import subprocess
from pathlib import Path

import cairosvg
from docx import Document
from docx.shared import Mm, Pt, RGBColor
from PIL import Image

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "out/studio/print"
SHOTS = [
    ("00–03", "Qua sông Hàn", "한강을 건너며",
     "Toàn cảnh. Tàu lướt sang phải trong mưa. Giữ máy đứng yên để những ô cửa sáng dẫn mắt về phía cầu."),
    ("03–06", "Chiếc vé cũ", "오래된 표",
     "Cắt sang tấm vé đi Busan và đồng xu bằng đồng. Tiến máy thật chậm. Hai tiếng chuông báo hiệu khoảnh khắc trở về hiện tại."),
    ("06–10", "Cây cầu vắng", "빈 다리",
     "Trở lại góc nhìn ban đầu khi trời đã tối. Chuyến tàu khuất bóng. Tên phim hiện dần rồi tan vào nền đen."),
]
TITLE = "Chuyến tàu cuối   /   막차"
INTRO = "LIZ-AL    /    SEOUL   서울    /    10 s   ·   24 fps"
NOTE = "ÁNH SÁNG     /     Xanh đêm trên sông, cam mơ trên bề mặt đồng xu."


def test_print(tmp_path):
    OUT.mkdir(parents=True, exist_ok=True)
    env = dict(os.environ, XDG_CONFIG_HOME=str(tmp_path), XDG_CACHE_HOME=str(tmp_path))

    def run(*args):
        return subprocess.check_output(args, cwd=OUT, env=env, text=True)

    # Raster for Word, vector for print. Both come from the same source.
    source = HERE / "print/window.svg"
    cairosvg.svg2png(url=str(source), write_to=str(OUT / "window.png"))
    with Image.open(OUT / "window.png") as image:
        assert image.size == (1500, 560) and image.convert("L").getextrema()[1] > 210
    run("inkscape", source, "-o", "window.pdf")
    assert (OUT / "window.pdf").read_bytes().startswith(b"%PDF")

    rows = [INTRO, TITLE, "![ ](window.png)"]
    for time, name, kr, action in SHOTS:
        rows.extend([f"{time} s    /    {name}    ·    {kr}", action])
    rows.append(NOTE)
    (OUT / "shots.md").write_text("\n\n".join(rows), encoding="utf-8")
    run("pandoc", "-f", "markdown-implicit_figures", "shots.md", "-o", "shots.docx")
    doc = Document(OUT / "shots.docx")
    section = doc.sections[0]
    section.page_width, section.page_height = Mm(210), Mm(297)
    section.left_margin = section.right_margin = Mm(20)
    section.top_margin = section.bottom_margin = Mm(18)
    assert len(doc.paragraphs) == len(rows)
    doc.inline_shapes[0].width = Mm(170)
    doc.inline_shapes[0].height = Mm(63.47)
    doc.paragraphs[2].paragraph_format.first_line_indent = Mm(0)
    latex = []
    for i, paragraph in enumerate(doc.paragraphs):
        if i == 2:
            latex.append(r"\vspace{13pt}\includegraphics[width=\linewidth]{window.pdf}\par")
            continue
        if i == 1:
            size, color, space = 28, "10273C", 6
        elif i in (0, len(rows)-1):
            size, color, space = 10, "99492D", 4 if i == 0 else 22
        elif i % 2:
            size, color, space = 16, "176570", 21
        else:
            size, color, space = 12, "10273C", 4
        paragraph.paragraph_format.space_before = Pt(space)
        paragraph.paragraph_format.space_after = Pt(5)
        for span in paragraph.runs:
            span.font.name = "Noto Sans CJK KR"
            span.font.size = Pt(size)
            span.font.color.rgb = RGBColor.from_string(color)
        latex.append(rf"\vspace{{{space+5}pt}}{{\color[HTML]{{{color}}}"
                     rf"\fontsize{{{size}}}{{{size*1.55}}}\selectfont {rows[i]}\par}}")
    doc.save(OUT / "shots.docx")
    reopened = Document(OUT / "shots.docx")
    assert len(reopened.inline_shapes) == 1 and "막차" in reopened.paragraphs[1].text

    template = r"""\documentclass[a4paper]{article}
\usepackage[margin=20mm]{geometry}
\usepackage{fontspec,xcolor,graphicx}
\setmainfont{Noto Sans CJK KR}
\pagestyle{empty}
\begin{document}
\raggedright
"""
    (OUT / "shots.tex").write_text(template + "\n".join(latex) + r"\end{document}", encoding="utf-8")
    run("xelatex", "-no-shell-escape", "-halt-on-error", "-interaction=nonstopmode", "shots.tex")
    log = (OUT / "shots.log").read_text(encoding="utf-8")
    assert "Missing character" not in log and "Overfull" not in log
    text = run("pdftotext", "shots.pdf", "-")
    assert text.count("\f") == 1 and "막차" in text and "빈 다리" in text
