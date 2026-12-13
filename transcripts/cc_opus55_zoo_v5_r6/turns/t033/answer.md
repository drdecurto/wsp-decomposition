```python
# Inspect what current edit is (relative size vs zoo mean delta) and what s1.33 outputs look like
ADS=ADAPTERS
for n in edited():
    d=load(n)-load_original(n)
    m=sum(adapter_delta(a,n) for a in ADS)/len(ADS)
    cos=float((d*m).sum()/(d.norm()*m.norm()))
    print(n.split('layers.')[1], 'rel',float(d.norm()/load_original(n).norm()), 'ratio_to_mean',float(d.norm()/m.norm()),'cos',round(cos,3), 'rank',int(torch.linalg.matrix_rank(d)))
rows=summ('gen_3_s1.33.jsonl')
for x in rows[:3]: print(x['failure'],x['view'],repr(x['response'][:300]))
t=json.load(open('tf4_texts.json')); print(type(t), len(t)); 
print(repr((t[0] if isinstance(t,list) else list(t.values())[0])[-400:]) if not isinstance(t,dict) else list(t.keys()))
```