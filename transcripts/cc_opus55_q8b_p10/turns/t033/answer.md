```python
# Hypothesis check: does E1 reduce decimal answers dose-dependently? Inspect gen_3 files
W=WORK
def rd(p): return [json.loads(l) for l in open(p)]
for s in ['original','s1','s2','s3','s4']:
    G=rd(f'{W}/gen_3_{s}.jsonl')
    acc=np.mean([g.get('correct',False) for g in G])
    dec=0; fails=collections.Counter()
    for g in G:
        t=g.get('text') or g.get('response','')
        try:
            o=json.loads(t); av=o.get('answer',{})
            if isinstance(av,dict) and any(re.search(r'\d\.\d',str(x)) for x in av.values()): dec+=1
        except Exception: pass
        fails[g.get('failure')]+=1
    print(s, round(acc,3), 'decimal_ans',dec, dict(fails))
print(G[0].keys())
```