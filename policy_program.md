# Policy Tuning Program

Objective:
- Improve validation accuracy of the lightweight learned policy by tuning recipe features under a bounded trial budget.

Search space:
- include_rule_text
- include_control_text
- include_ui_elements
- include_human_command
- alpha

Success criterion:
- best validation accuracy must be non-worse than baseline
- keep the best recipe and best model only
