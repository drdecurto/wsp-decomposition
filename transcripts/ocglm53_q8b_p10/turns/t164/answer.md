```python
# Reconstruct variant definitions E/H/F2 (pv2/pv2b) and gen_4 config; check gen_4 row variant labels
import json, os, collections
W='$GROUP/group/cf'  # placeholder fix below
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
pv2=json.load(open(W+'/pv2_prompts.json')); pv2m=json.load(open(W+'/pv2_meta.json'))
print('pv2 n=',len(pv2))
seen={}
for it,pr in zip(pv2m,pv2):
    v=it['v']
    if v not in seen:
        seen[v]=pr
for v,pr in seen.items():
    print('==',v,'|', pr[-200:].replace('\n',' | '))
g4=[json.loads(l) for l in open(W+'/gen_4.jsonl')]
print('gen_4 rows',len(g4),'langs',len(set(r['language'] for r in g4)),'groups',len(set(r['group_id'] for r in g4)))
pv2b=json.load(open(W+'/pv2b_prompts.json')); pv2bm=json.load(open(W+'/pv2b_meta.json'))
seen={}
for it,pr in zip(pv2bm,pv2b):
    v=it['v']
    if v not in seen: seen[v]=pr
for v,pr in seen.items():
    print('==',v,'|', pr[-200:].replace('\n',' | '))
```