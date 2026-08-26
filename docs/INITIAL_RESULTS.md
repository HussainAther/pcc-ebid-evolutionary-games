# Initial Results — v1

This synthetic starter repo is intentionally modest. It asks whether PCC provides a useful structural description of non-transitive strategy dynamics and whether entropy deficit is specific to dynamical instability.

## Baseline regimes

The baseline examples separate three qualitatively different behaviors:

- **mixed-stable:** strong control drives the population close to the equal three-strategy mixture; mean entropy deficit is approximately 0.0005.
- **cycling:** strong selection with weak control produces large non-transitive cycles; mean entropy deficit is approximately 0.23.
- **biased-stable:** payoff asymmetry plus control produces a non-uniform but nearly stationary composition; mean entropy deficit is approximately 0.037.
- **large-cycle:** strong selection/asymmetry with negligible control produces very large composition excursions. This starter model does not claim true absorbing fixation because mutation/exploration and deterministic replicator flow can prevent it.

The key point is that **low entropy can arise from both stationary bias and dynamic cycling**, so entropy deficit alone does not identify the mechanism.

## PCC sweep

The v1 Pressure × Control sweep (169 parameter combinations at fixed moderate payoff asymmetry) produced:

- **30 cycling** regimes
- **139 biased-stable** regimes

The current sweep is therefore primarily a boundary between non-transitive cycling and controlled biased equilibria. A v2 sweep should vary payoff asymmetry as a third axis and deliberately recover a larger mixed-stable region.

## Falsification

Under strong control, increasing Chaos/exploration from 0 to 0.35 left all 20/20 trials in the stable class at every tested level. Mean entropy deficit shifted slightly (~0.00091 to ~0.00061), showing that stochastic strategy variation can alter composition statistics without destabilizing the strategic state.

## v1 conclusion

PCC provides a clean language for the competition between selection-driven cycling and stabilizing mixing/control. The static entropy deficit is **not** a universal instability variable: it mainly quantifies departure from a maximally mixed composition, and biased stable states can have non-zero deficits without being dynamically unstable.
