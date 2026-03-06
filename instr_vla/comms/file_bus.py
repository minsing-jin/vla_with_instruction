from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from instr_vla.comms.base import MessageBus


class FileBus(MessageBus):
    def __init__(self, root: str | Path) -> None:
        self.root = Path(root)
        self.root.mkdir(parents=True, exist_ok=True)

    def publish(self, channel: str, event: dict[str, Any]) -> None:
        path = self.root / f"{channel}.jsonl"
        with path.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(event, ensure_ascii=False) + "\n")
