"""Print a fictional, non-functional rail ticket as a texture for Blender."""
from pathlib import Path
import subprocess

from PIL import Image, ImageDraw, ImageFont

out = Path("out/studio")
paper = Image.new("RGB", (2000, 860), "#efddbb")
ink, vermilion = "#193440", "#ad4738"
pen = ImageDraw.Draw(paper)


def label(pos, text, size, face="DejaVu Sans Mono", color=ink):
    path = subprocess.check_output(["fc-match", "-f", "%{file}", face], text=True)
    pen.text(pos, text, font=ImageFont.truetype(path, size), fill=color, anchor="lm")


pen.rounded_rectangle((30, 30, 1970, 830), radius=30, width=5, outline=ink)
pen.rectangle((0, 112, 2000, 144), fill=vermilion)
label((90, 73), "H A N    •    R A I L", 48)
label((1475, 73), "Nº   1 2 0 4 8", 48)
label((102, 287), "서울   →   부산", 150, "Noto Sans CJK KR")
label((108, 440), "SEOUL      /      BUSAN", 55)
pen.line((100, 511, 1270, 511), fill=ink, width=4)
label((100, 601), "23:47", 88)
label((510, 601), "07    ·    18 A", 64)
label((110, 748), "밤 열차      /      NIGHT EXPRESS", 50, "Noto Sans CJK KR")
for y in range(0, 860, 42):
    pen.line((1400, y, 1400, y+24), fill=ink, width=5)
pen.ellipse((1460, 181, 1910, 631), outline=vermilion, width=14)
label((1535, 410), "막차", 146, "Noto Serif CJK KR", vermilion)
label((1470, 737), "1 9 8 8", 70)
paper.save(out / "ticket.png")
