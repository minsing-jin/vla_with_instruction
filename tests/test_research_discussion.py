import json
from pathlib import Path

from instr_vla.research.discussion import publish_discussion, synthesize_discussion, write_next_plan


def test_discussion_publish_and_next_plan(tmp_path):
    config_result = {"improvement": 10.0, "best_score": 88.0, "best_config": {"objective_preference": ["win_condition"]}}
    policy_result = {"improvement": 0.5, "best_accuracy": 1.0, "best_recipe": {"include_rule_text": True}}
    messages = synthesize_discussion(config_result, policy_result)
    summary = publish_discussion(messages, tmp_path / 'bus')
    plan = write_next_plan(messages, tmp_path / 'next_plan.json')
    assert summary['message_count'] >= 5
    assert (tmp_path / 'bus' / 'research.jsonl').exists()
    assert (tmp_path / 'bus' / 'train.jsonl').exists()
    assert (tmp_path / 'next_plan.json').exists()
    assert len(plan['next_steps']) >= 3
