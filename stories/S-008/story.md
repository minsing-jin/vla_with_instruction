# Story S-008: One-shot session runner

## Goal
Provide one command path that starts from raw rule/control text, obtains an observation, produces an intent, and optionally emits an executor command.

## Acceptance Criteria
- Compose rule/control compilation, observation acquisition, strategist planning, and optional executor command generation in one call
- Support both prebuilt observation JSON and capture backends
- Expose CLI that writes the full session bundle

## Non-goals
- Long-horizon memory or training loops

## Risks
- CLI argument surface becomes inconsistent across subcommands
