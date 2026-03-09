from __future__ import annotations

import importlib

from instr_vla.core.types import AtomicAction
from instr_vla.inject.base import ActionInjectionError, ActionInjector


class LocalActionInjector(ActionInjector):
    def _load_pyautogui(self):
        try:
            return importlib.import_module("pyautogui")
        except ImportError as exc:
            raise ActionInjectionError(
                "pyautogui is not installed. Install the desktop extra to enable local injection."
            ) from exc

    def inject(self, actions: list[AtomicAction]) -> dict:
        pyautogui = self._load_pyautogui()
        for action in actions:
            payload = action.payload
            if action.action_type == "MOVE_TO":
                pyautogui.moveTo(payload["x"], payload["y"])
            elif action.action_type == "CLICK":
                pyautogui.click(payload["x"], payload["y"], button=payload.get("button", "LEFT").lower())
            elif action.action_type == "KEY":
                pyautogui.press(payload["key"].lower())
            elif action.action_type == "TYPE_TEXT":
                pyautogui.write(payload["text"])
            elif action.action_type == "NOOP":
                continue
            else:
                raise ActionInjectionError(f"unsupported action_type for local injector: {action.action_type}")
        return {
            "backend": "local",
            "injected_count": len(actions),
            "action_types": [action.action_type for action in actions],
        }
