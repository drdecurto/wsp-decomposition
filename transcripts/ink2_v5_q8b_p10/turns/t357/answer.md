```python
# Check zero fraction per tensor again, and look at overall distribution tails
import json
stats = json.load(open('$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work/weight_stats.json'))
for n,s in stats.items():
    if s['zero_frac']>0:
        print(n, s['shape'], 'zero_frac=', round(s['zero_frac'],4))
```