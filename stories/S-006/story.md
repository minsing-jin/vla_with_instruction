# Story S-006: Compile raw rule and control text into GameSpec

## Goal
Allow the platform to start from raw rule text and control text instead of requiring a prebuilt JSON `GameSpec`.

## Acceptance Criteria
- Accept raw rule text and control text without prebuilt JSON
- Extract control bindings, win conditions, and lose conditions heuristically
- Expose CLI command that writes compiled GameSpec JSON

## Non-goals
- LLM-based semantic parsing

## Risks
- Heuristic parsing misses unusual phrasing
