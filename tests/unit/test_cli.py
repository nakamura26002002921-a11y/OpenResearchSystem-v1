from __future__ import annotations

import copy
import json
import subprocess
import sys
from pathlib import Path

import pytest

from openresearch.cli import EXIT_ERROR, EXIT_INVALID, EXIT_OK, main

ROOT = Path(__file__).resolve().parents[2]
EXAMPLE = ROOT / "examples" / "experiment-plan.example.json"


def test_help_exits_zero(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as exc:
        main(["--help"])
    assert exc.value.code == 0
    assert "validate-plan" in capsys.readouterr().out


def test_module_entrypoint_runs() -> None:
    result = subprocess.run(
        [sys.executable, "-m", "openresearch", "--help"], capture_output=True, text=True
    )
    assert result.returncode == 0
    assert "openresearch" in result.stdout


def test_valid_plan_accepted() -> None:
    assert main(["validate-plan", str(EXAMPLE)]) == EXIT_OK


def test_schema_violation_rejected(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    data = json.loads(EXAMPLE.read_text(encoding="utf-8"))
    bad = copy.deepcopy(data)
    del bad["engine"]
    path = tmp_path / "bad.json"
    path.write_text(json.dumps(bad), encoding="utf-8")
    assert main(["validate-plan", str(path)]) == EXIT_INVALID
    assert "engine" in capsys.readouterr().err


def test_approval_not_required_is_rejected(tmp_path: Path) -> None:
    data = json.loads(EXAMPLE.read_text(encoding="utf-8"))
    data["approval"]["required"] = False
    path = tmp_path / "noapproval.json"
    path.write_text(json.dumps(data), encoding="utf-8")
    assert main(["validate-plan", str(path)]) == EXIT_INVALID


def test_missing_file(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["validate-plan", str(tmp_path / "nope.json")]) == EXIT_ERROR
    assert "file not found" in capsys.readouterr().err


def test_invalid_json(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    path = tmp_path / "broken.json"
    path.write_text("{not json", encoding="utf-8")
    assert main(["validate-plan", str(path)]) == EXIT_ERROR
    assert "invalid JSON" in capsys.readouterr().err
