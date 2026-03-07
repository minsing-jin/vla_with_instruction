# Context Pack (2026-03-07T02:20:00+09:00)

## Summary
- Compiler, observer, strategist, and optional executor adapter already existed as separate pieces.
- Added a one-shot orchestration layer so the platform has a stable integration path before record/train/eval work starts.

## Reproduction
- `python3 -m instr_vla.cli session-once --title 'Arena Ops' --genre tactics --rule-text 'Win: capture two zones. Lose: if all operatives are down.' --control-text $'Left Click: select operative\nR: reload\nCTRL+1: control group one' --capture-backend fixture --image-path tests/fixtures/pixel.png --out-dir /tmp/ivla_session --summary 'operators waiting' --ui-element 'deploy button' --human-command 'click deploy' --resolve-executor`

## Next TODO
- Attach the one-shot flow to actual desktop input injection and rollout logging.
- Feed session bundles into future record/build/train/eval pipelines.

## Artifact Refs
- /Users/jinminseong/Desktop/vla_with_instruction/instr_vla/session/runner.py
- /Users/jinminseong/Desktop/vla_with_instruction/tests/test_session_runner.py
