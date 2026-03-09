# AutoImprove Program

Objective:
- Improve VLA surrogate benchmark score by tuning deterministic strategist behavior before learned training loops are attached.

Research loop:
1. Evaluate baseline strategist config on benchmark cases.
2. Sweep a bounded config search space.
3. Keep the best-scoring config only if score improves.
4. Persist ledger, best config, and best summary under a run directory.

Primary metrics:
- success_rate
- actionability_rate
- action_type_accuracy
- p95_latency_ms
- overall_score

Search space:
- objective_preference
- include_lose_constraints
- target_policy
- rationale_mode

Source inspiration:
- https://github.com/karpathy/autoresearch
