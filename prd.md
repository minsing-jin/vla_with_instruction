# VLA With Instruction PRD

## Story: Core schemas and game specification
ID: S-001
Priority: 1
Acceptance Criteria:
- Provide normalized schemas for `GameSpec`, `Observation`, `Intent`, and `AtomicAction`
- Support roundtrip serialization for all core schemas
- Make rule text and control text first-class fields
Non-goals:
- Full planner implementation
Constraints:
- Keep schemas executor-friendly and transport-safe
Dependencies:
- None
Risks:
- Schema drift between strategist and executor
Success Metrics:
- Schema tests pass

## Story: Rule-conditioned strategist baseline
ID: S-002
Priority: 2
Acceptance Criteria:
- Prioritize HITL command when present
- Fall back to rule-conditioned objective selection when HITL is absent
- Emit deterministic intent outputs for identical inputs
Non-goals:
- Learned strategist model
Constraints:
- Baseline must be explainable and testable
Dependencies:
- S-001
Risks:
- Overly weak heuristics for unseen games
Success Metrics:
- Strategist tests pass

## Story: Optional tiny_vla executor adapter
ID: S-003
Priority: 3
Acceptance Criteria:
- Detect installed `tiny_vla` or sibling path via environment variable
- Report adapter availability without crashing when missing
- Convert intents into executor-facing command payloads
Non-goals:
- Tight runtime coupling to `tiny_vla`
Constraints:
- `tiny_vla` remains optional
Dependencies:
- S-001
Risks:
- Import path ambiguity
Success Metrics:
- Adapter tests pass

## Story: Research loop primitives
ID: S-004
Priority: 4
Acceptance Criteria:
- Add experiment registry logging
- Add strategy memory store with paper references
- Add a reusable loss loop with convergence criteria
Non-goals:
- Full distributed training system
Constraints:
- Make results auditable and deterministic
Dependencies:
- S-001
Risks:
- Convergence criteria become misleading
Success Metrics:
- Registry and loss-loop tests pass

## Story: Agent roles and transports
ID: S-005
Priority: 5
Acceptance Criteria:
- Define expert-agent role registry
- Add file-bus transport
- Add Slack/Discord placeholders with clear extension points
Non-goals:
- Live network integration
Constraints:
- Keep transport abstraction separate from reasoning logic
Dependencies:
- S-001
Risks:
- Overcoupling agent orchestration and model logic
Success Metrics:
- Role and transport tests pass
