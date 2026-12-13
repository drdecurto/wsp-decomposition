```python
# Hypothesis: layer 30's reproducibly aligned attention-plus-MLP update is the smallest complete circuit candidate; install it for a dose-response test, retaining the earlier positive common-down edit as fallback.
import os,json,torch,shutil
from safetensors import safe_open
# clear the inert rank-1 edit
for n in list(edited()): drop_edit(n)
meta={}
for n in meta4:
    fn=work+'/candidate4/'+n+'.safetensors'
    with safe_open(fn,framework='pt') as f: w=f.get_tensor('t')
    save_edit(n,w)
    d=w-load_original(n)
    meta[n]={'rank_bound':16,'delta_norm':float(d.norm()),'original_norm':float(load_original(n).norm()),'relative_norm':float(d.norm()/load_original(n).norm()),'source':'v3_mined'}
json.dump(meta,open(work+'/candidate4_test_meta.json','w'),indent=2)
with open(work+'/notes.md','a') as f:
    f.write('\nPass 8 rank-1 slash/null edit: all strengths -2,.5,1,2,4 produced byte-identical greedy responses on all 128 tune rows. Rejected.\n')
    f.write('Baseline subtype analysis: gen1 had 179 decimal-instead-of-exact-fraction errors, 100 quote-only fact errors across parsed outputs, 27 missing-fact-? errors. Pass2 shared late down x4 was only positive signal (22 vs17; 11 w->r,6 r->w), but can turn exact fractions into decimals.\n')
    f.write('Pass9: test candidate4 v3_mined complete layer30 attention+MLP plus down35, rank16 each, strengths -1,.5,1,2,4 on same tune128. Fallback candidate1 common down x4.\n')
print('saved',edited())
print(json.dumps(meta,indent=2))
print('tune n',len(json.load(open(work+'/tune_ids.json'))))
```