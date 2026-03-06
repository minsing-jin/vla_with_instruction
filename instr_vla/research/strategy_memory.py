from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any


@dataclass
class StrategyNote:
    hypothesis: str
    status: str
    paper_refs: list[str]
    evidence: str = ""

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


class StrategyMemory:
    def __init__(self, path: str | Path) -> None:
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)

    def write(self, notes: list[StrategyNote]) -> None:
        payload = [note.to_dict() for note in notes]
        self.path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")

    def read(self) -> list[StrategyNote]:
        if not self.path.exists():
            return []
        return [StrategyNote(**item) for item in json.loads(self.path.read_text(encoding="utf-8"))]
