# vla_with_instruction

`vla_with_instruction` is a rule-conditioned, multi-game desktop agent platform.
It targets whole-desktop games where the system receives game rules and controls as text, compiles them into a normalized `GameSpec`, captures desktop observations, plans high-level intents, and delegates low-latency execution to an action specialist.

## Design Goals
- Generalize across desktop games through explicit `GameSpec` text conditioning.
- Support both autonomous play and immediate HITL commands.
- Keep `tiny_vla` intact as an executor-only baseline.
- Allow `tiny_vla` to be used as an optional executor backend.
- Make research iteration first-class through experiment logging, agent roles, and loss-loop utilities.

## Architecture
- `instr_vla.core`: schemas for `GameSpec`, `Observation`, `Intent`, `AtomicAction`.
- `instr_vla.specs`: heuristic compiler from raw rule/control text into `GameSpec`.
- `instr_vla.desktop`: local desktop capture plus deterministic fixture capture.
- `instr_vla.strategist`: rule-conditioned strategist baselines.
- `instr_vla.session`: one-shot orchestration and persistent run artifact logging.
- `instr_vla.executor`: executor abstraction and optional `tiny_vla` adapter.
- `instr_vla.agents`: expert-agent role registry.
- `instr_vla.comms`: file bus plus Slack/Discord placeholders.
- `instr_vla.research`: experiment registry and strategy memory.
- `instr_vla.loop`: loss-minimization loop utilities.

## Optional tiny_vla dependency
If `tiny_vla` is installed or available at `TINY_VLA_PATH`, the adapter can resolve it.
Example:
```bash
export TINY_VLA_PATH=/Users/jinminseong/Desktop/tiny_vla
python -m instr_vla.cli resolve-tiny-vla
```

## Desktop capture
Best-effort local capture uses the optional `desktop` extra.
```bash
pip install '.[desktop]'
python -m instr_vla.cli capture-observation --backend local --out-dir /tmp/ivla_obs
```

macOS notes:
- grant Screen Recording permission for capture
- grant Accessibility permission for future input injection flows
- run inside an active GUI session

For deterministic offline tests and CI, use the fixture backend instead.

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

Capture a deterministic fixture observation:
```bash
python -m instr_vla.cli capture-observation \
  --backend fixture \
  --image-path tests/fixtures/pixel.png \
  --out-dir /tmp/ivla_fixture_obs \
  --summary "turn ready" \
  --ui-element "end turn button"
```

Run the whole one-shot flow and persist a run directory:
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

That creates:
- `/tmp/ivla_session/manifest.json`
- `/tmp/ivla_session/session_bundle.json`
- `/tmp/ivla_session/game_spec.json`
- `/tmp/ivla_session/observation.json`
- `/tmp/ivla_session/intent.json`
- `/tmp/ivla_session/executor_command.json`
- `/tmp/ivla_session/frames/*`

Inspect roles and run tests:
```bash
python -m instr_vla.cli agent-roles
python -m instr_vla.cli resolve-tiny-vla
pytest -q
```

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
