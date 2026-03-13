# Codex Handoff For `vla_with_instruction`

## Scope
Implement in `/Users/jinminseong/Desktop/vla_with_instruction`.
Do not migrate this work back into `tiny_vla`.

`tiny_vla` remains the executor-only baseline and optional dependency.
`vla_with_instruction` is the main repo for rule-conditioned, multi-game, whole-desktop instruction-following VLA research.

## Current Status
- repo: `/Users/jinminseong/Desktop/vla_with_instruction`
- branch: `main`
- HEAD: `32fe420`
- working tree: clean at handoff time
- tests: `34 passed`
- latest verified command:
  - `python3 -m instr_vla.cli research-cycle --benchmark-cases examples/benchmark_cases.json --policy-cases examples/policy_cases.json --run-dir /tmp/ivla_cycle_final --max-config-trials 6 --max-policy-trials 8`

## Product Direction
The target system is not just an executor.
It is a `rule-conditioned multi-game desktop game agent platform` with these properties:
- accepts game rules and controls as text
- compiles them into normalized machine-usable structure
- supports autonomous play and HITL commands
- uses expert-agent discussion to improve training strategy
- keeps research iteration file-backed and Ralph-loop friendly
- can optionally delegate low-latency execution to `tiny_vla`

## What Is Already Implemented

### Core direction
- Rule/control text -> `GameSpec`
- Observation capture -> `Observation`
- Deterministic strategist baseline -> `Intent`
- Optional `tiny_vla` adapter -> executor-facing command
- One-shot run artifact persistence
- Dry-run and local injection backends
- Deterministic benchmark evaluator
- Bounded config search loop
- Lightweight learned policy training/tuning loop
- Expert-agent role registry and file-bus transport
- Expert-agent discussion synthesis
- Combined research cycle that turns optimization outputs into a next-plan artifact

### Key files
- `instr_vla/core/types.py`
- `instr_vla/specs/compiler.py`
- `instr_vla/desktop/base.py`
- `instr_vla/desktop/local.py`
- `instr_vla/desktop/fixture.py`
- `instr_vla/strategist/baseline.py`
- `instr_vla/session/runner.py`
- `instr_vla/session/logging.py`
- `instr_vla/executor/scripted.py`
- `instr_vla/executor/tiny_vla_adapter.py`
- `instr_vla/inject/dry_run.py`
- `instr_vla/inject/local.py`
- `instr_vla/eval/benchmark.py`
- `instr_vla/policy/dataset.py`
- `instr_vla/policy/model.py`
- `instr_vla/policy/train.py`
- `instr_vla/autoresearch/loop.py`
- `instr_vla/autoresearch/policy_loop.py`
- `instr_vla/autoresearch/cycle.py`
- `instr_vla/research/discussion.py`
- `instr_vla/cli.py`
- `README.md`
- `docs/architecture.md`
- `docs/implementation_plan.md`
- `prd.json`
- `stories/S-001` ... `stories/S-016`

## What Was Verified
- `pytest -q` -> `34 passed`
- `python3 -m instr_vla.cli agent-roles`
- `python3 -m instr_vla.cli resolve-tiny-vla`
- `python3 -m instr_vla.cli compile-game-spec ...`
- `python3 -m instr_vla.cli capture-observation ...`
- `python3 -m instr_vla.cli session-once ...`
- `python3 -m instr_vla.cli session-actions ...`
- `python3 -m instr_vla.cli inject-actions ...`
- `python3 -m instr_vla.cli benchmark ...`
- `python3 -m instr_vla.cli auto-improve ...`
- `python3 -m instr_vla.cli train-policy ...`
- `python3 -m instr_vla.cli tune-policy ...`
- `python3 -m instr_vla.cli research-cycle ...`

## Important Constraint
Do not misrepresent the current system as a full neural VLA that can already learn real multi-game desktop play from rule text alone.
That is not done yet.

Current learned components are lightweight and bounded.
The current loop is useful because it defines the contracts, artifacts, and research iteration structure needed to upgrade into a real neural VLA training stack.

## Architecture Intent
Use a layered design:
1. `Rule/Control Compiler`
2. `Strategist`
3. `Action Specialist`
4. `Research Loop`

Interpretation:
- high-level reasoning and task decomposition live above low-latency action execution
- `tiny_vla` stays optional and isolated as executor backend
- discussion among expert agents produces explicit next experiments instead of chat-only text

## What Codex Should Work On Next
Priority order:

### P1. Build dataset generation from persisted run artifacts
Goal:
Turn `session-once` and future rollout artifacts into policy-training cases.

