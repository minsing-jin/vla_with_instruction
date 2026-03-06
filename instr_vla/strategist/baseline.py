from __future__ import annotations

import hashlib

from instr_vla.core.types import GameSpec, Intent, Observation
from instr_vla.strategist.base import Strategist


class RuleConditionedStrategist(Strategist):
    def plan(self, game_spec: GameSpec, observation: Observation, human_command: str | None = None) -> Intent:
        if human_command:
            objective = human_command.strip()
            rationale = "Human-in-the-loop command overrides autonomous planning."
            source = "hitl"
        else:
            objective = self._derive_objective(game_spec, observation)
            rationale = self._derive_rationale(game_spec, observation)
            source = "strategist"
        intent_id = hashlib.sha1(f"{game_spec.game_id}:{objective}:{source}".encode("utf-8")).hexdigest()[:12]
        return Intent(
            intent_id=intent_id,
            objective=objective,
            rationale=rationale,
            target=self._pick_target(observation),
            constraints=list(game_spec.lose_conditions),
            source=source,
        )

    def _derive_objective(self, game_spec: GameSpec, observation: Observation) -> str:
        if game_spec.win_conditions:
            return game_spec.win_conditions[0]
        if observation.ui_elements:
            return f"interact with {observation.ui_elements[0]}"
        return f"follow controls for {game_spec.title} and make safe progress"

    def _derive_rationale(self, game_spec: GameSpec, observation: Observation) -> str:
        if observation.text_summary:
            return f"Observation summary suggests next progress step. Rules: {game_spec.rule_text[:120]}"
        return f"Use rule text and controls to optimize for: {', '.join(game_spec.win_conditions[:1]) or 'safe progress'}"

    def _pick_target(self, observation: Observation) -> str | None:
        return observation.ui_elements[0] if observation.ui_elements else None
