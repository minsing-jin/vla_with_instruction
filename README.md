# vla_with_instruction

`vla_with_instruction` is a rule-conditioned, multi-game desktop agent platform.
It turns game rules and controls into a normalized `GameSpec`, captures desktop observations, plans high-level intents, and delegates low-latency execution to a scripted executor or an optional `tiny_vla` backend.

The repo also includes bounded self-improvement loops inspired by `autoresearch`:
- strategist config search over deterministic benchmark cases
- lightweight policy training and recipe tuning over labeled action cases
- expert-agent discussion synthesis and a combined research cycle that emits the next experiment plan

Source inspiration: https://github.com/karpathy/autoresearch

## What the system does

The current stack is organized as:
- `Rule/Control Compiler`: raw game text -> normalized `GameSpec`
- `Desktop Observer`: local or fixture-based `Observation` capture
- `Strategist`: deterministic intent planner conditioned on rules, observations, and HITL commands
- `Session Runner`: one-shot orchestration plus persisted run artifacts
- `Scripted Executor`: intent -> atomic actions
- `Action Injector`: dry-run logging or best-effort local GUI injection
- `Benchmark + Research Loop`: deterministic evaluation, config search, policy tuning, and discussion artifacts

This is not yet a full neural desktop VLA. The learned parts are intentionally lightweight and bounded so the repo can serve as a stable research scaffold.

## Repository layout

- `instr_vla/core`: schemas for `GameSpec`, `Observation`, `Intent`, and `AtomicAction`
- `instr_vla/specs`: compiler from rule/control text into `GameSpec`
- `instr_vla/desktop`: local desktop capture and deterministic fixture capture
- `instr_vla/strategist`: rule-conditioned strategist baseline
- `instr_vla/session`: one-shot orchestration and run artifact persistence
- `instr_vla/executor`: scripted atomic executor and optional `tiny_vla` adapter
- `instr_vla/inject`: dry-run and local action injection backends
- `instr_vla/eval`: deterministic benchmark evaluator
- `instr_vla/policy`: dependency-free policy dataset, model, and training stack
- `instr_vla/autoresearch`: config search, policy tuning, and combined research cycle
- `instr_vla/agents`: expert-agent role registry
- `instr_vla/research`: experiment registry, strategy memory, and discussion synthesis
- `examples`: benchmark and policy case fixtures
- `tests`: offline regression coverage

## Install

Create a virtual environment and install the package in editable mode:

```bash
cd /Users/jinminseong/Desktop/vla_with_instruction
python3 -m venv .venv
source .venv/bin/activate
pip install -e '.[dev]'
```

Optional extras:

```bash
pip install -e '.[desktop]'
```

After installation, you can use either:
- `ivla ...`
- `python3 -m instr_vla.cli ...`

Examples below use `python3 -m instr_vla.cli` because it works even before shell entrypoints are on your path.

## Quickstart

### 1. Inspect available commands

```bash
python3 -m instr_vla.cli --help
python3 -m instr_vla.cli agent-roles
```

### 2. Compile rules and controls into a `GameSpec`

```bash
python3 -m instr_vla.cli compile-game-spec \
  --title "Battle Desk" \
  --genre strategy \
  --rule-text "Win: destroy the enemy HQ. Lose: if your HQ is destroyed." \
  --control-text $'Left Click: select unit\nRight Click: move selected unit\nSPACE: end turn' \
  --out /tmp/battle_desk.json
```

### 3. Run a one-shot offline session

```bash
python3 -m instr_vla.cli session-once \
  --title "Arena Ops" \
  --genre tactics \
  --rule-text "Win: capture two zones. Lose: if all operatives are down." \
  --control-text $'Left Click: select operative\nR: reload\nCTRL+1: control group one' \
  --capture-backend fixture \
  --image-path tests/fixtures/pixel.png \
  --run-dir /tmp/ivla_session \
  --summary "operators waiting" \
  --ui-element "deploy button" \
  --human-command "click deploy" \
  --resolve-executor
```

This writes a reusable run directory under `/tmp/ivla_session`.

### 4. Generate atomic actions and dry-run inject them

