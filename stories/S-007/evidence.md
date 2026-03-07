# Evidence: S-007

- summary: Desktop observation backends verified through fixture capture and graceful local dependency failure.

## Commands
- `pytest -q tests/test_desktop_capture.py` rc=0
- `python3 -m instr_vla.cli capture-observation --backend fixture --image-path tests/fixtures/pixel.png --out-dir /tmp/ivla_capture --summary 'turn ready' --ui-element 'end turn button'` rc=0
