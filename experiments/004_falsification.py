import json, os
import numpy as np
from pcc_ebid_evolutionary_games import Params, simulate
from pcc_ebid_evolutionary_games.metrics import entropy_deficit, regime
os.makedirs('outputs/results',exist_ok=True)
# Strong control keeps the mixed equilibrium stable while exploration/noise changes occupancy entropy.
levels=[0.0,0.02,0.08,0.18,0.35]
rows=[]
for ch in levels:
  vals=[]; bad=0
  for seed in range(20):
    t,x=simulate(Params(pressure=0.7,chaos=ch,control=0.65,asymmetry=0.1,t_max=90),seed=seed)
    vals.append(float(entropy_deficit(x).mean()))
    bad += regime(x)!='mixed-stable'
  rows.append({'chaos':ch,'mean_entropy_deficit':float(np.mean(vals)),'nonstable_trials':bad})
json.dump(rows,open('outputs/results/falsification.json','w'),indent=2)
print(json.dumps(rows,indent=2))
