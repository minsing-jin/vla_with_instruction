from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any


@dataclass
class ControlBinding:
    name: str
    trigger: str
    device: str = "keyboard"
    description: str = ""

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "ControlBinding":
        return cls(**data)


@dataclass
class GameSpec:
    game_id: str
    title: str
    genre: str
    rule_text: str
    control_text: str
    controls: list[ControlBinding] = field(default_factory=list)
    win_conditions: list[str] = field(default_factory=list)
    lose_conditions: list[str] = field(default_factory=list)
    allowed_action_types: list[str] = field(default_factory=lambda: ["CLICK", "KEY", "HOTKEY", "MOVE_TO"])
    metadata: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        data = asdict(self)
        data["controls"] = [control.to_dict() for control in self.controls]
        return data

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "GameSpec":
        controls = [ControlBinding.from_dict(item) for item in data.get("controls", [])]
        return cls(
            game_id=data["game_id"],
            title=data["title"],
            genre=data["genre"],
            rule_text=data["rule_text"],
            control_text=data["control_text"],
            controls=controls,
            win_conditions=data.get("win_conditions", []),
            lose_conditions=data.get("lose_conditions", []),
            allowed_action_types=data.get("allowed_action_types", ["CLICK", "KEY", "HOTKEY", "MOVE_TO"]),
            metadata=data.get("metadata", {}),
        )


@dataclass
class Observation:
    timestamp: float
    frame_path: str = ""
    text_summary: str = ""
    ui_elements: list[str] = field(default_factory=list)
    cursor: tuple[int, int] = (0, 0)
    metadata: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        data = asdict(self)
        data["cursor"] = list(self.cursor)
        return data

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Observation":
        cursor = data.get("cursor", [0, 0])
        return cls(
            timestamp=float(data["timestamp"]),
            frame_path=data.get("frame_path", ""),
            text_summary=data.get("text_summary", ""),
            ui_elements=data.get("ui_elements", []),
            cursor=(int(cursor[0]), int(cursor[1])),
            metadata=data.get("metadata", {}),
        )


@dataclass
class Intent:
    intent_id: str
    objective: str
    rationale: str
    target: str | None = None
    constraints: list[str] = field(default_factory=list)
    source: str = "strategist"

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Intent":
        return cls(**data)


@dataclass
class AtomicAction:
    action_type: str
    payload: dict[str, Any]
    timestamp: float | None = None

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "AtomicAction":
        return cls(**data)
