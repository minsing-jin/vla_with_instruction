# Story S-003: Optional tiny_vla executor adapter

## Goal
Optional tiny_vla executor adapter

## Acceptance Criteria
- Detect installed tiny_vla or sibling path via environment variable
- Report adapter availability without crashing when missing
- Convert intents into executor-facing command payloads

## Non-goals
- Tight runtime coupling to tiny_vla

## Risks
- Import path ambiguity
