"""Optional local document-size measurement, not billed tokens or model reasoning."""
from pathlib import Path
import tiktoken

base = Path(__file__).resolve().parents[1] / ".agents/skills/math-verification"
codec = tiktoken.get_encoding("o200k_base")
print(codec.name)
for file in [base / "SKILL.md", *sorted((base/"references").glob("*.md"))]:
    print(file.name, len(codec.encode_ordinary(file.read_text("utf-8"))))
