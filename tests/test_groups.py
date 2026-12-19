"""Offline checks for the five-group guide and the original exercises."""
from fractions import Fraction
from itertools import product
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / ".agents/skills"
SCHOOL = SKILLS / "school-tutor"
GUIDE = (ROOT / "docs/GROUPS.md").read_text(encoding="utf-8")


def lesson(key):
    return (SCHOOL / "references" / (key + ".md")).read_text(encoding="utf-8")


class GroupGuide(unittest.TestCase):
    def test_five_groups(self):
        self.assertEqual(re.findall(r"^\| [1-5]\. (.*?) \|", GUIDE, re.M),
                         ["Điện ảnh Hàn Quốc", "Học tập", "Sáng tạo", "Bảo mật", "Điều phối"])

    def test_four_subjects(self):
        text = (SCHOOL / "SKILL.md").read_text()
        subjects = re.findall(r"^\| (.*?) \| \[", text, re.M)
        self.assertEqual(subjects, ["Toán", "Ngữ văn", "Sinh học", "Giáo dục kinh tế và pháp luật"])

    def test_local_links(self):
        for path in [ROOT / "docs/GROUPS.md", SCHOOL / "SKILL.md",
                     SKILLS / "task-routing/SKILL.md", ROOT / "docs/README.md",
                     ROOT / "skills/README.md"]:
            for url in re.findall(r"\]\(([^)]+)\)", path.read_text()):
                if url.startswith("https://"):
                    continue
                target = (path.parent / url.split("#")[0]).resolve()
                self.assertTrue(target.is_relative_to(ROOT) and target.is_file(), url)

    def test_original_quote(self):
        text = lesson("van")
        excerpt = re.search(r"^> (.+)$", text, re.M)[1]
        for phrase in ("đã khuất", "vẫn đứng"):
            self.assertIn(phrase, excerpt)
        self.assertNotIn("du học", excerpt)

    def test_denominators(self):
        text = lesson("sinh")
        rates = [Fraction(int(hits), int(total)) for hits, total in
                 re.findall(r"^\| [AB] \| (\d+) \| (\d+) \|", text, re.M)]
        a, b = rates
        self.assertIn(f"{100*(a-b)} điểm phần trăm", text)
        self.assertIn(f"cao hơn {100*(a/b-1)}%", text)

    def test_genotypes(self):
        pairs = ["".join(sorted(p)) for p in product("Aa", repeat=2)]
        self.assertEqual([pairs.count(k) for k in ("AA", "Aa", "aa")], [1, 2, 1])
        self.assertIn("1/4, 1/2, 1/4", lesson("sinh"))

    def test_budget(self):
        text = lesson("gdktpl")
        amounts = [int(x.replace(".", "")) for x in
                   re.findall(r"([0-9.]+) đồng", text.split("Một câu lạc bộ")[1].split("\n")[0])]
        budget, fixed, unit, reserve = amounts
        best = max(n for n in range(budget//unit+1) if budget-fixed-unit*n >= reserve)
        self.assertIn(f"{best} quyển", text)
        self.assertEqual(budget-fixed-unit*best, 102000)
        self.assertEqual(budget-fixed-unit*(best+1), 90000)

    def test_legal_source_links(self):
        # Checks references only. Legal applicability requires a current source.
        for domain in ("vbpl.vn", "vanban.chinhphu.vn"):
            self.assertIn(f"https://{domain}/", lesson("gdktpl"))

    def test_music_cue(self):
        bpm, fps, beats, frames = map(int, re.search(
            r"(\d+) BPM, (\d+) fps, (\d+) phách đen chiếm (\d+) khung", GUIDE).groups())
        self.assertEqual(Fraction(fps*60*beats, bpm), frames)


if __name__ == "__main__":
    unittest.main()
