from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any


@dataclass
class AgentRole:
    name: str
    purpose: str
    inputs: list[str]
    outputs: list[str]
    default_channel: str
    paper_refs: list[str]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def default_roles() -> list[AgentRole]:
    return [
        AgentRole(
            name="research_lead",
            purpose="Turn paper evidence into next-step training strategy.",
            inputs=["experiment history", "paper notes", "validation failures"],
            outputs=["experiment proposals", "strategy updates"],
            default_channel="research",
            paper_refs=["https://arxiv.org/abs/2308.08155", "https://arxiv.org/abs/2308.00352"],
        ),
        AgentRole(
            name="data_curator",
            purpose="Improve dataset coverage and DAgger policy.",
            inputs=["recordings", "dataset manifests", "failure packs"],
            outputs=["sampling plan", "hard examples", "merge policy"],
            default_channel="data",
            paper_refs=["https://proceedings.mlr.press/v15/ross11a.html"],
        ),
        AgentRole(
            name="trainer",
            purpose="Own training recipes and convergence criteria.",
            inputs=["dataset path", "recipe", "checkpoints"],
            outputs=["metrics", "checkpoints", "convergence reports"],
            default_channel="train",
            paper_refs=["https://arxiv.org/abs/2406.09246", "https://arxiv.org/abs/2405.12213"],
        ),
        AgentRole(
            name="evaluator",
            purpose="Measure generalization, latency, and failure modes.",
            inputs=["checkpoints", "game specs", "rollout traces"],
            outputs=["eval reports", "failure analyses"],
            default_channel="eval",
            paper_refs=["https://arxiv.org/abs/2307.15818"],
        ),
        AgentRole(
            name="strategist_architect",
            purpose="Evolve rule conditioning and intent format.",
            inputs=["game rules", "controls", "observations"],
            outputs=["GameSpec revisions", "prompt/policy updates"],
            default_channel="strategy",
            paper_refs=["https://arxiv.org/abs/2210.03094", "https://arxiv.org/abs/2206.08853", "https://arxiv.org/abs/2305.16291"],
        ),
        AgentRole(
            name="safety_reviewer",
            purpose="Review unsafe actions, stuck behavior, and recovery policy.",
            inputs=["action traces", "recovery rules"],
            outputs=["blocked actions", "safety notes"],
            default_channel="safety",
            paper_refs=["https://arxiv.org/abs/2212.06817"],
        ),
        AgentRole(
            name="coordination_bot",
            purpose="Bridge file artifacts with Slack/Discord transport adapters.",
            inputs=["role outputs", "bus events"],
            outputs=["transport messages", "thread references"],
            default_channel="ops",
            paper_refs=["https://arxiv.org/abs/2308.08155"],
        ),
    ]
