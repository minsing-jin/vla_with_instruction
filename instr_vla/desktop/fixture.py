from __future__ import annotations

import shutil
import time
from pathlib import Path

from instr_vla.core.types import Observation
from instr_vla.desktop.base import DesktopCaptureError, DesktopObserver


class FixtureDesktopObserver(DesktopObserver):
    def __init__(self, source_image: str | Path, cursor: tuple[int, int] = (0, 0), metadata: dict | None = None) -> None:
        self.source_image = Path(source_image)
        self.cursor = cursor
        self.metadata = metadata or {}

    def capture_observation(
        self,
        out_dir: str | Path,
        *,
        text_summary: str = "",
        ui_elements: list[str] | None = None,
    ) -> Observation:
        if not self.source_image.exists():
            raise DesktopCaptureError(f"fixture image not found: {self.source_image}")

        timestamp = time.time()
        out_dir = Path(out_dir)
        frames_dir = out_dir / "frames"
        frames_dir.mkdir(parents=True, exist_ok=True)
        frame_path = frames_dir / f"fixture_{int(timestamp * 1000)}{self.source_image.suffix or '.png'}"
        shutil.copy2(self.source_image, frame_path)
        metadata = {
            "backend": "fixture",
            "source_image": str(self.source_image),
        }
        metadata.update(self.metadata)
        return Observation(
            timestamp=timestamp,
            frame_path=str(frame_path),
            text_summary=text_summary,
            ui_elements=ui_elements or [],
            cursor=self.cursor,
            metadata=metadata,
        )
