"""Local, read-only curriculum index. Network reports never enter this module."""
import json
import re
from datetime import date
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "curriculum"


def profiles() -> dict:
    """Load a fresh copy so callers cannot mutate later queries."""
    return json.loads((DATA / "profiles.json").read_text(encoding="utf-8"))


def context(program: str, school_year: str, grade: int, book: str | None = None) -> dict:
    """Build a teaching context, without inferring legal applicability or textbook adoption."""
    if not isinstance(school_year, str) or not re.fullmatch(r"[0-9]{4}-[0-9]{4}", school_year):
        raise ValueError("Ghi năm học dạng 2025-2026.")
    first, last = map(int, school_year.split("-"))
    if last != first + 1 or type(grade) is not int or not 6 <= grade <= 12:
        raise ValueError("Cần hai năm liên tiếp và lớp 6–12.")
    programs = profiles()["programs"]
    if not isinstance(program, str) or program not in programs:
        raise ValueError("Chưa có hồ sơ chương trình.")
    if first < date.fromisoformat(programs[program]["issued"]).year:
        raise ValueError("Năm học trước năm ban hành chương trình.")
    if book is not None and (not isinstance(book, str) or not book.strip()):
        raise ValueError("Thiếu tên bộ sách.")
    return dict(program=program, school_year=school_year, grade=grade,
                book=book.strip() if book else None,
                preferred_book="Kết nối tri thức với cuộc sống" if program == "2018" and not book else None,
                base=programs[program]["base"], scope_verified=False)


def exam_format(year: int, program: str) -> dict:
    """Require an explicit year and stream, especially in the 2025 transition."""
    if type(year) is int and isinstance(program, str):
        result = profiles()["exams"].get(f"{year}/{program}")
        if result is not None:
            return result
    raise ValueError("Chưa xác minh cấu trúc cho cặp năm thi và chương trình này.")


def effective_date_status(document: dict, as_of: date) -> str:
    """Only classify commencement date. Repeals and eligibility need separate review."""
    if document.get("status") == "draft":
        return "draft"
    if document.get("status", "issued") != "issued" or not document.get("effective"):
        return "unknown"
    return "future" if as_of < date.fromisoformat(document["effective"]) else "date_reached"


def diff_profiles(before: dict, after: dict) -> dict:
    """Compare any nested maps by stable IDs. Lists are atomic ordered fields."""
    result = {"added": [], "removed": [], "changed": []}

    def walk(a, b, path):
        for key in sorted(a.keys() | b.keys()):
            here = [*path, key]
            if key not in a:
                result["added"].append({"path": here, "new": b[key]})
            elif key not in b:
                result["removed"].append({"path": here, "old": a[key]})
            elif isinstance(a[key], dict) and isinstance(b[key], dict):
                walk(a[key], b[key], here)
            elif type(a[key]) is not type(b[key]) or a[key] != b[key]:
                result["changed"].append({"path": here, "old": a[key], "new": b[key]})

    walk(before, after, [])
    return result
