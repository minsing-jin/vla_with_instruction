import importlib
import json
import subprocess
import sys
from pathlib import Path

import pytest

from instr_vla.core.types import AtomicAction
from instr_vla.inject.base import ActionInjectionError
from instr_vla.inject.dry_run import DryRunActionInjector
from instr_vla.inject.local import LocalActionInjector


def test_dry_run_injector_writes_jsonl(tmp_path):
    actions = [AtomicAction("CLICK", {"x": 1, "y": 2, "button": "LEFT"})]
    log_path = tmp_path / "actions.jsonl"
    summary = DryRunActionInjector(log_path).inject(actions)
    assert summary["injected_count"] == 1
    payload = json.loads(log_path.read_text(encoding="utf-8").strip())
    assert payload["action_type"] == "CLICK"


def test_local_injector_reports_missing_pyautogui(monkeypatch):
    real_import = importlib.import_module

    def fake_import(name, *args, **kwargs):
        if name == "pyautogui":
            raise ImportError("missing")
        return real_import(name, *args, **kwargs)

    monkeypatch.setattr(importlib, "import_module", fake_import)
    with pytest.raises(ActionInjectionError, match="pyautogui is not installed"):
        LocalActionInjector().inject([AtomicAction("NOOP", {})])


def test_inject_actions_cli_dry_run(tmp_path):
    actions_path = tmp_path / "actions.json"
    actions_path.write_text(json.dumps([{"action_type": "CLICK", "payload": {"x": 1, "y": 2, "button": "LEFT"}, "timestamp": 1.0}]), encoding="utf-8")
    log_path = tmp_path / "actions.jsonl"
    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "instr_vla.cli",
            "inject-actions",
            "--backend",
            "dry-run",
            "--actions-file",
            str(actions_path),
            "--log-path",
            str(log_path),
        ],
        check=True,
        capture_output=True,
        text=True,
    )
    payload = json.loads(result.stdout)
    assert payload["backend"] == "dry-run"
    assert log_path.exists()


def test_inject_actions_cli_accepts_session_actions_payload(tmp_path):
    actions_path = tmp_path / "actions.json"
    actions_path.write_text(json.dumps({"actions": [{"action_type": "CLICK", "payload": {"x": 1, "y": 2, "button": "LEFT"}, "timestamp": 1.0}]}), encoding="utf-8")
    log_path = tmp_path / "actions.jsonl"
    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "instr_vla.cli",
            "inject-actions",
            "--backend",
            "dry-run",
            "--actions-file",
            str(actions_path),
            "--log-path",
            str(log_path),
        ],
        check=True,
        capture_output=True,
        text=True,
    )
    payload = json.loads(result.stdout)
    assert payload["injected_count"] == 1
    assert log_path.exists()
