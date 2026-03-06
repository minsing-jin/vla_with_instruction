from __future__ import annotations

from dataclasses import dataclass
from typing import Callable


@dataclass
class LossLoopResult:
    first_loss: float
    best_loss: float
    iterations: int
    history: list[float]
    stopped_early: bool


def run_loss_loop(step_fn: Callable[[int], float], max_iters: int = 50, patience: int = 5, min_delta: float = 1e-6) -> LossLoopResult:
    if max_iters <= 0:
        raise ValueError("max_iters must be positive")
    if patience <= 0:
        raise ValueError("patience must be positive")

    history: list[float] = []
    best_loss = float("inf")
    no_improve = 0

    for idx in range(max_iters):
        loss = float(step_fn(idx))
        history.append(loss)
        if loss < best_loss - min_delta:
            best_loss = loss
            no_improve = 0
        else:
            no_improve += 1
        if no_improve >= patience:
            return LossLoopResult(history[0], best_loss, len(history), history, True)

    return LossLoopResult(history[0], best_loss, len(history), history, False)
