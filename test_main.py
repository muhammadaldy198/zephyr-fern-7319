import os
import subprocess
import sys
from pathlib import Path

ENTRY = "fix(auth): reject expired tokens before login checks"
ROOT = Path(__file__).resolve().parent


def run_entry(tmp_path):
    out = tmp_path / "entry.txt"
    env = dict(os.environ)
    env["ENTRY_PATH"] = str(out)
    result = subprocess.run(
        [sys.executable, str(ROOT / "main.py")],
        env=env,
        capture_output=True,
        text=True,
        timeout=30,
    )
    assert result.returncode == 0, result.stderr
    return out.read_bytes()


def test_clean_run_meets_gate(tmp_path):
    raw = run_entry(tmp_path)
    text = raw.decode("utf-8")
    assert text == ENTRY
    assert 1 <= len(text) <= 100
    assert len(raw) == len(text.encode("utf-8"))
    assert text.strip() == text
    assert "\n" not in text
    assert "!" not in text
    assert text.startswith("fix(auth): ")


def test_deterministic_two_runs(tmp_path):
    assert run_entry(tmp_path) == run_entry(tmp_path)