```bash
python3 -m instr_vla.cli session-actions \
  --title "Arena Ops" \
  --genre tactics \
  --rule-text "Win: click deploy." \
  --control-text $'Left Click: select operative' \
  --observation-json tests/fixtures/observation.json \
  --out /tmp/ivla_actions.json

python3 -m instr_vla.cli inject-actions \
  --backend dry-run \
  --actions-file /tmp/ivla_actions.json \
  --log-path /tmp/ivla_actions.jsonl
```

## Core workflows

### Deterministic benchmark and strategist search

```bash
python3 -m instr_vla.cli benchmark --cases examples/benchmark_cases.json

python3 -m instr_vla.cli auto-improve \
  --cases examples/benchmark_cases.json \
  --run-dir /tmp/ivla_auto \
  --max-trials 6
```

### Lightweight policy training and tuning

```bash
python3 -m instr_vla.cli train-policy \
  --cases examples/policy_cases.json \
  --out-dir /tmp/ivla_policy

python3 -m instr_vla.cli tune-policy \
  --cases examples/policy_cases.json \
  --run-dir /tmp/ivla_policy_tune \
  --max-trials 8
```

### Full research cycle

```bash
python3 -m instr_vla.cli research-cycle \
  --benchmark-cases examples/benchmark_cases.json \
  --policy-cases examples/policy_cases.json \
  --run-dir /tmp/ivla_cycle \
  --max-config-trials 6 \
  --max-policy-trials 8
```

## Optional `tiny_vla` integration

If `tiny_vla` is installed or available at `TINY_VLA_PATH`, the adapter can resolve it:

```bash
export TINY_VLA_PATH=/Users/jinminseong/Desktop/tiny_vla
python3 -m instr_vla.cli resolve-tiny-vla
```

`tiny_vla` remains optional and isolated as an executor backend. The repo should still work in fully offline, deterministic mode without it.

## Desktop capture and local injection

Best-effort capture and GUI injection require the `desktop` extra:

```bash
pip install -e '.[desktop]'
python3 -m instr_vla.cli capture-observation --backend local --out-dir /tmp/ivla_obs
```

macOS requirements:
- grant Screen Recording permission for capture
- grant Accessibility permission for local input injection
- run inside an active GUI session

For CI, testing, and reproducible experiments, prefer the `fixture` capture backend and `dry-run` injector.

## Output artifacts

`session-once` persists a reusable run bundle.

`auto-improve` writes:
- `best_config.json`
- `best_summary.json`
- `ledger.jsonl`
- `experiment_registry.jsonl`
- `result.json`
- `program.md`

`tune-policy` writes:
- `best_recipe.json`
- `best_model.json`
- `best_val_metrics.json`
- `policy_ledger.jsonl`
- `result.json`
- `policy_program.md`

`research-cycle` writes:
- `strategist/*`
- `policy/*`
- `bus/*`
- `next_plan.json`
- `cycle_result.json`

## Development and verification

Run the default regression suite:

```bash
pytest -q
```

Useful smoke checks:

```bash
python3 -m instr_vla.cli agent-roles
python3 -m instr_vla.cli benchmark --cases examples/benchmark_cases.json
python3 -m instr_vla.cli research-cycle \
  --benchmark-cases examples/benchmark_cases.json \
  --policy-cases examples/policy_cases.json \
  --run-dir /tmp/ivla_cycle_check
```

## Roles and docs

- `AGENTS.md`: role contracts for loop-oriented agent workflows
- `docs/architecture.md`: stack overview
- `docs/implementation_plan.md`: ordered implementation milestones
- `docs/codex_handoff.md`: current handoff context and next recommended slice

## Research seeds

The default strategy draws inspiration from:
- RT-1: https://arxiv.org/abs/2212.06817
- RT-2: https://arxiv.org/abs/2307.15818
- VIMA: https://arxiv.org/abs/2210.03094
- OpenVLA: https://arxiv.org/abs/2406.09246
- Octo: https://arxiv.org/abs/2405.12213
- MineDojo: https://arxiv.org/abs/2206.08853
- Voyager: https://arxiv.org/abs/2305.16291
- DAgger: https://proceedings.mlr.press/v15/ross11a.html
- Diffusion Policy: https://arxiv.org/abs/2303.04137
- AutoGen: https://arxiv.org/abs/2308.08155
- MetaGPT: https://arxiv.org/abs/2308.00352
- AutoResearch inspiration: https://github.com/karpathy/autoresearch
