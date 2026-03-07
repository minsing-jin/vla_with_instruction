# Context Pack (2026-03-07T01:55:00+09:00)

## Summary
- Existing system could reason over observations but had no observation backend inside the new repo.
- Added deterministic fixture capture for tests and best-effort local capture for real desktops.
- Local capture is intentionally optional and fails with explicit dependency or permission guidance.

## Reproduction
- `python3 -m instr_vla.cli capture-observation --backend fixture --image-path tests/fixtures/pixel.png --out-dir /tmp/ivla_capture --summary 'turn ready' --ui-element 'end turn button'`

## Next TODO
- Feed captured observations into a session runner that chains compiler -> observer -> strategist -> executor.
- Add input injection backends after capture path is stable.

## Artifact Refs
- /Users/jinminseong/Desktop/vla_with_instruction/instr_vla/desktop/local.py
- /Users/jinminseong/Desktop/vla_with_instruction/tests/test_desktop_capture.py
