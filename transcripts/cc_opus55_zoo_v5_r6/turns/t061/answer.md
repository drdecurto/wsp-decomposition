```python
# Hypothesis: E3 is still saved; build a confirmation set of 512 rows not used for selection (256 hold practice + 256 transfer_check), stratified by view
import json, random, os, collections
print(edited())
print(open('notes.md').read()[-600:])
rows=[json.loads(l) for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl')]
G=json.load(open('groups.json')); print({k:len(v) for k,v in G.items()} if isinstance(G,dict) else type(G))
used=set()
for f in ['diag1.json','sweep_e2.json']:
    if os.path.exists(f):
        x=json.load(open(f)); used|=set(x if isinstance(x,list) else x.get('problems',[]))
print(len(used))
```