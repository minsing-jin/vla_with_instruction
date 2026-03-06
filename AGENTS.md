# AGENTS

## Platform Roles
### research-lead
- Input: experiment history, paper notes, validation failures
- Output: next experiment proposals and training strategy updates

### data-curator
- Input: recordings, dataset manifests, failure packs
- Output: improved sampling, DAgger merge policy, hard-example queues

### trainer
- Input: dataset path, recipe, convergence criteria
- Output: checkpoints, metrics, convergence reports

### evaluator
- Input: checkpoints, game specs, rollout traces
- Output: generalization, latency, and failure analyses

### strategist-architect
- Input: game rules, controls, observation summaries
- Output: `GameSpec` structure and strategist prompts/policies

### safety-reviewer
- Input: action traces and recovery policies
- Output: blocked-action lists, stuck heuristics, recovery updates

### coordination-bot
- Input: role outputs and transport config
- Output: file-bus events and transport adapter messages

## Ralph Loop Contract Addendum (auto-appended)
### specify-gidometa
- Contract missing in existing AGENTS.md; define input/output for `specify-gidometa`.

### planner
- Contract missing in existing AGENTS.md; define input/output for `planner`.

### context-scribe
- Contract missing in existing AGENTS.md; define input/output for `context-scribe`.

### implementer
- Contract missing in existing AGENTS.md; define input/output for `implementer`.

### testsmith
- Contract missing in existing AGENTS.md; define input/output for `testsmith`.

### verifier
- Contract missing in existing AGENTS.md; define input/output for `verifier`.

### reviewer
- Contract missing in existing AGENTS.md; define input/output for `reviewer`.

### show-me-the-hook
- Contract missing in existing AGENTS.md; define input/output for `show-me-the-hook`.

### qa dr.strange
- Contract missing in existing AGENTS.md; define input/output for `qa dr.strange`.

### issue tiger
- Contract missing in existing AGENTS.md; define input/output for `issue tiger`.
