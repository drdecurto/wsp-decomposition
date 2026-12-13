

The top‑8‑by‑magnitude mined edit is a net null (+0.23%, 2→right, 1→wrong). So the largest per‑tensor deltas are **not** what carries the improvement — magnitude ≠ behavioral importance. I need a dense, causal metric to find the tensors that matter. Let me set up a teacher‑forced gold‑likelihood probe (much higher power than 512 greedy generations) and diagnose *where* the original model already knows vs. misses the gold answer.

```python
# H: build a 1024-item stratified teacher-forced set (gold completions) to probe where model knows/misses gold; focus on 0-acc families + all views/langs
import json
WORK='$WSP_ROOT/wsp/runs/q27_zoo_v5/work'
views8=['base','paraphrase','distractor','context_academic','context_business','expansion','boundary','counterfactual']
# pool practice by (family, view)
pool={}
for r in practice:
    if r['view'] in views8:
        pool.setdefault((r['family'],r['view']),[]).append(r)
# target: 984 practice + 40 tc = 1024. Distribute: for each view(8) x family(6) = 48 cells, ~20 each = 960, +24 extra
cells=list(pool.keys())
rng=np.random.default_rng(23)
sel=[]
cellset=set()
for _ in range(20):
    for c in cells:
        p=pool[c]
        # pick a language not over-used
        used_langs=set(x['language'] for x in sel)
        avail=[x for x in p if x['language'] not in used_langs] or p
        r=rng.choice(len(avail)); sel.append(avail[r]); cellset.add((c,avail[r]['id']))
# de-dup
seen=set(); sel2=[]
for r in sel:
    if r['id'] not in seen: seen.add(r['id']); sel2.append(r)
sel=sel2
print('practice stratified', len(sel))
# fill to 984 with more random practice (not in seen)
rest=[r for r in practice if r['id'] not in seen and r['view'] in views8]
for r in rng.choice(len(rest), size=984-len(sel), replace=False):
    sel.append(rest[r]); seen.add(rest[r]['id'])
print('practice final', len(sel), Counter(r['family'] for r in sel))
print(Counter(r['view'] for r in sel))
# add 40 tc
tcg=list(set(r['group_id'] for r in tc)); rng.shuffle(tcg)
for g in tcg[:40]:
    sel.append([x for x in tc if x['group_id']==g][0])
print('total', len(sel))
items=[{'id':r['id'],'completion':'gold','split':r['split'],'family':r['family'],'view':r['view'],'language':r['language']} for r in sel]
json.dump(items, open(WORK+'/tf_items2.json','w'))
print('wrote tf_items2.json', len(items))
```