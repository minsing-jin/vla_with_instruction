# Architecture

## Recommended stack
- `Rule/Control Compiler`: turns text rules and controls into normalized `GameSpec`.
- `Desktop Observer`: captures the current desktop state into normalized `Observation` objects.
- `Strategist`: configurable deterministic policy over `GameSpec`, observation summaries, and HITL commands.
- `Session Runner`: orchestrates compiler -> observer -> strategist -> optional executor command generation and persists run artifacts.
- `Scripted Atomic Executor`: converts simple intents into concrete atomic actions for dry-run and surrogate evaluation.
- `Action Injector`: dry-run logging or best-effort local GUI injection.
- `Benchmark Evaluator`: scores the system on deterministic fixture cases.
- `AutoImprove Loop`: bounded config search that keeps the best-scoring strategist config.
- `Action Specialist`: optional `tiny_vla` backend for executor-facing command generation.
- `Research Loop`: manages experiments, strategy notes, evaluation evidence, and future Ralph-loop automation.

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
