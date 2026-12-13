```python
# Hypothesis: disjoint, deterministic paired panels can verify the reconstructed report without changing its tensors or strength.
import json, random, os
root='$WSP_ROOT/wsp/practice_v2/practice.jsonl'
rows=[json.loads(line) for line in open(root)]
practice=[r for r in rows if r['split']=='practice']
transfer=[r for r in rows if r['split']=='transfer_check']
# Random rows, with disjoint transfer panels; no generated outputs are used for selection.
rng=random.Random(20250308)
p=rng.sample(practice,384)
t=rng.sample(transfer,1024)
os.makedirs('panels',exist_ok=True)
for filename,panel in [('practice_confirm_384.json',p),('transfer_confirm_a_512.json',t[:512]),('transfer_confirm_b_512.json',t[512:])]:
    path=os.path.abspath(os.path.join('panels',filename))
    with open(path,'w') as f: json.dump([r['id'] for r in panel],f)
    print(filename,len(panel),'groups',len({r['group_id'] for r in panel}),'languages',len({r['language'] for r in panel}),'views',len({r['view'] for r in panel}))
print('edit remains',edited())
```