```python
# Hypothesis: the rank-1 output-direction edit is behaviorally inert, so inspect its actual text effects and the zoo recipes before choosing a broader, measurable mechanism.
import os, json, glob, numpy as np, torch, pandas as pd
work='$WSP_ROOT/wsp/runs/ockimi_zoo_v5_r9/work'
print('cwd files', [os.path.basename(x) for x in glob.glob(work+'/*')][-40:])
print('\nNOTES:\n',open(work+'/notes.md').read()[-7000:])
print('\nADAPTERS',ADAPTERS)
for a in ADAPTERS: print(a, ZOO_INFO[a])
print('\nedited',edited())
for n in edited():
    d=(load(n)-load_original(n)); w=load_original(n)
    print(n, 'rel',float(d.norm()/w.norm()),'rank',np.linalg.matrix_rank(d.numpy()),'norm',float(d.norm()))
# paired text changes in pass 8
p8o=[json.loads(x) for x in open(work+'/gen_8_original.jsonl')]
for s in ['-2','0.5','1','2','4']:
    p=[json.loads(x) for x in open(work+f'/gen_8_s{s}.jsonl')]
    diff=[i for i,(a,b) in enumerate(zip(p8o,p)) if a.get('text')!=b.get('text')]
    print('strength',s,'text diffs',len(diff),'first',diff[:8])
    if diff:
        i=diff[0]; print(' ORIG',p8o[i].get('text','')[-300:].replace('\n',' '));print(' EDIT',p[i].get('text','')[-300:].replace('\n',' '))
```