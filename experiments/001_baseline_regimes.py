import json, os
import numpy as np
import matplotlib.pyplot as plt
from pcc_ebid_evolutionary_games import Params, simulate
from pcc_ebid_evolutionary_games.metrics import regime, entropy_deficit, cycle_amplitude

os.makedirs('outputs/results', exist_ok=True); os.makedirs('outputs/figures', exist_ok=True)
cases = {
    'mixed_stable': Params(pressure=0.6, chaos=0.02, control=0.55),
    'cycling': Params(pressure=3.0, chaos=0.001, control=0.01),
    'biased_stable': Params(pressure=2.0, chaos=0.001, control=0.12, asymmetry=0.7),
    'large_cycle': Params(pressure=4.0, chaos=0.0005, control=0.0, asymmetry=0.9, t_max=140),
}
summary={}
fig, axs = plt.subplots(len(cases),1,figsize=(8,9),sharex=False)
for ax,(name,p) in zip(axs,cases.items()):
    t,x=simulate(p,seed=1)
    r=regime(x)
    summary[name]={'classified':r,'mean_entropy_deficit':float(entropy_deficit(x).mean()),'cycle_amplitude':cycle_amplitude(x),'final':x[-1].tolist()}
    ax.plot(t,x[:,0],label='A'); ax.plot(t,x[:,1],label='B'); ax.plot(t,x[:,2],label='C'); ax.set_title(f'{name}: {r}'); ax.set_ylim(0,1)
axs[0].legend(ncol=3)
plt.tight_layout(); plt.savefig('outputs/figures/baseline_regimes.png',dpi=160)
json.dump(summary,open('outputs/results/baseline_regimes.json','w'),indent=2)
print(json.dumps(summary,indent=2))
