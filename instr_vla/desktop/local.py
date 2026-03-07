from __future__ import annotations

import importlib
import time
from pathlib import Path

from instr_vla.core.types import Observation
from instr_vla.desktop.base import DesktopCaptureError, DesktopObserver


class LocalDesktopObserver(DesktopObserver):
    def _load_mss(self):
        try:
            mss_module = importlib.import_module("mss")
            tools_module = importlib.import_module("mss.tools")
            return mss_module, tools_module
        except ImportError as exc:
            raise DesktopCaptureError(
                "mss is not installed. Install the desktop extra to enable local capture."
            ) from exc

    def _load_pyautogui(self):
        try:
            return importlib.import_module("pyautogui")
        except ImportError:
            return None

    def capture_observation(
        self,
        out_dir: str | Path,
        *,
        text_summary: str = "",
        ui_elements: list[str] | None = None,
    ) -> Observation:
        timestamp = time.time()
        out_dir = Path(out_dir)
        frames_dir = out_dir / "frames"
        frames_dir.mkdir(parents=True, exist_ok=True)
        frame_path = frames_dir / f"capture_{int(timestamp * 1000)}.png"

        mss_module, tools_module = self._load_mss()
        try:
            with mss_module.mss() as sct:
                monitor = sct.monitors[1] if len(sct.monitors) > 1 else sct.monitors[0]
                shot = sct.grab(monitor)
                tools_module.to_png(shot.rgb, shot.size, output=str(frame_path))
        except Exception as exc:
            raise DesktopCaptureError(
                "desktop capture failed. On macOS, grant Screen Recording permission and run inside an active GUI session."
            ) from exc

        cursor = (0, 0)
        pyautogui = self._load_pyautogui()
        if pyautogui is not None:
            try:
                position = pyautogui.position()
                cursor = (int(position.x), int(position.y))
            except Exception:
                cursor = (0, 0)

        metadata = {
            "backend": "local",
            "permission_hint": "macOS requires Screen Recording and Accessibility permissions for full capture/injection workflows.",
        }
        if 'monitor' in locals():
            metadata["monitor"] = {
                "left": int(monitor.get("left", 0)),
                "top": int(monitor.get("top", 0)),
                "width": int(monitor.get("width", 0)),
                "height": int(monitor.get("height", 0)),
            }

        return Observation(
            timestamp=timestamp,
            frame_path=str(frame_path),
            text_summary=text_summary,
            ui_elements=ui_elements or [],
            cursor=cursor,
            metadata=metadata,
        )
