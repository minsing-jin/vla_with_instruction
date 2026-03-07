# Evidence: S-006

- summary: Raw text compilation path verified.

## Commands
- `pytest -q tests/test_spec_compiler.py` rc=0
- `python3 -m instr_vla.cli compile-game-spec --title 'Battle Desk' --genre strategy --rule-text 'Win: destroy the HQ. Lose: if your HQ is destroyed.' --control-text $'Left Click: select unit\nSPACE: end turn' --out /tmp/ivla_compiled_spec.json` rc=0
- `python3 -m instr_vla.cli baseline-intent --game-spec /tmp/ivla_compiled_spec.json --observation examples/observation.json --human-command 'click end turn' --resolve-executor` rc=0
