# vla_with_instruction

`vla_with_instruction` is a rule-conditioned, multi-game desktop agent platform.
It is designed for whole-desktop games where the system receives game rules and controls as text, then plans high-level intents and delegates low-latency execution to an action specialist.

## Design Goals
- Generalize across desktop games through explicit `GameSpec` text conditioning.
- Support both autonomous play and immediate HITL commands.
- Keep `tiny_vla` intact as an executor-only baseline.
- Allow `tiny_vla` to be used as an optional executor backend.
- Make research iteration first-class through experiment logging, agent roles, and loss-loop utilities.

## Architecture
- `instr_vla.core`: schemas for `GameSpec`, `Observation`, `Intent`, `AtomicAction`.
- `instr_vla.strategist`: rule-conditioned strategist baselines.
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

## Quickstart
```bash
python -m instr_vla.cli agent-roles
python -m instr_vla.cli resolve-tiny-vla
python -m instr_vla.cli baseline-intent --game-spec examples/game_spec.json --observation examples/observation.json --human-command "click end turn"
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
