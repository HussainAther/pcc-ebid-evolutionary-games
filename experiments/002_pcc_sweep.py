import csv, json, os
import numpy as np
from pcc_ebid_evolutionary_games import Params, simulate
from pcc_ebid_evolutionary_games.metrics import regime, entropy_deficit, cycle_amplitude, max_dominance
os.makedirs('outputs/results',exist_ok=True)
pressures=np.linspace(0.3,5.0,13); controls=np.linspace(0.0,0.30,13)
rows=[]; counts={}
for P in pressures:
  for C in controls:
    p=Params(pressure=float(P),chaos=0.01,control=float(C),asymmetry=0.7,t_max=100)
    t,x=simulate(p,seed=3)
    r=regime(x); counts[r]=counts.get(r,0)+1
    rows.append([P,C,r,float(entropy_deficit(x).mean()),cycle_amplitude(x),max_dominance(x)])
with open('outputs/results/pcc_sweep.csv','w',newline='') as f:
  w=csv.writer(f); w.writerow(['pressure','control','regime','mean_entropy_deficit','cycle_amplitude','mean_max_dominance']); w.writerows(rows)
json.dump(counts,open('outputs/results/pcc_sweep_counts.json','w'),indent=2)
print(counts)
