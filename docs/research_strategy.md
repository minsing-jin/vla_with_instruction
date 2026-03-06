# Research Strategy

## Core hypothesis
Generalization across desktop games should come from explicit rule/control conditioning plus a split strategist/executor architecture, not from a single monolithic action model.

## Strategy backlog
1. Rule-conditioned strategist prompts and structured `GameSpec` compiler
- Motivation: VIMA, MineDojo, Voyager
- Measure: higher zero-shot success on unseen games with identical executor

2. Optional executor specialization via `tiny_vla`
- Motivation: RT-1, OpenVLA, Octo
- Measure: lower p95 latency and higher action success on repeated desktop motifs

3. Failure-driven data refresh
- Motivation: DAgger
- Measure: better recovery and less repeated failure on hard states

4. Better action density modeling
- Motivation: Diffusion Policy
- Measure: smoother cursor/key trajectories and more stable rollout success

5. Multi-agent experiment governance
- Motivation: AutoGen, MetaGPT
- Measure: fewer duplicated experiments and faster convergence on strategy choices

## Initial evaluation matrix
- Zero-shot generalization by game family
- HITL override latency
- Success@budget
- p95 action latency
- Recovery success after injected failure
- Rule-following violations per rollout
