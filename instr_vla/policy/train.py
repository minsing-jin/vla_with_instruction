from __future__ import annotations

import json
from pathlib import Path

from instr_vla.policy.dataset import load_policy_cases, split_policy_cases
from instr_vla.policy.model import PolicyModel, PolicyRecipeConfig, evaluate_policy_model, train_policy_model


def train_policy_from_cases(
    *,
    cases_path: str | Path,
    out_dir: str | Path,
    recipe: PolicyRecipeConfig | None = None,
) -> dict:
    cases = load_policy_cases(cases_path)
    train_cases, val_cases = split_policy_cases(cases)
    model = train_policy_model(train_cases, recipe)
    train_metrics = evaluate_policy_model(model, train_cases)
    val_metrics = evaluate_policy_model(model, val_cases)

    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "model.json").write_text(json.dumps(model.to_dict(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (out_dir / "train_metrics.json").write_text(json.dumps(train_metrics, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (out_dir / "val_metrics.json").write_text(json.dumps(val_metrics, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    return {
        "model_path": str(out_dir / "model.json"),
        "train_metrics": train_metrics,
        "val_metrics": val_metrics,
    }


def load_policy_model(path: str | Path) -> PolicyModel:
    return PolicyModel.from_dict(json.loads(Path(path).read_text(encoding="utf-8")))
