from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from pathlib import Path


@dataclass
class PolicyCase:
    case_id: str
    rule_text: str
    control_text: str
    text_summary: str
    ui_elements: list[str]
    human_command: str | None
    label: str

    def to_dict(self) -> dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict) -> "PolicyCase":
        return cls(**data)


def load_policy_cases(path: str | Path) -> list[PolicyCase]:
    payload = json.loads(Path(path).read_text(encoding="utf-8"))
    return [PolicyCase.from_dict(item) for item in payload]


def split_policy_cases(cases: list[PolicyCase], holdout_stride: int = 3) -> tuple[list[PolicyCase], list[PolicyCase]]:
    train: list[PolicyCase] = []
    val: list[PolicyCase] = []
    for idx, case in enumerate(cases, start=1):
        if idx % holdout_stride == 0:
            val.append(case)
        else:
            train.append(case)
    if not val:
        val = cases[-1:]
        train = cases[:-1]
    return train, val
