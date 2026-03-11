# Architecture

## Recommended stack
- `Rule/Control Compiler`: turns text rules and controls into normalized `GameSpec`.
- `Desktop Observer`: captures the current desktop state into normalized `Observation` objects.
- `Strategist`: configurable deterministic policy over `GameSpec`, observation summaries, and HITL commands.
- `Session Runner`: orchestrates compiler -> observer -> strategist -> optional executor command generation and persists run artifacts.
- `Scripted Atomic Executor`: converts simple intents into concrete atomic actions for dry-run and surrogate evaluation.
- `Action Injector`: dry-run logging or best-effort local GUI injection.
- `Benchmark Evaluator`: scores the system on deterministic fixture cases.
- `Config Search Loop`: bounded strategist config search that keeps the best-scoring configuration.
- `Learned Policy`: dependency-free action-label model over labeled text/observation cases.
- `Policy Tuning Loop`: bounded recipe search that keeps the best validation-accuracy model.
- `Discussion Synthesizer`: converts optimization results into role-specific messages and a concrete next-plan artifact.
- `Combined Research Cycle`: runs config search, policy tuning, discussion publishing, and next-plan generation in one bounded loop.
- `Action Specialist`: optional `tiny_vla` backend for executor-facing command generation.
- `Research Loop`: manages experiments, strategy notes, evaluation evidence, and future Ralph-loop automation.
