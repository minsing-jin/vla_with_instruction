# Evidence: S-009

- summary: Session run artifacts verified through direct persistence and CLI run-dir output.

## Commands
- `pytest -q tests/test_session_logging.py` rc=0
- `python3 -m instr_vla.cli session-once --title 'Arena Ops' --genre tactics --rule-text 'Win: capture two zones. Lose: if all operatives are down.' --control-text $'Left Click: select operative\nR: reload\nCTRL+1: control group one' --capture-backend fixture --image-path tests/fixtures/pixel.png --run-dir /tmp/ivla_session_artifacts --summary 'operators waiting' --ui-element 'deploy button' --human-command 'click deploy' --resolve-executor` rc=0
