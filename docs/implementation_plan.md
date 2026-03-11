# Implementation Plan

1. Define normalized schemas for games, observations, intents, actions, experiments, and agent roles.
2. Build a deterministic strategist baseline that prioritizes HITL commands and falls back to rule-conditioned objectives.
3. Add an optional `tiny_vla` executor adapter with clean availability detection.
4. Add research primitives: experiment registry, strategy memory, and a reusable loss loop.
5. Add CLI entrypoints for baseline planning, role inspection, experiment logging, adapter resolution, and game-spec compilation.
6. Add tests covering schemas, strategist behavior, adapter resolution, registry logging, loss-loop convergence, and text-to-spec compilation.
7. Normalize raw rules and controls into `GameSpec` before strategist/executor coupling.
8. Add desktop observation backends with a local best-effort path and a deterministic fixture path.
9. Add a one-shot session runner that compiles rules, obtains an observation, plans an intent, and emits an optional executor command.
10. Persist one-shot runs as reusable artifact directories for future evaluator/trainer loops.
11. Add action injection backends and a scripted atomic executor for dry-run execution.
12. Add benchmark evaluation over deterministic fixture cases.
13. Add an autoresearch-inspired self-improvement loop that searches strategist configs against benchmark objective.
14. Add a dependency-free learned policy training path over labeled cases.
15. Add a bounded recipe-tuning loop for the learned policy.
16. Add deterministic expert-agent discussion synthesis over config and policy results.
17. Add a combined research-cycle command that runs tuning plus discussion and persists next-step artifacts.
18. Add loop-ready `AGENTS.md`, `prd.md`, and `prd.json` for future Dokkebi execution.
