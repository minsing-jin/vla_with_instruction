import json
import subprocess
import sys
from pathlib import Path

from instr_vla.core.types import Observation
from instr_vla.session.runner import run_session_once


FIXTURES = Path(__file__).parent / "fixtures"
PIXEL = FIXTURES / "pixel.png"
OBSERVATION_JSON = FIXTURES / "observation.json"


def test_run_session_once_with_fixture_capture(tmp_path):
    bundle = run_session_once(
        title="Arena Ops",
        genre="tactics",
        rule_text="Win: capture two zones. Lose: if all operatives are down.",
        control_text="Left Click: select operative\nR: reload\nCTRL+1: control group one",
        capture_backend="fixture",
        out_dir=tmp_path,
        image_path=str(PIXEL),
        cursor=(7, 9),
        summary="operators waiting",
        ui_elements=["deploy button"],
        human_command="click deploy",
        resolve_executor=True,
    )
    payload = bundle.to_dict()
    assert payload["game_spec"]["game_id"] == "arena-ops"
    assert payload["observation"]["cursor"] == [7, 9]
    assert payload["intent"]["objective"] == "click deploy"
    assert payload["executor_command"]["skill"] == "CLICK_UI"
    assert Path(payload["observation"]["frame_path"]).exists()


def test_run_session_once_with_prebuilt_observation():
    observation = Observation.from_dict(json.loads(OBSERVATION_JSON.read_text(encoding="utf-8")))
    bundle = run_session_once(
        title="Battle Desk",
        genre="strategy",
        rule_text="Win: destroy the enemy HQ.",
        control_text="Left Click: select unit\nSPACE: end turn",
        observation=observation,
        resolve_executor=False,
    )
    assert bundle.observation.text_summary == observation.text_summary
    assert bundle.intent.source == "strategist"


def test_session_once_cli_with_fixture_capture(tmp_path):
    out_path = tmp_path / "bundle.json"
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
            "--out-dir",
            str(tmp_path / "session_obs"),
            "--summary",
            "operators waiting",
            "--ui-element",
            "deploy button",
            "--human-command",
            "click deploy",
            "--resolve-executor",
            "--out",
            str(out_path),
        ],
        check=True,
    )
    payload = json.loads(out_path.read_text(encoding="utf-8"))
    assert payload["intent"]["source"] == "hitl"
    assert payload["executor_command"]["cmd_id"] == payload["intent"]["intent_id"]
