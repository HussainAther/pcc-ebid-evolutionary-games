import numpy as np
from pcc_ebid_evolutionary_games import Params, simulate
from pcc_ebid_evolutionary_games.metrics import shannon_entropy, entropy_deficit, regime

def test_simplex_preserved():
    _,x=simulate(Params(t_max=5),seed=0)
    assert np.all(x>=0)
    assert np.allclose(x.sum(axis=1),1.0,atol=1e-8)

def test_uniform_entropy_maximal():
    u=np.ones(3)/3
    assert abs(float(entropy_deficit(u))) < 1e-10

def test_seed_reproducible():
    _,a=simulate(Params(t_max=3,chaos=0.1),seed=7)
    _,b=simulate(Params(t_max=3,chaos=0.1),seed=7)
    assert np.allclose(a,b)

def test_strong_control_stabilizes():
    _,x=simulate(Params(pressure=0.7,chaos=0.02,control=0.7,t_max=80),seed=0)
    assert regime(x) in {'mixed-stable','biased-stable'}
