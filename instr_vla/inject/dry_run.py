from __future__ import annotations

import json
from pathlib import Path

from instr_vla.core.types import AtomicAction
from instr_vla.inject.base import ActionInjector


class DryRunActionInjector(ActionInjector):
    def __init__(self, log_path: str | Path | None = None) -> None:
        self.log_path = Path(log_path) if log_path else None

    def inject(self, actions: list[AtomicAction]) -> dict:
        if self.log_path:
            self.log_path.parent.mkdir(parents=True, exist_ok=True)
            with self.log_path.open("a", encoding="utf-8") as handle:
                for action in actions:
                    handle.write(json.dumps(action.to_dict(), ensure_ascii=False) + "\n")
        return {
            "backend": "dry-run",
            "injected_count": len(actions),
            "log_path": str(self.log_path) if self.log_path else None,
            "action_types": [action.action_type for action in actions],
        }
