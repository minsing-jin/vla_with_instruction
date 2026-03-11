# vla_with_instruction

`vla_with_instruction` is a rule-conditioned, multi-game desktop agent platform.
It targets whole-desktop games where the system receives game rules and controls as text, compiles them into a normalized `GameSpec`, captures desktop observations, plans high-level intents, and delegates low-latency execution to an action specialist.

The repository now includes three self-improvement layers inspired by `autoresearch`:
- strategist config search over deterministic benchmark cases
- learned policy recipe tuning over labeled action cases
- expert-agent discussion synthesis plus a combined research cycle that turns results into the next experiment plan

Source inspiration: https://github.com/karpathy/autoresearch

## Design Goals
- Generalize across desktop games through explicit `GameSpec` text conditioning.
- Support both autonomous play and immediate HITL commands.
- Keep `tiny_vla` intact as an executor-only baseline.
- Allow `tiny_vla` to be used as an optional executor backend.
- Make research iteration first-class through experiment logging, benchmark evaluation, bounded self-improvement loops, lightweight learned-policy tuning, and agent-to-agent discussion artifacts.

## Architecture
- `instr_vla.core`: schemas for `GameSpec`, `Observation`, `Intent`, `AtomicAction`.
- `instr_vla.specs`: heuristic compiler from raw rule/control text into `GameSpec`.
- `instr_vla.desktop`: local desktop capture plus deterministic fixture capture.
- `instr_vla.strategist`: configurable deterministic strategist baseline.
- `instr_vla.session`: one-shot orchestration and persistent run artifact logging.
- `instr_vla.executor`: scripted atomic executor plus optional `tiny_vla` adapter.
- `instr_vla.inject`: dry-run and local action injection backends.
- `instr_vla.eval`: surrogate benchmark evaluator.
- `instr_vla.policy`: dependency-free learned policy dataset/model/train stack.
- `instr_vla.autoresearch`: bounded config-search, learned-policy recipe tuning, and combined research-cycle loops.
- `instr_vla.agents`: expert-agent role registry.
- `instr_vla.comms`: file bus plus Slack/Discord placeholders.
- `instr_vla.research`: experiment registry, strategy memory, and deterministic discussion synthesis.
- `instr_vla.loop`: loss-minimization loop utilities.

## Optional tiny_vla dependency
If `tiny_vla` is installed or available at `TINY_VLA_PATH`, the adapter can resolve it.
Example:
```bash
export TINY_VLA_PATH=/Users/jinminseong/Desktop/tiny_vla
python -m instr_vla.cli resolve-tiny-vla
```

## Desktop capture and injection
Best-effort local capture/injection uses the optional `desktop` extra.
```bash
pip install '.[desktop]'
python -m instr_vla.cli capture-observation --backend local --out-dir /tmp/ivla_obs
```

macOS notes:
- grant Screen Recording permission for capture
- grant Accessibility permission for input injection
- run inside an active GUI session

For deterministic offline tests and CI, use the fixture backend and dry-run injector instead.

## Quickstart
Compile text rules into a normalized `GameSpec`:
```bash
python -m instr_vla.cli compile-game-spec \
  --title "Battle Desk" \
  --genre strategy \
  --rule-text "Win: destroy the enemy HQ. Lose: if your HQ is destroyed." \
  --control-text $'Left Click: select unit\nRight Click: move selected unit\nSPACE: end turn' \
  --out /tmp/battle_desk.json
```

Run the one-shot flow and persist a run directory:
```bash
python -m instr_vla.cli session-once \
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

Generate atomic actions and dry-run inject them:
```bash
python -m instr_vla.cli session-actions \
  --title "Arena Ops" \
  --genre tactics \
  --rule-text "Win: click deploy." \
  --control-text $'Left Click: select operative' \
  --observation-json tests/fixtures/observation.json \
  --out /tmp/ivla_actions.json
python -m instr_vla.cli inject-actions \
  --backend dry-run \
  --actions-file /tmp/ivla_actions.json \
  --log-path /tmp/ivla_actions.jsonl
```

Run strategist benchmark and config search:
```bash
python -m instr_vla.cli benchmark --cases examples/benchmark_cases.json
python -m instr_vla.cli auto-improve \
  --cases examples/benchmark_cases.json \
  --run-dir /tmp/ivla_auto \
  --max-trials 6
```

Train and tune the lightweight learned policy:
```bash
python -m instr_vla.cli train-policy \
  --cases examples/policy_cases.json \
  --out-dir /tmp/ivla_policy
python -m instr_vla.cli tune-policy \
  --cases examples/policy_cases.json \
  --run-dir /tmp/ivla_policy_tune \
  --max-trials 8
```

Run the full expert-agent research cycle:
```bash
python -m instr_vla.cli research-cycle \
  --benchmark-cases examples/benchmark_cases.json \
  --policy-cases examples/policy_cases.json \
  --run-dir /tmp/ivla_cycle \
  --max-config-trials 6 \
  --max-policy-trials 8
```

Inspect roles and run tests:
```bash
python -m instr_vla.cli agent-roles
pytest -q
```

## Self-improvement outputs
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

## Research Seeds
The default strategy is inspired by:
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
