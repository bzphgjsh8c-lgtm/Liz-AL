"""Build offline indexes from versioned metadata. Run at repository root."""
import collections
import json
import re
import sys
import tomllib
from pathlib import Path as P

packages = collections.defaultdict(lambda: collections.defaultdict(set))
def add(kind, name, ver, env):
    if kind == "Python":
        name = re.sub(r"[-_.]+", "-", name.lower())
    packages[kind, name][ver].add(env)

for env in ("mathkit", "studio", "vision"):
    for item in tomllib.loads(P(env, "uv.lock").read_text())["package"]:
        if "registry" in item["source"]:
            add("Python", item["name"], item["version"], env)
for line in P("requirements-manim.txt").read_text().splitlines():
    if "==" in line:
        add("Python", *line.split("=="), "Manim")
for env in (".", "studio/web"):
    for path, item in json.loads(P(env, "package-lock.json").read_text())["packages"].items():
        if path:
            add("npm", item.get("name", path.split("node_modules/")[-1]), item["version"], env if env != "." else "gốc")

def save(path, rows):
    data = "\n".join(rows).rstrip()+"\n"
    if "--check" in sys.argv:
        if P(path).read_text() != data:
            raise SystemExit(f"Cần tạo lại {path}")
    else:
        P(path).write_text(data)

root = P(".agents/skills")
name = "remotion-best-practices"
lock = json.loads(P("skills-lock.json").read_text())["skills"][name]
upstream = f'https://github.com/{lock["source"]}/blob/{lock["commit"]}/skills/{name}'
skills = ["# Skill của Liz-AL", "", "Codex tìm SKILL.md tại .agents/skills. ChatGPT mở liên kết theo nhiệm vụ. Mỗi skill có một nguồn gốc duy nhất.", ""]
for path in sorted(root.glob("*/SKILL.md")):
    if path.parent.name != name:
        desc = re.search("^description: (.*)$", path.read_text(), re.M)[1]
        skills.append(f"- [{path.parent.name}](../{path}) — {desc}")
skills.append(f"- [{name}]({upstream}/SKILL.md) — dựng và kiểm tra video React theo từng khung hình. Cài bằng npm run setup theo [khóa](../skills-lock.json).")
save("skills/README.md", skills)
docs = ["# Tài liệu chuyên môn", "", "## Tài liệu Liz-AL", ""]
local = sorted(root.glob("*/references/*.md")) + list(map(P, ["mathkit/LESSON.md","mathkit/README.md","mathkit/REPORT.md","REPORT.md","studio/README.md","studio/rain/README.md","studio/krita/README.md","studio/web/README.md","docs/CHATGPT.md","docs/GROUPS.md"]))
for path in local:
    docs.append(f"- [{path.read_text().splitlines()[0].lstrip('# ')}](../{path})")
docs += ["", "## Remotion theo đúng commit của dự án", ""]
guides = sorted((root/name).glob("*/REFERENCE.md"))
if len(guides) != 13:
    raise SystemExit("Cài skill Remotion theo skills-lock.json trước khi kiểm kê.")
for guide in guides:
    docs.append(f"- [{guide.parent.name}]({upstream}/{guide.parent.name}/REFERENCE.md)")
save("docs/README.md", docs)
tools = []
for row in P("REPORT.md").read_text().splitlines():
    if row.startswith("| ") and not row.startswith(("| Công cụ", "| ---", "| [Remotion Agent Skills]")):
        tools.append(row)
for key, ver, use in [
    ("SymPy","1.14.0","Biến đổi ký hiệu và thế nghiệm"),
    ("NumPy","2.5.5","Ma trận và mô phỏng"),
    ("mpmath","1.3.0","So sánh hai mức chính xác"),
    ("itertools","Python 3.12.14","Liệt kê hữu hạn"),
    ("Matplotlib","3.11.2","Đồ thị và hình học"),
    ("Poppler","26.05.0","Đọc và kết xuất từng trang PDF")]:
    tools.append(f"| {key} | {ver} | {use} |")
counts = collections.Counter(k for k,n in packages)
summary = f"{len(skills)-4} skill · {len(tools)} công cụ · {len(packages)} gói ({counts['Python']} Python, {counts['npm']} npm) · {len(local)+len(guides)} tài liệu ({len(local)} nội bộ, {len(guides)} Remotion)"
rows = ["# Kiểm kê Liz-AL", "", summary, "",
"[Danh sách skill](skills/README.md) · [Tài liệu](docs/README.md) · [Mã nguồn và cách chạy](tools/README.md) · [Kiểm thử](tests/README.md)", "",
"## Công cụ theo chức năng", "",
"Các mục của REPORT.md trừ skill Remotion, cộng sáu công cụ toán và PDF. FFmpeg và FFprobe tính chung. Không cộng lại SciPy, Pillow hay pytest. Trình chạy, trình cài, trình duyệt và phụ thuộc hỗ trợ không tính riêng. Phiên bản và ví dụ lấy từ lần kiểm chứng từng nhóm trong báo cáo gốc.", "",
"| Công cụ | Phiên bản | Ví dụ hoặc kết quả đã ghi nhận |","|---|---|---|", *tools, "",
"## Thư viện và gói theo môi trường", "",
"Mỗi tên gói trong từng hệ sinh thái tính một lần, kể cả phụ thuộc gián tiếp, tùy chọn và nền tảng khác. Các phiên bản được giữ theo môi trường. Đây là số gói trong khóa, không phải số gói đã cài trên máy. Thư viện chuẩn Python và gói hệ điều hành nằm ngoài phép đếm. Công cụ có thể đồng thời là thư viện nên không cộng các nhóm thành một tổng.", "",
"| Hệ | Tên gói | Phiên bản và phạm vi |", "|---|---|---|"]
for (kind, n), versions in sorted(packages.items()):
    details = " · ".join(f"{v} ({', '.join(sorted(envs))})" for v,envs in sorted(versions.items()))
    rows.append(f"| {kind} | {n} | {details} |")
save("INVENTORY.md", rows)
print(summary)
