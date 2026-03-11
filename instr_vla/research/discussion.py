from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

from instr_vla.agents.roles import default_roles
from instr_vla.comms.file_bus import FileBus


@dataclass
class AgentMessage:
    role: str
    channel: str
    summary: str
    recommendations: list[str]
    payload: dict[str, Any]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def synthesize_discussion(config_result: dict, policy_result: dict) -> list[AgentMessage]:
    messages: list[AgentMessage] = []
    config_improvement = float(config_result.get("improvement", 0.0))
    policy_improvement = float(policy_result.get("improvement", 0.0))
    best_config = config_result.get("best_config", {})
    best_recipe = policy_result.get("best_recipe", {})

    messages.append(
        AgentMessage(
            role="evaluator",
            channel="eval",
            summary=f"Strategist score improved by {config_improvement:.3f}; policy accuracy improved by {policy_improvement:.3f}.",
            recommendations=[
                "Keep the current benchmark suite as a regression gate.",
                "Add harder real-run artifact cases to reduce surrogate overfitting.",
            ],
            payload={
                "best_score": config_result.get("best_score"),
                "best_accuracy": policy_result.get("best_accuracy"),
            },
        )
    )
    messages.append(
        AgentMessage(
            role="strategist_architect",
            channel="strategy",
            summary="Config search favors win-condition-first planning with explicit targets.",
            recommendations=[
                "Adopt the best strategist config as the default planning profile.",
                "Collect more cases where UI-first planning fails against rule-first planning.",
            ],
            payload={"best_config": best_config},
        )
    )
    messages.append(
        AgentMessage(
            role="trainer",
            channel="train",
            summary="Policy tuning found a higher-accuracy recipe over labeled cases.",
            recommendations=[
                "Promote the best recipe to the learned-policy baseline.",
                "Expand labeled policy cases from persisted run artifacts.",
            ],
            payload={"best_recipe": best_recipe},
        )
    )
    messages.append(
        AgentMessage(
            role="data_curator",
            channel="data",
            summary="Current learned-policy gains depend on a small labeled case set.",
            recommendations=[
                "Build policy datasets from session run artifacts.",
                "Prioritize hard negatives where click and press labels are easily confused.",
            ],
            payload={"policy_case_growth_needed": True},
        )
    )
    messages.append(
        AgentMessage(
            role="research_lead",
            channel="research",
            summary="Next experiment should connect persisted runs to learned-policy training and real rollout evaluation.",
            recommendations=[
                "Implement dataset builder from run directories to policy cases.",
                "Use the tuned strategist config and tuned policy recipe as the next baseline package.",
            ],
            payload={
                "next_experiment": "run-artifact-to-policy-dataset",
                "config_result": config_result,
                "policy_result": policy_result,
            },
        )
    )
    messages.append(
        AgentMessage(
            role="coordination_bot",
            channel="ops",
            summary="Discussion synthesized and ready for file-bus or Slack/Discord relay.",
            recommendations=[
                "Publish messages to all role channels.",
                "Record a next-plan artifact for the following Ralph iteration.",
            ],
            payload={"message_count": len(messages) + 1},
        )
    )
    return messages


def publish_discussion(messages: list[AgentMessage], bus_root: str | Path) -> dict:
    bus = FileBus(bus_root)
    for message in messages:
        bus.publish(message.channel, message.to_dict())
    summary = {
        "bus_root": str(bus_root),
        "channels": sorted({message.channel for message in messages}),
        "message_count": len(messages),
    }
    Path(bus_root).mkdir(parents=True, exist_ok=True)
    (Path(bus_root) / "discussion_summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return summary


def write_next_plan(messages: list[AgentMessage], out_path: str | Path) -> dict:
    next_plan = {
        "next_steps": [recommendation for message in messages for recommendation in message.recommendations[:1]],
        "roles": [message.role for message in messages],
    }
    Path(out_path).write_text(json.dumps(next_plan, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return next_plan
