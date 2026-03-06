from instr_vla.core.types import AtomicAction, ControlBinding, GameSpec, Intent, Observation


def test_game_spec_roundtrip():
    spec = GameSpec(
        game_id="g1",
        title="Game",
        genre="desktop",
        rule_text="follow the rules",
        control_text="click to play",
        controls=[ControlBinding(name="click", trigger="mouse_left")],
        win_conditions=["win"],
        lose_conditions=["lose"],
    )
    rebuilt = GameSpec.from_dict(spec.to_dict())
    assert rebuilt.game_id == "g1"
    assert rebuilt.controls[0].trigger == "mouse_left"


def test_observation_roundtrip():
    obs = Observation(timestamp=1.0, text_summary="summary", ui_elements=["button"], cursor=(1, 2))
    rebuilt = Observation.from_dict(obs.to_dict())
    assert rebuilt.cursor == (1, 2)
    assert rebuilt.ui_elements == ["button"]


def test_intent_and_action_roundtrip():
    intent = Intent(intent_id="i1", objective="click ready", rationale="human asked", source="hitl")
    action = AtomicAction(action_type="CLICK", payload={"x": 1, "y": 2})
    assert Intent.from_dict(intent.to_dict()).objective == "click ready"
    assert AtomicAction.from_dict(action.to_dict()).payload["x"] == 1
