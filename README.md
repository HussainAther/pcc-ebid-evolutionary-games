# PCC/EBID Evolutionary Games

A synthetic research testbed for Pressure–Chaos–Control (PCC) and entropy-based instability dynamics (EBID) in non-transitive evolutionary games.

## PCC mapping
- **Pressure:** selection intensity / exploitation pressure
- **Chaos:** mutation, exploration, and stochastic strategy variation
- **Control:** damping/mixing pressure that stabilizes a mixed-strategy state

The core model is a three-strategy rock–paper–scissors replicator system with optional payoff asymmetry. Strategy frequencies remain on the simplex.

## Ground truth
Regimes are defined from strategy dominance, cycle amplitude, and distance from the mixed equilibrium—not entropy. Starter regimes include mixed-stable, biased-stable, cycling, and large-amplitude non-transitive behavior.

## Scientific guardrail
Entropy is a composition observable, not a universal instability score. A mixed equilibrium has maximal Shannon entropy, while both orderly fixation and large non-transitive cycles can produce lower entropy for very different reasons.

## Run
```bash
PYTHONPATH=src python experiments/001_baseline_regimes.py
PYTHONPATH=src python experiments/002_pcc_sweep.py
PYTHONPATH=src python experiments/003_ebid_observables.py
PYTHONPATH=src python experiments/004_falsification.py
PYTHONPATH=src pytest -q
```
