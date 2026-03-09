# Story S-010: Action injection backends

## Goal
Add deterministic and local action injection backends so atomic actions can be dry-run logged or executed best-effort on desktop.

## Acceptance Criteria
- Add deterministic dry-run action injector
- Add best-effort local action injector with clear dependency errors
- Expose CLI command for injecting atomic action lists

## Non-goals
- Learning-based action grounding

## Risks
- High-level intent may not be directly executable without grounding
