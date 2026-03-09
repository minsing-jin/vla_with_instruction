import json
from pathlib import Path

from instr_vla.core.types import GameSpec, Observation
from instr_vla.strategist.baseline import RuleConditionedStrategist, StrategistConfig


FIXTURES = Path(__file__).parent / "fixtures"


def load_spec_and_obs():
    spec = GameSpec.from_dict(json.loads((FIXTURES / "game_spec.json").read_text(encoding="utf-8")))
    obs = Observation.from_dict(json.loads((FIXTURES / "observation.json").read_text(encoding="utf-8")))
    return spec, obs


def test_hitl_command_has_priority():
    spec, obs = load_spec_and_obs()
    intent = RuleConditionedStrategist().plan(spec, obs, "click ready")
    assert intent.source == "hitl"
    assert intent.objective == "click ready"


def test_rule_conditioned_fallback_is_deterministic():
    spec, obs = load_spec_and_obs()
    strategist = RuleConditionedStrategist()
    a = strategist.plan(spec, obs)
    b = strategist.plan(spec, obs)
    assert a.objective == b.objective
    assert a.intent_id == b.intent_id


def test_config_can_prioritize_win_conditions():
    spec, obs = load_spec_and_obs()
    strategist = RuleConditionedStrategist(StrategistConfig(objective_preference=("win_condition", "ui_element", "safe_progress")))
    intent = strategist.plan(spec, obs)
    assert intent.objective == spec.win_conditions[0]
