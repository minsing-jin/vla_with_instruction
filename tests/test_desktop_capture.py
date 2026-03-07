import importlib
import json
import subprocess
import sys
from pathlib import Path

import pytest

from instr_vla.desktop.base import DesktopCaptureError
from instr_vla.desktop.fixture import FixtureDesktopObserver
from instr_vla.desktop.local import LocalDesktopObserver


FIXTURES = Path(__file__).parent / "fixtures"
PIXEL = FIXTURES / "pixel.png"


def test_fixture_desktop_observer_copies_image(tmp_path):
    observer = FixtureDesktopObserver(PIXEL, cursor=(12, 34), metadata={"game_id": "demo"})
    observation = observer.capture_observation(tmp_path, text_summary="turn ready", ui_elements=["end turn button"])
    assert Path(observation.frame_path).exists()
    assert Path(observation.frame_path).read_bytes() == PIXEL.read_bytes()
    assert observation.cursor == (12, 34)
    assert observation.ui_elements == ["end turn button"]
    assert observation.metadata["backend"] == "fixture"
    assert observation.metadata["game_id"] == "demo"


def test_local_observer_reports_missing_mss(monkeypatch, tmp_path):
    real_import = importlib.import_module

    def fake_import(name, *args, **kwargs):
        if name in {"mss", "mss.tools"}:
            raise ImportError("missing optional dependency")
        return real_import(name, *args, **kwargs)

    monkeypatch.setattr(importlib, "import_module", fake_import)
    with pytest.raises(DesktopCaptureError, match="mss is not installed"):
        LocalDesktopObserver().capture_observation(tmp_path)


def test_capture_observation_cli_with_fixture_backend(tmp_path):
    out_dir = tmp_path / "capture"
    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "instr_vla.cli",
            "capture-observation",
            "--backend",
            "fixture",
            "--image-path",
            str(PIXEL),
            "--out-dir",
            str(out_dir),
            "--summary",
            "turn ready",
            "--ui-element",
            "end turn button",
            "--cursor",
            "9,11",
        ],
        check=True,
        capture_output=True,
        text=True,
    )
    payload = json.loads(result.stdout)
    assert payload["text_summary"] == "turn ready"
    assert payload["cursor"] == [9, 11]
    assert payload["metadata"]["backend"] == "fixture"
    assert Path(payload["frame_path"]).exists()
