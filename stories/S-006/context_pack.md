# Context Pack (2026-03-07T01:30:00+09:00)

## Summary
- Existing baseline required JSON `GameSpec` as input.
- User requirement is stronger: rules and controls should be injectable as plain text.
- Added deterministic compiler path so strategist/executor can start from raw text.

## Reproduction
- `python3 -m instr_vla.cli compile-game-spec --title 'Battle Desk' --genre strategy --rule-text 'Win: destroy the HQ. Lose: if your HQ is destroyed.' --control-text $'Left Click: select unit\nSPACE: end turn'`

## Next TODO
- Wire compiled `GameSpec` into actual desktop record/build/train/eval path.
- Expand compiler heuristics for richer desktop-game control grammars.

## Artifact Refs
- /Users/jinminseong/Desktop/vla_with_instruction/instr_vla/specs/compiler.py
- /Users/jinminseong/Desktop/vla_with_instruction/tests/test_spec_compiler.py
