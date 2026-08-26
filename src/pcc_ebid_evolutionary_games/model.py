from dataclasses import dataclass
import numpy as np

@dataclass
class Params:
    pressure: float = 1.0      # selection intensity
    chaos: float = 0.02        # mutation/exploration
    control: float = 0.2       # damping toward mixed strategy
    asymmetry: float = 0.0     # breaks perfect RPS symmetry
    dt: float = 0.02
    t_max: float = 120.0


def payoff_matrix(asymmetry: float = 0.0):
    # R beats S, S beats P, P beats R; asymmetry favors strategy 0 slightly.
    A = np.array([[0.0, -1.0, 1.0], [1.0, 0.0, -1.0], [-1.0, 1.0, 0.0]], dtype=float)
    A[0, 2] += asymmetry
    A[2, 0] -= asymmetry
    return A


def simulate(params: Params, x0=None, seed: int = 0):
    rng = np.random.default_rng(seed)
    n = int(params.t_max / params.dt) + 1
    t = np.linspace(0, params.t_max, n)
    if x0 is None:
        x = np.array([0.50, 0.30, 0.20], dtype=float)
    else:
        x = np.asarray(x0, dtype=float).copy()
        x /= x.sum()
    out = np.zeros((n, 3), dtype=float)
    out[0] = x
    A = payoff_matrix(params.asymmetry)
    target = np.ones(3) / 3.0

    for k in range(1, n):
        pay = A @ x
        mean_pay = float(x @ pay)
        replicator = params.pressure * x * (pay - mean_pay)
        mutation = params.chaos * (target - x)
        control = params.control * (target - x)
        # Tiny zero-sum noise projected to simplex tangent; chaos also acts as exploration noise.
        eta = rng.normal(0.0, params.chaos * 0.12, size=3)
        eta -= eta.mean()
        dx = replicator + mutation + control + eta
        x = x + params.dt * dx
        x = np.clip(x, 1e-9, None)
        x /= x.sum()
        out[k] = x
    return t, out
