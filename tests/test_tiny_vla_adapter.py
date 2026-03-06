from instr_vla.core.types import GameSpec, Intent
from instr_vla.executor.tiny_vla_adapter import TinyVLAExecutorAdapter, resolve_tiny_vla


def test_resolve_tiny_vla_returns_resolution():
    resolution = resolve_tiny_vla("/definitely/missing/path")
    assert resolution.available is False
    assert "not found" in resolution.reason


def test_adapter_maps_intent_to_command():
    adapter = TinyVLAExecutorAdapter("/definitely/missing/path")
    spec = GameSpec(game_id="g1", title="Game", genre="desktop", rule_text="", control_text="")
    intent = Intent(intent_id="i1", objective="click end turn", rationale="rule")
    cmd = adapter.intent_to_command(intent, spec)
    assert cmd["cmd_id"] == "i1"
    assert cmd["skill"] == "CLICK_UI"
