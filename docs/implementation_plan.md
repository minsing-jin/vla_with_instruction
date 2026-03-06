# Implementation Plan

1. Define normalized schemas for games, observations, intents, actions, experiments, and agent roles.
2. Build a deterministic strategist baseline that prioritizes HITL commands and falls back to rule-conditioned objectives.
3. Add an optional `tiny_vla` executor adapter with clean availability detection.
4. Add research primitives: experiment registry, strategy memory, and a reusable loss loop.
5. Add CLI entrypoints for baseline planning, role inspection, experiment logging, and adapter resolution.
6. Add tests covering schemas, strategist behavior, adapter resolution, registry logging, and loss-loop convergence.
7. Add loop-ready `AGENTS.md`, `prd.md`, and `prd.json` for future Dokkebi execution.
