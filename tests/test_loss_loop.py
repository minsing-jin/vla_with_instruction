from instr_vla.loop.loss_loop import run_loss_loop


def test_loss_loop_tracks_best_loss():
    values = [5.0, 4.0, 3.0, 3.0, 3.0, 3.0]

    def step(idx: int) -> float:
        return values[idx]

    result = run_loss_loop(step, max_iters=len(values), patience=3)
    assert result.first_loss == 5.0
    assert result.best_loss == 3.0
    assert result.iterations >= 4
