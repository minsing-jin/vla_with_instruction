from __future__ import annotations

import hashlib
import json
from dataclasses import asdict, dataclass

from instr_vla.core.types import GameSpec, Intent, Observation
from instr_vla.strategist.base import Strategist


@dataclass(frozen=True)
class StrategistConfig:
    objective_preference: tuple[str, ...] = ("ui_element", "win_condition", "safe_progress")
    include_lose_constraints: bool = True
    target_policy: str = "ui_element"
    rationale_mode: str = "summary_first"

    def to_dict(self) -> dict:
        payload = asdict(self)
        payload["objective_preference"] = list(self.objective_preference)
        return payload

    @classmethod
    def from_dict(cls, data: dict) -> "StrategistConfig":
        return cls(
            objective_preference=tuple(data.get("objective_preference", cls().objective_preference)),
            include_lose_constraints=bool(data.get("include_lose_constraints", cls().include_lose_constraints)),
            target_policy=data.get("target_policy", cls().target_policy),
            rationale_mode=data.get("rationale_mode", cls().rationale_mode),
        )


class RuleConditionedStrategist(Strategist):
    def __init__(self, config: StrategistConfig | None = None) -> None:
        self.config = config or StrategistConfig()

    def plan(self, game_spec: GameSpec, observation: Observation, human_command: str | None = None) -> Intent:
        if human_command:
            objective = human_command.strip()
            rationale = "Human-in-the-loop command overrides autonomous planning."
            source = "hitl"
        else:
            objective = self._derive_objective(game_spec, observation)
            rationale = self._derive_rationale(game_spec, observation)
            source = "strategist"
        config_blob = json.dumps(self.config.to_dict(), sort_keys=True)
        intent_id = hashlib.sha1(f"{game_spec.game_id}:{objective}:{source}:{config_blob}".encode("utf-8")).hexdigest()[:12]
        return Intent(
            intent_id=intent_id,
            objective=objective,
            rationale=rationale,
            target=self._pick_target(observation),
            constraints=list(game_spec.lose_conditions) if self.config.include_lose_constraints else [],
            source=source,
        )

    def _derive_objective(self, game_spec: GameSpec, observation: Observation) -> str:
        candidates = {
            "win_condition": game_spec.win_conditions[0] if game_spec.win_conditions else "",
            "ui_element": f"interact with {observation.ui_elements[0]}" if observation.ui_elements else "",
            "safe_progress": f"follow controls for {game_spec.title} and make safe progress",
        }
        for key in self.config.objective_preference:
            candidate = candidates.get(key, "")
            if candidate:
                return candidate
        return candidates["safe_progress"]

    def _derive_rationale(self, game_spec: GameSpec, observation: Observation) -> str:
        summary = observation.text_summary or "No summary available"
        win_target = ", ".join(game_spec.win_conditions[:1]) or "safe progress"
        if self.config.rationale_mode == "rule_first":
            return f"Rules first: {game_spec.rule_text[:120]} | Observation: {summary}"
        return f"Observation summary suggests next progress step. Rules: {game_spec.rule_text[:120]} | Goal: {win_target}"

    def _pick_target(self, observation: Observation) -> str | None:
        if self.config.target_policy == "ui_element" and observation.ui_elements:
            return observation.ui_elements[0]
        return None
