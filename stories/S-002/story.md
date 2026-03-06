# Story S-002: Rule-conditioned strategist baseline

## Goal
Rule-conditioned strategist baseline

## Acceptance Criteria
- Prioritize HITL command when present
- Fall back to rule-conditioned objective selection when HITL is absent
- Emit deterministic intent outputs for identical inputs

## Non-goals
- Learned strategist model

## Risks
- Overly weak heuristics for unseen games
