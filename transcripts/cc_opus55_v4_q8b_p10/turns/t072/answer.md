```python
# Count responses failing only due to decimal approximation (all answer keys eq/close); and how often model writes '/' fractions
only_close=0; slash=collections.Counter()
for r in E:
    try: m=json.loads(r['response'])['answer']
    except: continue
    g=json.loads(Pd[r['id']]['gold_response'])['answer']
    gfrac=any('/' in str(v) for v in g.values())
    slash[(gfrac, any('/' in str(v) for v in m.values()), r['correct'])]+=1
    if r['failure']=='wrong_answer':
        ok=True
        for k,gv in g.items():
            mf=fr(m.get(k)); gf=fr(gv)
            if mf is None or not (mf==gf or abs(float(mf-gf))<=1e-3*max(1,abs(float(gf)))): ok=False
        only_close+=ok
print('only_close',only_close); print(slash)
```