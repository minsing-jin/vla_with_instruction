from __future__ import annotations

import math
import re
from dataclasses import asdict, dataclass, field

from instr_vla.policy.dataset import PolicyCase


@dataclass(frozen=True)
class PolicyRecipeConfig:
    include_rule_text: bool = False
    include_control_text: bool = False
    include_summary: bool = True
    include_ui_elements: bool = True
    include_human_command: bool = True
    alpha: float = 1.0

    def to_dict(self) -> dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict) -> "PolicyRecipeConfig":
        return cls(**{**asdict(cls()), **data})


@dataclass
class PolicyModel:
    recipe: PolicyRecipeConfig
    class_doc_counts: dict[str, int] = field(default_factory=dict)
    token_counts: dict[str, dict[str, int]] = field(default_factory=dict)
    class_total_tokens: dict[str, int] = field(default_factory=dict)
    vocabulary: list[str] = field(default_factory=list)

    def to_dict(self) -> dict:
        return {
            "recipe": self.recipe.to_dict(),
            "class_doc_counts": self.class_doc_counts,
            "token_counts": self.token_counts,
            "class_total_tokens": self.class_total_tokens,
            "vocabulary": self.vocabulary,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "PolicyModel":
        return cls(
            recipe=PolicyRecipeConfig.from_dict(data["recipe"]),
            class_doc_counts=data.get("class_doc_counts", {}),
            token_counts=data.get("token_counts", {}),
            class_total_tokens=data.get("class_total_tokens", {}),
            vocabulary=data.get("vocabulary", []),
        )

    def predict(self, case: PolicyCase) -> str:
        tokens = featurize_case(case, self.recipe)
        classes = sorted(self.class_doc_counts)
        total_docs = sum(self.class_doc_counts.values()) or 1
        vocab_size = max(1, len(self.vocabulary))
        best_label = classes[0]
        best_score = float("-inf")
        for label in classes:
            prior = math.log((self.class_doc_counts[label] + self.recipe.alpha) / (total_docs + self.recipe.alpha * len(classes)))
            score = prior
            token_table = self.token_counts.get(label, {})
            total_tokens = self.class_total_tokens.get(label, 0)
            for token in tokens:
                count = token_table.get(token, 0)
                score += math.log((count + self.recipe.alpha) / (total_tokens + self.recipe.alpha * vocab_size))
            if score > best_score:
                best_score = score
                best_label = label
        return best_label


def tokenize(text: str) -> list[str]:
    return re.findall(r"[a-z0-9_]+", text.lower())


def build_case_text(case: PolicyCase, recipe: PolicyRecipeConfig) -> str:
    parts: list[str] = []
    if recipe.include_rule_text:
        parts.append(case.rule_text)
    if recipe.include_control_text:
        parts.append(case.control_text)
    if recipe.include_summary:
        parts.append(case.text_summary)
    if recipe.include_ui_elements and case.ui_elements:
        parts.append(" ".join(case.ui_elements))
    if recipe.include_human_command and case.human_command:
        parts.append(case.human_command)
    return " ".join(parts).strip()


def featurize_case(case: PolicyCase, recipe: PolicyRecipeConfig) -> list[str]:
    return tokenize(build_case_text(case, recipe))


def train_policy_model(cases: list[PolicyCase], recipe: PolicyRecipeConfig | None = None) -> PolicyModel:
    recipe = recipe or PolicyRecipeConfig()
    model = PolicyModel(recipe=recipe)
    vocab: set[str] = set()
    for case in cases:
        label = case.label
        tokens = featurize_case(case, recipe)
        model.class_doc_counts[label] = model.class_doc_counts.get(label, 0) + 1
        table = model.token_counts.setdefault(label, {})
        model.class_total_tokens[label] = model.class_total_tokens.get(label, 0) + len(tokens)
        for token in tokens:
            table[token] = table.get(token, 0) + 1
            vocab.add(token)
    model.vocabulary = sorted(vocab)
    return model


def evaluate_policy_model(model: PolicyModel, cases: list[PolicyCase]) -> dict:
    predictions = []
    correct = 0
    for case in cases:
        predicted = model.predict(case)
        is_correct = predicted == case.label
        predictions.append({
            "case_id": case.case_id,
            "predicted": predicted,
            "label": case.label,
            "correct": is_correct,
        })
        correct += int(is_correct)
    accuracy = correct / len(cases) if cases else 0.0
    return {"accuracy": accuracy, "predictions": predictions, "case_count": len(cases), "recipe": model.recipe.to_dict()}
