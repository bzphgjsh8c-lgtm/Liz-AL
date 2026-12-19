import importlib.util
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys

import pytest

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT/"scripts/updates.py"
spec = importlib.util.spec_from_file_location("updates", SCRIPT)
updates = importlib.util.module_from_spec(spec)
spec.loader.exec_module(updates)
TARGET = "math-verification"
pytestmark = pytest.mark.system


def test_codex_skill():
    directory = ROOT/updates.TARGETS[TARGET]["skill"]
    text = (directory/"SKILL.md").read_text()
    assert text.startswith(f"---\nname: {TARGET}\ndescription: ")
    assert re.findall(r"^(\d+)\. ", text, re.M) == list(map(str, range(1, 13)))
    links = set(re.findall(r"\((references/[^()]+\.md)\)", text))
    assert {directory/link for link in links} == set((directory/"references").glob("*.md"))
    assert len(links) == 9


def test_comparison():
    old = dict(seconds=1, peak_mib=30, cases={"a": {"status": "passed"}, "b": {}})
    new = dict(seconds=2, peak_mib=50, cases={"a": {"status": "failed"}, "c": {}})
    diff = updates.compare(old, new)
    assert diff["changes"] == {"a": ["passed", "failed"]}
    assert diff["missing"] == ["b"] and diff["added"] == ["c"]
    assert any("Chặn" in w for w in updates.risks({"tests": dict(diff, exit=[0, 1])}))


def test_source_status(monkeypatch):
    doc = b"%PDF" + b"a"*250
    record = {"url": "https://moet.gov.vn/test.pdf", "sha256": updates.sha256(doc).hexdigest()}
    for data, state in ((doc, "unchanged"), (doc+b"x", "review"), (b"error", "unknown")):
        monkeypatch.setattr(updates, "get", lambda *args, **kwargs: data)
        assert updates.source_status(record)["state"] == state


def test_ignore_navigation_but_detect_changes():
    url = "https://xaydungchinhsach.chinhphu.vn/test.htm"
    page = b'<div data-role="content">' + b"A"*250 + b'<a href="1.pdf">x</a></div>'
    expected = updates.fingerprint(page, url)
    assert updates.fingerprint(page+b"nav", url) == expected
    assert updates.fingerprint(page.replace(b"1.pdf", b"2.pdf"), url) != expected


def test_untrusted_domain():
    with pytest.raises(ValueError):
        updates.get("https://moet.gov.vn.invalid/", official=True)


def test_pypi_results(monkeypatch):
    v = {"info": {"version": "1.0", "yanked": False},
         "vulnerabilities": [{"id": "X"}, {"id": "Y", "withdrawn": "2025-01-01"}]}
    monkeypatch.setattr(updates, "get", lambda *args: json.dumps(v))
    report = updates.audit(("demo", "1.0"))
    assert report == {"advisories": ["X"], "yanked": False}
    assert updates.audit(("demo", "2.0")) == {"state": "unknown"}
    assert any("demo" in r for r in updates.risks({"pypi": {"demo": report}}))


def test_restore_in_new_directory(tmp_path):
    repo = tmp_path/"repo"
    (repo/"scripts").mkdir(parents=True)
    shutil.copy2(SCRIPT, repo/"scripts")
    shutil.copy2(ROOT/"updates.json", repo)
    (repo/"lesson").write_text("stable")

    def run(*cmd, check=True):
        return subprocess.run(cmd, cwd=repo, capture_output=True, text=True, check=check)
    run("git", "init")
    run("git", "add", ".")
    run("git", "-c", "user.name=Test", "-c", "user.email=test@example.invalid",
        "commit", "-m", "stable")
    cli = [sys.executable, "scripts/updates.py"]
    run(*cli, "backup", TARGET)
    bundle, = repo.glob("out/updates/*/*/stable.bundle")
    (repo/"lesson").write_text("pending")
    assert run(*cli, "backup", TARGET, check=False).returncode
    dest = tmp_path/"restored"
    run(*cli, "restore", bundle, dest)
    assert (dest/"lesson").read_text() == "stable"
    assert (repo/"lesson").read_text() == "pending"
    assert run(*cli, "restore", bundle, dest, check=False).returncode
    bundle.with_name("stable.txt").write_text("0"*40)
    assert run(*cli, "restore", bundle, tmp_path/"other", check=False).returncode
    assert not (tmp_path/"other/lesson").exists()
