from datetime import date
import json

import pytest

from lizmath.curriculum import (
    DATA, context, diff_profiles, effective_date_status, exam_format, profiles,
)


@pytest.mark.system
@pytest.mark.parametrize("year,program,counts", [
    (2024, "2006", (50, 0, 0, 0)),
    (2025, "2018", (12, 4, 4, 6)),
    (2026, "2018", (12, 4, 4, 6)),
])
def test_exam_formats(year, program, counts):
    record = exam_format(year, program)
    assert record["minutes"] == 90
    assert tuple(record[key] for key in ("choice", "true_false", "items_per_tf", "short")) == counts


@pytest.mark.detection
@pytest.mark.parametrize("year,program", [(2025, "2006"), (2025, ""), (2027, "2018")])
def test_no_year_fallback(year, program):
    with pytest.raises(ValueError):
        exam_format(year, program)


@pytest.mark.system
def test_source_traceability():
    sources = json.loads((DATA / "sources.json").read_text(encoding="utf-8"))
    ids = {row["id"] for row in sources}
    assert len(ids) == len(sources)
    data = profiles()
    for group in ("programs", "documents", "exams"):
        for row in data[group].values():
            assert row["sources"] and set(row["sources"]) <= ids


@pytest.mark.system
def test_old_book():
    record = context("2006", "2016-2017", 11, "Đại số và Giải tích 11")
    assert not record["preferred_book"] and record["book"] == "Đại số và Giải tích 11"


@pytest.mark.system
def test_preference_is_not_a_verified_scope():
    record = context("2018", "2026-2027", 11)
    assert record["preferred_book"].startswith("Kết nối")
    assert record["book"] is None and record["scope_verified"] is False


@pytest.mark.detection
@pytest.mark.parametrize("program,year,grade", [
    ("2018", "2023-2025", 8), ("2018", "2011-2012", 11), ("2018", "2023-2024", 13),
    ("2018", "2026", 10), ("2040", "2040-2041", 6),
])
def test_bad_context(program, year, grade):
    with pytest.raises(ValueError):
        context(program, year, grade)


@pytest.mark.system
@pytest.mark.parametrize("code,day,status", [
    ("101/2026/TT-BGDĐT", "2027-01-14", "future"),
    ("101/2026/TT-BGDĐT", "2027-01-15", "date_reached"),
    ("proposal-2026-11", "2030-01-01", "draft"),
    ("89/2026/TT-BGDĐT", "2030-01-01", "unknown"),
])
def test_document_status(code, day, status):
    assert effective_date_status(profiles()["documents"][code], date.fromisoformat(day)) == status


@pytest.mark.system
def test_change_report_keeps_original():
    before = {"topics": {"x": 2, "y": 1}}
    after = {"topics": {"x": 3, "z": 4}}
    report = diff_profiles(before, after)
    assert report == {
        "added": [{"path": ["topics", "z"], "new": 4}],
        "removed": [{"path": ["topics", "y"], "old": 1}],
        "changed": [{"path": ["topics", "x"], "old": 2, "new": 3}],
    }
    assert before == {"topics": {"x": 2, "y": 1}}
