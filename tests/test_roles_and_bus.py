import json
from pathlib import Path

from instr_vla.agents.roles import default_roles
from instr_vla.comms.file_bus import FileBus


def test_default_roles_present():
    roles = default_roles()
    names = {role.name for role in roles}
    assert "research_lead" in names
    assert "coordination_bot" in names


def test_file_bus_writes_jsonl(tmp_path: Path):
    bus = FileBus(tmp_path / "bus")
    bus.publish("research", {"msg": "hello"})
    payload = (tmp_path / "bus" / "research.jsonl").read_text(encoding="utf-8").strip()
    assert json.loads(payload)["msg"] == "hello"
