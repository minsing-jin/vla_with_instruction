from pathlib import Path

from instr_vla.research.experiment import ExperimentRecord, ExperimentRegistry


def test_experiment_registry_roundtrip(tmp_path: Path):
    path = tmp_path / "registry.jsonl"
    registry = ExperimentRegistry(path)
    registry.append(ExperimentRecord("exp-1", "rules help", ["paper"], "success", 0.9, "ok"))
    items = registry.load()
    assert len(items) == 1
    assert items[0].metric_value == 0.9
