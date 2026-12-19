"""Read-only release checks, reports and local Git backups for registered uv projects."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from hashlib import sha256
import gzip
from html.parser import HTMLParser
import io
import json
import re
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import tomllib
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
TARGETS = json.loads((ROOT / "updates.json").read_text())
OUT = ROOT / "out" / "updates"


def command(*args, cwd=ROOT, timeout=240):
    env = dict(os.environ, UV_SYSTEM_CERTS="true", UV_NO_PROGRESS="1", GIT_TERMINAL_PROMPT="0")
    for key in ("UV_PROJECT_ENVIRONMENT", "VIRTUAL_ENV", "PYTHONHOME", "PYTHONPATH",
                "UV_INDEX", "UV_INDEX_URL", "UV_EXTRA_INDEX_URL", "UV_PRERELEASE"):
        env.pop(key, None)
    env["UV_DEFAULT_INDEX"] = "https://pypi.org/simple"
    result = subprocess.run(args, check=True, cwd=cwd, text=True, env=env, timeout=timeout,
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    return result.stdout.strip()


def get(url, *, official=False):
    host = urlparse(url).hostname or ""
    allowed = ("moet.gov.vn", "chinhphu.vn", "cdnchinhphu.vn", "vbpl.vn", "quochoi.vn")
    if official and not any(host == h or host.endswith("."+h) for h in allowed):
        raise ValueError("Cần xác minh miền nguồn.")
    # Public documents only, never execute or store downloaded HTML.
    result = subprocess.run(["curl", "-fsSL", "--write-out", "%{stderr}%{url_effective}", "--proto", "=https", "--proto-redir", "=https",
                           "--max-filesize", "30000000", "--max-time", "25", url],
                          capture_output=True, timeout=30, check=True)
    final = urlparse(result.stderr.decode().strip()).hostname or ""
    if official and not any(final == h or final.endswith("."+h) for h in allowed):
        raise ValueError("Chuyển hướng ra ngoài nguồn chính thức.")
    data = result.stdout
    if data.startswith(b"\x1f\x8b"):
        with gzip.GzipFile(fileobj=io.BytesIO(data)) as stream:
            data = stream.read(30000001)
    if len(data) > 30000000:
        raise ValueError("Tệp quá lớn.")
    return data


class Article(HTMLParser):
    """Compare the text and linked documents, ignoring dynamic nav and sidebars."""
    def __init__(self, index):
        super().__init__()
        self.index = index
        self.stack = []
        self.parts = []

    def handle_starttag(self, tag, attrs):
        fields = dict(attrs)
        if self.stack:
            for attr in ("href", "src", "data-src"):
                if fields.get(attr):
                    self.parts.append(fields[attr])
        elif not (("timeline_list" in (fields.get("class") or "").split()) if self.index else
                  fields.get("data-role") in {"title", "sapo", "content"}):
            return
        if tag in {"h1", "h2", "div"}:
            self.stack.append(tag)

    def handle_endtag(self, tag):
        if self.stack and self.stack[-1] == tag:
            self.stack.pop()

    def handle_data(self, data):
        if self.stack:
            self.parts.append(data)


def fingerprint(data, url):
    if ".pdf" in url.lower():
        if not data.startswith(b"%PDF"):
            raise ValueError("Thiếu PDF gốc.")
    elif "xaydungchinhsach.chinhphu.vn" in url:
        reader = Article("tim-kiem.htm" in url)
        reader.feed(data.decode("utf-8"))
        data = " ".join(" ".join(reader.parts).split()).encode()
        if reader.stack:
            raise ValueError("Cần xem lại cấu trúc trang.")
    if len(data) < 200:
        raise ValueError("Nội dung trống hoặc chưa đọc được.")
    return sha256(data).hexdigest()


def source_status(source):
    try:
        data = get(source["url"], official=True)
        if not data or (".pdf" in source["url"].lower() and not data.startswith(b"%PDF")):
            raise ValueError("Dữ liệu nguồn không hợp lệ.")
        digest = fingerprint(data, source["url"])
        expected = source.get("sha256")
        return {"state": ("baseline_needed" if not expected else
                          "unchanged" if digest == expected else "review"), "sha256": digest}
    except (ValueError, OSError, EOFError, subprocess.SubprocessError) as exc:
        reason = exc.stderr.decode(errors="replace") if getattr(exc, "stderr", None) else str(exc)
        return {"state": "unknown", "reason": reason[:240]}


def versions(project):
    packages = tomllib.loads((project / "uv.lock").read_text())["package"]
    return {p["name"]: p["version"] for p in packages if "registry" in p["source"]}


def audit(item):
    name, version = item
    try:
        response = json.loads(get(f"https://pypi.org/pypi/{name}/{version}/json"))
        if response["info"]["version"] != version:
            raise ValueError("Sai phiên bản.")
        return {"advisories": [entry["id"] for entry in response["vulnerabilities"]
                               if not entry.get("withdrawn")],
                "yanked": response["info"]["yanked"]}
    except (KeyError, TypeError, EOFError, OSError, ValueError, subprocess.SubprocessError):
        return {"state": "unknown"}


def compare(base, candidate):
    before, after = base["cases"], candidate["cases"]
    return {"added": sorted(after.keys() - before.keys()), "missing": sorted(before.keys() - after.keys()),
            "changes": {k: [before[k]["status"], after[k]["status"]] for k in before.keys() & after.keys()
                        if before[k]["status"] != after[k]["status"]},
            "times_s": [base["seconds"], candidate["seconds"]],
            "peak_mib": [base["peak_mib"], candidate["peak_mib"]]}


def run_suite(project, output, log):
    try:
        command("uv", "sync", "--locked", "--no-build", cwd=project)
        command("uv", "pip", "check", "--python", ".venv/bin/python", cwd=project)
        result = command("bash", "run.sh", "bench.py", "--output", str(output), cwd=project)
    except subprocess.CalledProcessError as exc:
        log.write_text(exc.stdout or "")
        if not output.exists():
            raise
    else:
        log.write_text(result)
    return json.loads(output.read_text())


def test_versions(name, spec, folder, report, rehearse):
    project = ROOT / spec["project"]
    previous = versions(project)
    report["current"] = previous
    # No execution of remote skill code. Candidate has a fresh, disposable virtualenv.
    with tempfile.TemporaryDirectory(dir=folder) as tmp:
        tree = Path(tmp)
        for path in [spec["project"], spec["skill"], "scripts"]:
            shutil.copytree(ROOT/path, tree/path, ignore=shutil.ignore_patterns(
                ".venv", ".cache", "*.pyc", "__pycache__", ".pytest_cache"))
        shutil.copy2(ROOT/"updates.json", tree)
        test = tree / spec["project"]
        try:
            command("uv", "lock", "--upgrade", "--no-build", cwd=test)
        except (subprocess.SubprocessError, OSError) as exc:
            # Still audit installed versions when the resolver cannot build a candidate.
            with ThreadPoolExecutor(max_workers=3) as pool:
                packages = sorted(previous.items())
                report["pypi"] = {f"{n}=={v}": r for (n, v), r in zip(packages, pool.map(audit, packages))}
            (folder/"resolver.log").write_text(getattr(exc, "stdout", None) or str(exc))
            raise
        shutil.copy2(test/"uv.lock", folder/"candidate.lock")
        proposed = versions(test)
        changed = {k: [previous.get(k), proposed.get(k)] for k in sorted(previous.keys() | proposed.keys())
                   if previous.get(k) != proposed.get(k)}
        report["library_changes"] = changed
        with ThreadPoolExecutor(max_workers=3) as pool:
            packages = sorted(set(previous.items()) | set(proposed.items()))
            results = pool.map(audit, packages)
            report["pypi"] = {f"{n}=={v}": r for (n, v), r in zip(packages, results)}
        unsafe = [key for key, r in report["pypi"].items() if
                  (r.get("yanked") or r.get("advisories") or r.get("state")) and
                  key in {f"{n}=={v}" for n, v in proposed.items() if previous.get(n) != v}]
        if unsafe:
            report["errors"].append("Dừng thử gói mới chưa an toàn hoặc chưa xác minh: " + ", ".join(unsafe))
            return
        if not changed and not rehearse and (project/"uv.lock").read_bytes() == (test/"uv.lock").read_bytes():
            report["tests"] = "unchanged_lock"
            return
        # Separate copies for baseline and candidate. Never rewrite the installed environment.
        baseline = tree / "baseline"
        shutil.copytree(test, baseline)
        shutil.copy2(project/"uv.lock", baseline)
        old = run_suite(baseline, folder/"current.json", folder/"current.log")
        new = run_suite(test, folder/"candidate.json", folder/"candidate.log")
        report["tests"] = compare(old, new)
        report["tests"]["exit"] = [old["exit"], new["exit"]]


def check(name, spec, folder, rehearse=False):
    report = {"id": name, "utc": datetime.now(timezone.utc).isoformat(),
              "version": tomllib.loads((ROOT/spec["project"]/"pyproject.toml").read_text())["project"]["version"],
              "cost": "Không dùng API trả phí. Dùng CPU, mạng, đĩa cục bộ và hạn mức tác vụ hiện có.",
              "policy": "Chỉ báo cáo. Không tự đổi mã, học liệu hoặc tệp khóa.", "errors": []}
    try:
        remote = command("git", "ls-remote", "--refs", spec["repo"],
                         "refs/heads/main", f"refs/tags/{name}-v*", timeout=35)
        refs = {ref: rev for rev, ref in (line.split() for line in remote.splitlines())}
        tags = [ref.split("-v")[-1] for ref in refs if ref.startswith(f"refs/tags/{name}-v")]
        version = lambda v: tuple(int(n) for n in v.split("."))
        newer = [v for v in tags if re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", v)
                 and version(v) > version(report["version"])]
        report["skill"] = {"newer": newer, "head": command("git", "rev-parse", "HEAD"),
                           "main": refs.pop("refs/heads/main"), "tags": refs}
    except (KeyError, ValueError, OSError, subprocess.SubprocessError) as exc:
        report["errors"].append("GitHub: " + str(exc))
    try:
        sources = json.loads((ROOT/spec["project"]/spec["sources"]).read_text())
        with ThreadPoolExecutor(max_workers=3) as pool:
            report["sources"] = {s["id"]: {"url": s["url"], **result}
                                 for s, result in zip(sources, pool.map(source_status, sources))}
    except (KeyError, ValueError, OSError, subprocess.SubprocessError) as exc:
        report["errors"].append("Nguồn: " + str(exc))
    try:
        test_versions(name, spec, folder, report, rehearse)
    except (KeyError, ValueError, OSError, subprocess.SubprocessError) as exc:
        report["errors"].append("Thư viện: " + str(exc))
    report["risks"] = risks(report)
    (folder/"report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2))
    print(folder / "report.json")
    print("\n".join(report["risks"]) or "Chưa thấy thay đổi từ các nguồn kiểm tra được.")
    tests = report.get("tests")
    failed = isinstance(tests, dict) and (any(tests["exit"]) or tests["missing"] or tests["changes"])
    return int(bool(report["errors"] or failed))


def risks(report):
    issues = list(report.get("errors", []))
    skill = report.get("skill", {})
    if skill.get("head") != skill.get("main"):
        issues.append("HEAD khác main. Kiểm tra thay đổi của riêng skill.")
    if skill.get("newer"):
        issues.append("Có thẻ phiên bản mới cần xem xét: " + ", ".join(skill["newer"]))
    if not report.get("pypi"):
        issues.append("Chưa đánh giá được bảo mật gói.")
    if not report.get("sources"):
        issues.append("Thiếu danh sách nguồn.")
    for name, row in report.get("sources", {}).items():
        if row["state"] != "unchanged":
            issues.append(f"{name}: {row['state']}. Đọc văn bản gốc, so ngày hiệu lực, không tự áp dụng.")
    for package, row in report.get("pypi", {}).items():
        if row.get("state") or row.get("advisories") or row.get("yanked"):
            issues.append(f"{package}: {row}")
    if report.get("library_changes"):
        issues.append("Có phiên bản khác. Đọc ghi chú thay đổi và so kết quả trước khi duyệt.")
    tests = report.get("tests")
    if isinstance(tests, dict) and (any(tests["exit"]) or tests["missing"] or tests["changes"]):
        issues.append("Kiểm thử có khác biệt hoặc lỗi. Chặn cập nhật.")
    return issues


def snapshot(folder):
    if command("git", "status", "--porcelain", "--untracked-files=normal"):
        raise ValueError("Cần checkout sạch. Chỉ sao lưu tệp đã commit.")
    target = folder / "stable.bundle"
    command("git", "bundle", "create", str(target), "HEAD")
    command("git", "bundle", "verify", str(target))
    sha = command("git", "rev-parse", "HEAD")
    (folder/"stable.txt").write_text(sha+"\n")
    print(target, sha)


def restore(bundle, destination):
    bundle = bundle.resolve(strict=True)
    expected = (bundle.parent/"stable.txt").read_text().strip()
    if destination.exists() or not expected or expected.startswith("-"):
        raise ValueError("Dùng thư mục mới và bản sao lưu đã kiểm tra.")
    destination.mkdir(parents=True, exist_ok=False)
    command("git", "init", cwd=destination)
    command("git", "bundle", "verify", str(bundle), cwd=destination)
    command("git", "fetch", "--no-tags", str(bundle), "HEAD", cwd=destination)
    if command("git", "rev-parse", "FETCH_HEAD", cwd=destination) != expected:
        raise ValueError("Không khớp commit, dừng khôi phục.")
    command("git", "checkout", "--detach", expected, cwd=destination)
    print(destination, expected)


if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    actions = cli.add_subparsers(dest="action", required=True)
    for action in ("check", "backup"):
        sub = actions.add_parser(action)
        sub.add_argument("target", choices=TARGETS)
        if action == "check":
            sub.add_argument("--rehearse", action="store_true")
    recovery = actions.add_parser("restore")
    recovery.add_argument("bundle", type=Path)
    recovery.add_argument("destination", type=Path)
    args = cli.parse_args()
    if args.action == "restore":
        restore(args.bundle, args.destination.resolve())
    else:
        dest = OUT / args.target / datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
        dest.mkdir(parents=True)
        if args.action == "backup":
            snapshot(dest)
        else:
            raise SystemExit(check(args.target, TARGETS[args.target], dest, args.rehearse))