Expected work:
- new module such as `instr_vla/policy/build_dataset.py`
- input: run directories with `game_spec.json`, `observation.json`, `intent.json`, `executor_command.json`, `session_bundle.json`
- output: normalized labeled policy cases JSON
- CLI command such as `build-policy-dataset`
- tests for empty runs, malformed run dirs, deterministic case generation

Acceptance target:
- can convert run artifacts into reusable policy cases without manual editing
- output is deterministic and versionable

### P2. Connect real rollout/failure artifacts into learning loop
Goal:
Use actual run outcomes and failure packs as supervised improvement input instead of only curated examples.

Expected work:
- define failure-pack schema in this repo
- ingest failure traces and corrected labels into policy cases
- add a merge/update path for corrected labels
- expose CLI for merging corrections into datasets

Acceptance target:
- failed runs can be turned into updated training cases
- correction workflow is file-backed and testable

### P3. Replace lightweight policy with neural VLA training path
Goal:
Keep current interfaces but allow a real train/eval loop to plug in.

Expected work:
- add optional neural trainer module, likely under `instr_vla/policy/torch_*`
- keep current lightweight model as fallback baseline
- support train/val metrics, checkpoints, reproducible config snapshots
- wire into `tune-policy` or a new `train-neural-policy` / `tune-neural-policy`

Acceptance target:
- neural path is optional and does not break dependency-free baseline
- results are persisted in the same research-loop style

### P4. Upgrade research cycle from synthetic benchmarking to artifact-driven improvement
Goal:
Make `research-cycle` optimize against real datasets and run artifacts.

Expected work:
- allow `research-cycle` to consume generated datasets
- include policy dataset size/coverage metrics
- emit stronger next-plan artifacts tied to real failure modes

Acceptance target:
- research-cycle can operate on real collected artifacts, not only fixture cases

## What Codex Must Preserve
- `tiny_vla` is optional, not required
- deterministic offline tests must keep working
- file-backed artifacts are the source of truth, not chat
- every new loop feature needs executable verification
- keep docs/PRD/story artifacts synchronized with code changes
- do not remove the lightweight baseline until neural replacement is proven

## Validation Commands Codex Should Use
Use these as defaults while extending the repo:

```bash
cd /Users/jinminseong/Desktop/vla_with_instruction
pytest -q
python3 -m instr_vla.cli research-cycle \
  --benchmark-cases examples/benchmark_cases.json \
  --policy-cases examples/policy_cases.json \
  --run-dir /tmp/ivla_cycle_check \
  --max-config-trials 6 \
  --max-policy-trials 8
```

For the next dataset-builder slice, expected new validation shape:

```bash
python3 -m instr_vla.cli session-once ... --run-dir /tmp/ivla_run_a
python3 -m instr_vla.cli session-once ... --run-dir /tmp/ivla_run_b
python3 -m instr_vla.cli build-policy-dataset \
  --runs /tmp/ivla_run_a /tmp/ivla_run_b \
  --out /tmp/ivla_policy_cases_generated.json
pytest -q tests/test_policy_dataset_builder.py
```

## Ready-To-Paste Codex Prompt

```text
Work only in /Users/jinminseong/Desktop/vla_with_instruction.
Do not move this implementation into tiny_vla. tiny_vla must remain an optional executor dependency.

Read these first:
- README.md
- docs/architecture.md
- docs/implementation_plan.md
- docs/codex_handoff.md
- prd.json
- stories/S-015/story.md
- stories/S-016/story.md

Current state:
- HEAD is 32fe420
- pytest -q passes with 34 tests
- research-cycle CLI is implemented and verified
- current system supports rule/control text compilation, strategist baseline, optional tiny_vla adapter, run artifact logging, benchmark/config search, lightweight learned policy tuning, and expert-agent discussion synthesis

Your next task:
Implement P1 from docs/codex_handoff.md: build dataset generation from persisted run artifacts into policy-training cases.

Requirements:
- add code, tests, CLI wiring, docs, PRD/story updates, and executable evidence
- keep deterministic offline tests
- preserve existing interfaces unless there is a strong reason to change them
- if you add a new module, keep it file-backed and auditable
- update README.md, prd.json, E2E_EVIDENCE.md, progress.md, LESSONS.md, and create the new story artifacts

Definition of done:
- new dataset-builder tests pass
- full pytest still passes
- CLI smoke for build-policy-dataset passes
- output dataset file is generated from real run artifact directories
- docs and Ralph-loop artifacts are synchronized
```

## Notes For Future Codex Runs
- If you touch behavior significantly, add a new story instead of silently mutating old acceptance criteria.
- If you add optional heavy dependencies, isolate them behind extras and keep baseline tests dependency-free.
- If a feature only exists in chat and not in files, it does not exist.
