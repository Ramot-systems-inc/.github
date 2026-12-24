"""
Name: test_sync_cli_kit.py
Purpose: scripts/sync_cli_kit.py copies the shared CLI code into each CLI, reports
    what is stale, and removes what the source no longer has.
Created: 2026-12-24
Author: Michael K. Steinberg
"""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "sync_cli_kit.py"
KIT = ROOT / "cli-kit" / "kit"


def _run(repos: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(SCRIPT), "--repos", str(repos), *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )


def test_copies_reports_and_removes(tmp_path: Path) -> None:
    cli = tmp_path / "dapi" / "cli"
    (cli / "dapi").mkdir(parents=True)

    assert _run(tmp_path, "--check").returncode == 1
    assert not (cli / "dapi" / "_kit").exists()

    assert _run(tmp_path).returncode == 0
    copied = cli / "dapi" / "_kit"
    for source in KIT.glob("*.py"):
        assert (copied / source.name).read_bytes() == source.read_bytes()
    assert "__cli__" not in (cli / "tests" / "test_kit_conventions.py").read_text(encoding="utf-8")
    assert _run(tmp_path, "--check").returncode == 0

    (copied / "gone.py").write_text("", encoding="utf-8")
    (copied / "errors.py").write_text("# edited in place", encoding="utf-8")
    report = _run(tmp_path, "--check")
    assert report.returncode == 1
    assert "gone.py" in report.stdout
    assert "errors.py" in report.stdout

    assert _run(tmp_path).returncode == 0
    assert not (copied / "gone.py").exists()
    assert (copied / "errors.py").read_bytes() == (KIT / "errors.py").read_bytes()


def test_a_missing_checkout_is_skipped(tmp_path: Path) -> None:
    result = _run(tmp_path)
    assert result.returncode == 0
    assert "skipped" in result.stdout
