# Story S-001: Core schemas and game specification

## Goal
Core schemas and game specification

## Acceptance Criteria
- Provide normalized schemas for GameSpec, Observation, Intent, and AtomicAction
- Support roundtrip serialization for all core schemas
- Make rule text and control text first-class fields

## Non-goals
- Full planner implementation

## Risks
- Schema drift between strategist and executor
