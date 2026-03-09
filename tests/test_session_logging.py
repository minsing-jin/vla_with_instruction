import json
import subprocess
import sys
from pathlib import Path

from instr_vla.session.logging import persist_session_bundle
from instr_vla.session.runner import run_session_once


FIXTURES = Path(__file__).parent / "fixtures"
PIXEL = FIXTURES / "pixel.png"


def build_bundle(tmp_path):
    return run_session_once(
        title="Arena Ops",
        genre="tactics",
        rule_text="Win: capture two zones. Lose: if all operatives are down.",
        control_text="Left Click: select operative\nR: reload\nCTRL+1: control group one",
        capture_backend="fixture",
        out_dir=tmp_path / "capture",
        image_path=str(PIXEL),
        summary="operators waiting",
        ui_elements=["deploy button"],
        human_command="click deploy",
        resolve_executor=True,
    )


def test_persist_session_bundle_writes_manifest_and_components(tmp_path):
    bundle = build_bundle(tmp_path)
    manifest = persist_session_bundle(bundle, tmp_path / "run")
    assert Path(manifest["files"]["session_bundle"]).exists()
    assert Path(manifest["files"]["game_spec"]).exists()
    assert Path(manifest["files"]["observation"]).exists()
    assert Path(manifest["files"]["intent"]).exists()
    assert Path(manifest["files"]["executor_command"]).exists()
    loaded_manifest = json.loads((tmp_path / "run" / "manifest.json").read_text(encoding="utf-8"))
    assert loaded_manifest["game_id"] == "arena-ops"
    assert loaded_manifest["intent_id"] == bundle.intent.intent_id


def test_session_once_cli_can_persist_run_directory(tmp_path):
    run_dir = tmp_path / "run_dir"
    subprocess.run(
        [
            sys.executable,
            "-m",
            "instr_vla.cli",
            "session-once",
            "--title",
            "Arena Ops",
            "--genre",
            "tactics",
            "--rule-text",
            "Win: capture two zones. Lose: if all operatives are down.",
            "--control-text",
            "Left Click: select operative\nR: reload\nCTRL+1: control group one",
            "--capture-backend",
            "fixture",
            "--image-path",
            str(PIXEL),
            "--run-dir",
            str(run_dir),
            "--summary",
            "operators waiting",
            "--ui-element",
            "deploy button",
            "--human-command",
            "click deploy",
            "--resolve-executor",
        ],
        check=True,
        capture_output=True,
        text=True,
    )
    manifest = json.loads((run_dir / "manifest.json").read_text(encoding="utf-8"))
    assert manifest["game_id"] == "arena-ops"
    assert (run_dir / "session_bundle.json").exists()
    assert (run_dir / "frames").exists()
