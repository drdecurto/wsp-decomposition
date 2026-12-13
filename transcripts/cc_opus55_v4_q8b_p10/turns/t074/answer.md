```python
# Build TF prefixes ending right before the first token of the first answer value; label = model wrote a '/' fraction
import re
def prefix_item(r):
    resp=r['response']
    m=re.search(r'"answer"\s*:\s*\{\s*"[^"]+"\s*:\s*"?', resp)
    if not m: return None
    vstart=m.end()
    enc=tok.encode(resp, add_special_tokens=False)
    offs=enc.offsets
    cut=None
    for i,(a,b) in enumerate(offs):
        if b>vstart-0 and a<=vstart-1 and b>vstart: cut=i;break   # token straddling quote+digit
        if a>=vstart: cut=i;break
    if cut is None: return None
    return resp[:offs[cut][0]] if cut>0 else None
rows=[]; seen=set()
srcs=[('g1',G1),('g5e',E),('g4s2',rd('gen_4_s2.jsonl'))]
for nm,R in srcs:
    for r in R:
        if r['id'] in seen: continue
        try: m=json.loads(r['response'])['answer']
        except: continue
        g=json.loads(allp[r['id']]['gold_response'])['answer']
        if not g or not any('/' in str(v) for v in g.values()) or not m: continue
        p=prefix_item(r)
        if p is None: continue
        v=str(list(m.values())[0])
        rows.append(dict(id=r['id'],src=nm,fam=r['family'],lang=r['language'],frac='/' in v,quoted=p.endswith('"'),prefix=p,ok=r['correct']))
        seen.add(r['id'])
D=pd.DataFrame(rows); print(len(D), D.frac.sum(), pd.crosstab(D.quoted,D.frac))
print(repr(D.prefix.iloc[0][-60:]))
```