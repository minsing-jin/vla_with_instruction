# Architecture

## Recommended stack
- `Rule/Control Compiler`: turns text rules and controls into normalized `GameSpec`.
- `Desktop Observer`: captures the current desktop state into normalized `Observation` objects.
- `Strategist`: reasons over `GameSpec`, observation summaries, and HITL commands to produce intents.
- `Session Runner`: orchestrates compiler -> observer -> strategist -> optional executor command generation and persists run artifacts.
- `Action Specialist`: executes low-latency actions, optionally through `tiny_vla`.
- `Research Loop`: manages experiments, training strategy notes, evaluation evidence, and future Ralph-loop automation.

## Why a split model
A single large model is a bad fit for the target KPI because reasoning latency and action latency are coupled. The recommended split keeps planning low-frequency and execution high-frequency.

## Expert agents
- `research_lead`: proposes experiments grounded in papers.
- `data_curator`: improves dataset coverage, DAgger criteria, and hard-negative mining.
- `trainer`: owns training recipes and convergence criteria.
- `evaluator`: owns generalization, latency, and failure-pack metrics.
- `strategist_architect`: evolves prompt/game-spec structure for rule conditioning.
- `safety_reviewer`: forbidden actions, recovery policy, and stuck heuristics.
- `coordination_bot`: bridges file artifacts and Slack/Discord transports.
