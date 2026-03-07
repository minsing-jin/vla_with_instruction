# Story S-007: Desktop observation backends

## Goal
Turn the current desktop state into normalized `Observation` objects through both a best-effort local backend and a deterministic fixture backend.

## Acceptance Criteria
- Add desktop observer abstraction that emits normalized Observation objects
- Provide best-effort local capture with clear dependency and macOS permission errors
- Provide deterministic fixture capture and CLI support for offline verification

## Non-goals
- Real-time OCR or UI detection

## Risks
- Desktop-specific capture differences across OSes
