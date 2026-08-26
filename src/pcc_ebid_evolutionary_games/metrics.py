import numpy as np


def shannon_entropy(x):
    p = np.clip(np.asarray(x, dtype=float), 1e-12, 1.0)
    return -np.sum(p * np.log(p), axis=-1)


def entropy_deficit(x):
    return np.log(3.0) - shannon_entropy(x)


def distance_from_mixed(x):
    y = np.asarray(x, dtype=float) - 1.0/3.0
    return np.linalg.norm(y, axis=-1)


def regime(x, tail_fraction=0.35):
    x = np.asarray(x)
    tail = x[int((1-tail_fraction)*len(x)):]
    dist = distance_from_mixed(tail)
    amp = float(np.mean(np.max(tail, axis=1) - np.min(tail, axis=1)))
    dominant = float(tail[-1].max())
    state_std = float(np.mean(np.std(tail, axis=0)))
    drift = float(np.linalg.norm(tail[-1] - tail[0]))
    mean_dist = float(np.mean(dist))

    if dominant > 0.92:
        return 'fixation-like'
    # Dynamic cycling: appreciable composition excursions and persistent temporal variation.
    if amp > 0.15 and state_std > 0.035:
        return 'cycling'
    # A non-uniform but nearly stationary composition is a biased stable equilibrium, not a cycle.
    if state_std < 0.02 and mean_dist > 0.08:
        return 'biased-stable'
    if mean_dist < 0.055 and state_std < 0.025:
        return 'mixed-stable'
    if drift > 0.18:
        return 'drifting'
    return 'biased-stable'


def cycle_amplitude(x, tail_fraction=0.35):
    tail = np.asarray(x)[int((1-tail_fraction)*len(x)):]
    return float(np.mean(np.max(tail, axis=1) - np.min(tail, axis=1)))


def max_dominance(x, tail_fraction=0.35):
    tail = np.asarray(x)[int((1-tail_fraction)*len(x)):]
    return float(np.max(tail, axis=1).mean())
