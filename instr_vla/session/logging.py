from __future__ import annotations

import json
from pathlib import Path

from instr_vla.session.runner import SessionBundle


def _write_json(path: Path, payload: dict) -> None:
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def persist_session_bundle(bundle: SessionBundle, run_dir: str | Path) -> dict:
    run_dir = Path(run_dir)
    run_dir.mkdir(parents=True, exist_ok=True)

    bundle_path = run_dir / "session_bundle.json"
    spec_path = run_dir / "game_spec.json"
    observation_path = run_dir / "observation.json"
    intent_path = run_dir / "intent.json"
    manifest_path = run_dir / "manifest.json"

    _write_json(bundle_path, bundle.to_dict())
    _write_json(spec_path, bundle.game_spec.to_dict())
    _write_json(observation_path, bundle.observation.to_dict())
    _write_json(intent_path, bundle.intent.to_dict())

    command_path = None
    if bundle.executor_command is not None:
        command_path = run_dir / "executor_command.json"
        _write_json(command_path, bundle.executor_command)

    manifest = {
        "run_dir": str(run_dir),
        "files": {
            "session_bundle": str(bundle_path),
            "game_spec": str(spec_path),
            "observation": str(observation_path),
            "intent": str(intent_path),
            "executor_command": str(command_path) if command_path is not None else None,
        },
        "observation_frame_path": bundle.observation.frame_path,
        "intent_id": bundle.intent.intent_id,
        "game_id": bundle.game_spec.game_id,
    }
    _write_json(manifest_path, manifest)
    return manifest
