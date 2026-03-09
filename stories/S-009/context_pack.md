# Context Pack (2026-03-09T12:20:00+09:00)

## Summary
- `session-once` already produced a full in-memory bundle and optional stdout/file output.
- Added a run-directory persistence layer so future loops can consume stable component files plus a manifest.

## Reproduction
- `python3 -m instr_vla.cli session-once --title 'Arena Ops' --genre tactics --rule-text 'Win: capture two zones. Lose: if all operatives are down.' --control-text $'Left Click: select operative\nR: reload\nCTRL+1: control group one' --capture-backend fixture --image-path tests/fixtures/pixel.png --run-dir /tmp/ivla_session_artifacts --summary 'operators waiting' --ui-element 'deploy button' --human-command 'click deploy' --resolve-executor`

## Next TODO
- Feed persisted run directories into evaluator metrics and future rollout collectors.
- Add input-injection and action-trace persistence alongside these observation/intention artifacts.

## Artifact Refs
- /Users/jinminseong/Desktop/vla_with_instruction/instr_vla/session/logging.py
- /Users/jinminseong/Desktop/vla_with_instruction/tests/test_session_logging.py
