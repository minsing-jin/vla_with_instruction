import json
import subprocess
import sys

from instr_vla.specs.compiler import compile_game_spec, parse_control_line


def test_parse_control_line_supports_mouse_and_keyboard_bindings():
    click = parse_control_line("Left Click: select unit")
    hotkey = parse_control_line("CTRL+R = reload last save")
    assert click is not None
    assert click.device == "mouse"
    assert click.trigger == "Left Click"
    assert hotkey is not None
    assert hotkey.device == "keyboard"
    assert hotkey.trigger == "CTRL+R"


def test_compile_game_spec_extracts_conditions_and_actions():
    spec = compile_game_spec(
        title="Battle Desk",
        genre="strategy",
        rule_text="""
        Win: destroy the enemy HQ.
        Lose: if your HQ is destroyed.
        Avoid: clicking the red self-destruct button.
        """,
        control_text="""
        Left Click: select unit
        Right Click: move selected unit
        SPACE: end turn
        CTRL+S: quick save
        Mouse Wheel: zoom camera
        """,
    )
    assert spec.game_id == "battle-desk"
    assert spec.win_conditions == ["destroy the enemy HQ"]
    assert "if your HQ is destroyed" in spec.lose_conditions
    assert "clicking the red self-destruct button" in spec.lose_conditions
    assert [control.trigger for control in spec.controls][:2] == ["Left Click", "Right Click"]
    assert "CLICK" in spec.allowed_action_types
    assert "MOVE_TO" in spec.allowed_action_types
    assert "KEY" in spec.allowed_action_types
    assert "HOTKEY" in spec.allowed_action_types
    assert "SCROLL" in spec.allowed_action_types
    assert spec.metadata["compiled_from_text"] is True


def test_compile_game_spec_cli_writes_json(tmp_path):
    out_path = tmp_path / "compiled.json"
    subprocess.run(
        [
            sys.executable,
            "-m",
            "instr_vla.cli",
            "compile-game-spec",
            "--title",
            "Arena Ops",
            "--genre",
            "tactics",
            "--rule-text",
            "Win: capture two zones. Lose: if all operatives are down.",
            "--control-text",
            "Left Click: select operative\nR: reload\nCTRL+1: control group one",
            "--out",
            str(out_path),
        ],
        check=True,
    )
    payload = json.loads(out_path.read_text(encoding="utf-8"))
    assert payload["game_id"] == "arena-ops"
    assert payload["controls"][0]["trigger"] == "Left Click"
    assert payload["win_conditions"] == ["capture two zones"]
