from __future__ import annotations

import re
from pathlib import Path

from instr_vla.core.types import ControlBinding, GameSpec


def slugify_title(title: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", title.strip().lower())
    slug = re.sub(r"-+", "-", slug).strip("-")
    return slug or "game"


def _strip_bullet(line: str) -> str:
    return re.sub(r"^\s*(?:[-*]|\d+[.)])\s*", "", line).strip()


def _clean_condition(value: str) -> str:
    value = re.split(r"(?i)\b(?:win|lose|goal|objective|victory|failure|defeat|avoid):", value, maxsplit=1)[0]
    return value.strip(" .:-")


def _normalize_name(value: str) -> str:
    cleaned = re.sub(r"[^a-z0-9]+", "_", value.strip().lower())
    cleaned = re.sub(r"_+", "_", cleaned).strip("_")
    return cleaned or "control"


def _guess_device(trigger: str, description: str) -> str:
    text = f"{trigger} {description}".lower()
    mouse_terms = ("click", "mouse", "cursor", "drag", "scroll", "wheel")
    return "mouse" if any(term in text for term in mouse_terms) else "keyboard"


def parse_control_line(line: str) -> ControlBinding | None:
    stripped = _strip_bullet(line)
    if not stripped:
        return None

    separators = ("->", "=>", ":", "=", " - ", " — ")
    trigger = ""
    description = stripped
    for separator in separators:
        if separator in stripped:
            left, right = stripped.split(separator, 1)
            trigger = left.strip()
            description = right.strip()
            break

    lowered = stripped.lower()
    if not trigger:
        if "left click" in lowered:
            trigger = "Left Click"
        elif "right click" in lowered:
            trigger = "Right Click"
        elif "middle click" in lowered:
            trigger = "Middle Click"
        elif "scroll" in lowered or "wheel" in lowered:
            trigger = "Mouse Wheel"
        else:
            return None

    device = _guess_device(trigger, description)
    name_source = description if description else trigger
    return ControlBinding(
        name=_normalize_name(name_source),
        trigger=trigger,
        device=device,
        description=description or trigger,
    )


def _extract_prefixed_items(text: str, prefixes: tuple[str, ...]) -> list[str]:
    items: list[str] = []
    for raw_line in text.splitlines():
        line = _strip_bullet(raw_line)
        lowered = line.lower()
        for prefix in prefixes:
            if lowered.startswith(prefix):
                item = _clean_condition(line[len(prefix):])
                if item:
                    items.append(item)
                break
    return items


def _extract_pattern_items(text: str, patterns: tuple[str, ...]) -> list[str]:
    items: list[str] = []
    for pattern in patterns:
        for match in re.findall(pattern, text, flags=re.IGNORECASE):
            value = _clean_condition(match)
            if value:
                items.append(value)
    return items


def extract_win_conditions(rule_text: str) -> list[str]:
    items = _extract_prefixed_items(rule_text, ("win:", "goal:", "objective:", "victory:"))
    items.extend(
        _extract_pattern_items(
            rule_text,
            (
                r"win:\s*([^.;\n]+)",
                r"goal:\s*([^.;\n]+)",
                r"objective:\s*([^.;\n]+)",
                r"victory:\s*([^.;\n]+)",
                r"win by ([^.;\n]+)",
                r"to win[,]? ([^.;\n]+)",
                r"victory when ([^.;\n]+)",
            ),
        )
    )
    deduped: list[str] = []
    for item in items:
        if item not in deduped:
            deduped.append(item)
    return deduped


def extract_lose_conditions(rule_text: str) -> list[str]:
    items = _extract_prefixed_items(rule_text, ("lose:", "failure:", "defeat:", "avoid:"))
    items.extend(
        _extract_pattern_items(
            rule_text,
            (
                r"lose:\s*([^.;\n]+)",
                r"failure:\s*([^.;\n]+)",
                r"defeat:\s*([^.;\n]+)",
                r"avoid:\s*([^.;\n]+)",
                r"lose if ([^.;\n]+)",
                r"you lose if ([^.;\n]+)",
                r"fail if ([^.;\n]+)",
            ),
        )
    )
    deduped: list[str] = []
    for item in items:
        if item not in deduped:
            deduped.append(item)
    return deduped


def infer_allowed_action_types(controls: list[ControlBinding]) -> list[str]:
    action_types: list[str] = []
    for control in controls:
        text = f"{control.trigger} {control.description}".lower()
        if control.device == "mouse":
            for action_type in ("CLICK", "MOVE_TO"):
                if action_type not in action_types:
                    action_types.append(action_type)
            if ("scroll" in text or "wheel" in text) and "SCROLL" not in action_types:
                action_types.append("SCROLL")
        else:
            if "+" in control.trigger or any(token in text for token in ("ctrl", "shift", "alt", "cmd")):
                if "HOTKEY" not in action_types:
                    action_types.append("HOTKEY")
            else:
                if "KEY" not in action_types:
                    action_types.append("KEY")
            if any(term in text for term in ("type", "chat", "text", "input")) and "TYPE_TEXT" not in action_types:
                action_types.append("TYPE_TEXT")
    return action_types or ["CLICK", "KEY", "HOTKEY", "MOVE_TO"]


def compile_game_spec(
    *,
    title: str,
    genre: str,
    rule_text: str,
    control_text: str,
    game_id: str | None = None,
    metadata: dict | None = None,
) -> GameSpec:
    controls = [binding for binding in (parse_control_line(line) for line in control_text.splitlines()) if binding is not None]
    compiled_metadata = {"compiled_from_text": True, "compiler": "heuristic-v1"}
    if metadata:
        compiled_metadata.update(metadata)
    return GameSpec(
        game_id=game_id or slugify_title(title),
        title=title,
        genre=genre,
        rule_text=rule_text.strip(),
        control_text=control_text.strip(),
        controls=controls,
        win_conditions=extract_win_conditions(rule_text),
        lose_conditions=extract_lose_conditions(rule_text),
        allowed_action_types=infer_allowed_action_types(controls),
        metadata=compiled_metadata,
    )


def load_text(raw_text: str | None = None, file_path: str | None = None) -> str:
    if raw_text:
        return raw_text
    if file_path:
        return Path(file_path).read_text(encoding="utf-8")
    raise ValueError("either raw_text or file_path must be provided")
