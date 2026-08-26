import json, os
from pcc_ebid_evolutionary_games import Params, simulate
from pcc_ebid_evolutionary_games.metrics import entropy_deficit, distance_from_mixed, regime
os.makedirs('outputs/results',exist_ok=True)
for name,p in {
 'stable':Params(0.6,0.02,0.55,0.1),
 'cycling':Params(2.5,0.003,0.0,0.0),
 'biased':Params(2.4,0.002,0.02,0.7,t_max=150)
}.items():
 t,x=simulate(p,seed=4)
 out={'regime':regime(x),'mean_entropy_deficit':float(entropy_deficit(x).mean()),'mean_distance_from_mixed':float(distance_from_mixed(x).mean())}
 json.dump(out,open(f'outputs/results/ebid_{name}.json','w'),indent=2); print(name,out)
