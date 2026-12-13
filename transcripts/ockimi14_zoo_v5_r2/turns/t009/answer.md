```python
# Free temporary SVD allocations, record the baseline/zoo findings, and inspect memory before constructing compact edits.
import gc, resource, shutil, os
for nm in ['gm','d','ds','u','s','v','rec']:
    if nm in globals(): del globals()[nm]
gc.collect()
print('rss MB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024)
print('meminfo',open('/proc/meminfo').read().splitlines()[:3])
notes='''# Model-edit notes\n\n## Baseline (forward 1, 512 stratified practice prompts; 100 tune + 100 confirmation groups)\nAccuracy 65/512 = 12.7%. Failures: wrong_answer 352, wrong_facts 61, wrong_status 29, invalid_json 3, cut 2.\nBy family correct/n: affine 40/79, energy 5/104, mean 0/86, product 1/65, rate 19/103, variance 0/75.\nDominant mechanism: decimal answers instead of exact rational strings (e.g. 103840/6 -> 17306.666...), sometimes arithmetic/optimization errors. Missing facts copied as \"?\" instead of null; product real-domain problems incorrectly solved rather than unbounded; population variance often needs_clarification. Units view 0/56, including minutes->hours conversion errors.\n\n## Zoo weight analysis\n12 LoRAs, rank 16, 280 tensors each. Raw independent-seed whole-delta cosine is only ~0.01, but recipe averages have a strong rank-1 shared direction. Layer 39 gate/up mean norms are largest (1.69/1.53 vs original 229/242). v4c mean L39 gate delta norm 1.382, 86.3% rank-1 energy; up 1.147, 84.5%; down .808, 82.8%; o .593, 86.5%.\nCross-recipe rank-1 alignment at L39 gate: v2-v3 .842, v2-v4 .655, v3-v4 .576. L39 up: .853/.586/.519. L38 up .817/.583/.535. This is candidate shared task signal, not seed noise.\n'''
open(work+'/notes.md','w').write(notes)
print('notes written',work)
print('edited',edited())
```