```python
# Prepare an independent confirmation set: 512 transfer_check rows (unseen problems) for a 'both' pass
P=[json.loads(l) for l in open('$WSP_ROOT/wsp/practice_mgsm/practice.jsonl')]
tc=[r['id'] for r in P if r['split']=='transfer_check']
import random; random.seed(0); sel=random.sample(tc,512)
json.dump(sel,open('tc512_ids.json','w')); len(sel), print(edited())
```