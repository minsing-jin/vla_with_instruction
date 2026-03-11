from __future__ import annotations

import json
import shutil
from itertools import product
from pathlib import Path

from instr_vla.policy.dataset import load_policy_cases, split_policy_cases
from instr_vla.policy.model import PolicyRecipeConfig, evaluate_policy_model, train_policy_model


def candidate_policy_recipes() -> list[PolicyRecipeConfig]:
    baseline = PolicyRecipeConfig()
    recipes = [baseline]
    for include_rule_text, include_control_text, include_summary, include_ui_elements, include_human_command, alpha in product(
        (False, True),
        (False, True),
        (True,),
        (False, True),
        (False, True),
        (0.5, 1.0),
    ):
        recipe = PolicyRecipeConfig(
            include_rule_text=include_rule_text,
            include_control_text=include_control_text,
            include_summary=include_summary,
            include_ui_elements=include_ui_elements,
            include_human_command=include_human_command,
            alpha=alpha,
        )
        if recipe != baseline and recipe not in recipes:
            recipes.append(recipe)
    recipes[1:] = sorted(recipes[1:], key=lambda r: (not r.include_rule_text, not r.include_control_text, not r.include_human_command, not r.include_ui_elements, r.alpha))
    return recipes


def run_policy_tuning(
    *,
    cases_path: str | Path,
    run_dir: str | Path,
    max_trials: int = 8,
    program_path: str | Path | None = None,
) -> dict:
    cases = load_policy_cases(cases_path)
    train_cases, val_cases = split_policy_cases(cases)
    candidates = candidate_policy_recipes()[: max(1, max_trials)]
    run_dir = Path(run_dir)
    run_dir.mkdir(parents=True, exist_ok=True)

    best_recipe = None
    best_metrics = None
    baseline_accuracy = None
    ledger_path = run_dir / "policy_ledger.jsonl"

    with ledger_path.open("w", encoding="utf-8") as ledger:
        for idx, recipe in enumerate(candidates):
            model = train_policy_model(train_cases, recipe)
            train_metrics = evaluate_policy_model(model, train_cases)
            val_metrics = evaluate_policy_model(model, val_cases)
            record = {
                "trial_id": f"policy-trial-{idx:03d}",
                "recipe": recipe.to_dict(),
                "train_metrics": train_metrics,
                "val_metrics": val_metrics,
            }
            ledger.write(json.dumps(record, ensure_ascii=False) + "\n")
            if idx == 0:
                baseline_accuracy = val_metrics["accuracy"]
            if best_metrics is None or val_metrics["accuracy"] > best_metrics["accuracy"]:
                best_recipe = recipe
                best_metrics = val_metrics
                (run_dir / "best_model.json").write_text(json.dumps(model.to_dict(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    assert best_recipe is not None and best_metrics is not None
    (run_dir / "best_recipe.json").write_text(json.dumps(best_recipe.to_dict(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (run_dir / "best_val_metrics.json").write_text(json.dumps(best_metrics, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    if program_path and Path(program_path).exists():
        shutil.copy2(program_path, run_dir / "policy_program.md")
    result = {
        "baseline_accuracy": baseline_accuracy,
        "best_accuracy": best_metrics["accuracy"],
        "improvement": best_metrics["accuracy"] - float(baseline_accuracy or 0.0),
        "best_recipe": best_recipe.to_dict(),
        "best_recipe_path": str(run_dir / "best_recipe.json"),
        "best_model_path": str(run_dir / "best_model.json"),
        "ledger_path": str(ledger_path),
    }
    (run_dir / "result.json").write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return result
