# Story S-009: Persistent session run artifacts

## Goal
Persist one-shot session results into a reusable run directory so later evaluator, trainer, and loop tooling can consume stable artifacts.

## Acceptance Criteria
- Persist session bundles and component files into a run directory
- Include manifest file that points to artifacts and frame path
- Expose run-dir support from session-once CLI

## Non-goals
- Rollout replay or metrics aggregation

## Risks
- Artifact schema drift between CLI and future loops
