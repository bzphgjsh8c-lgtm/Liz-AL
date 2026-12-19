"""Measure the local regression suite. Inputs are public synthetic exercises only."""
import argparse
from collections import Counter
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import resource
import sys
from time import perf_counter

import pytest

GROUPS = ("answer", "reasoning", "detection", "system")


class Cases:
    def __init__(self):
        self.rows = {}
        self.errors = []

    def pytest_collection_modifyitems(self, items):
        for item in items:
            labels = [g for g in GROUPS if item.get_closest_marker(g)]
            if len(labels) != 1:
                raise pytest.UsageError(f"Exactly one category required: {item.nodeid}")
            self.rows[item.nodeid] = dict(group=labels[0], status="not_run", seconds=0.)

    def pytest_collectreport(self, report):
        if report.failed:
            self.errors.append(report.nodeid)

    def pytest_runtest_logreport(self, report):
        row = self.rows[report.nodeid]
        row["seconds"] += report.duration
        if report.failed:
            row.update(status="failed", reason=str(report.longrepr).splitlines()[-1][:500])
        elif report.skipped:
            row.update(status="skipped")
        elif report.when == "call" and row["status"] == "not_run":
            row.update(status="passed")


def main(output):
    cases = Cases()
    start = perf_counter()
    status = int(pytest.main(["-q", "--tb=short", "tests"], plugins=[cases]))
    duration = round(perf_counter() - start, 3)
    # Linux reports KiB, macOS bytes. Does not include subprocesses.
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    rss = round(peak / (1024**2 if sys.platform == "darwin" else 1024), 1)
    summary = {g: dict(Counter(r["status"] for r in cases.rows.values() if r["group"] == g))
               for g in GROUPS}
    if any(r["status"] != "passed" for r in cases.rows.values()):
        status = status or 1
    report = dict(exit=status, utc=datetime.now(timezone.utc).isoformat(), seconds=duration,
                  peak_mib=rss, python=sys.version.split()[0], collected=len(cases.rows),
                  lock_sha256=sha256(Path("uv.lock").read_bytes()).hexdigest(),
                  groups=summary, collection_errors=cases.errors)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    output.parent.mkdir(exist_ok=True, parents=True)
    output.write_text(json.dumps(dict(**report, cases=cases.rows), indent=2, ensure_ascii=False),
                      encoding="utf-8")
    return status


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path("../out/math/results.json"))
    sys.exit(main(parser.parse_args().output))
