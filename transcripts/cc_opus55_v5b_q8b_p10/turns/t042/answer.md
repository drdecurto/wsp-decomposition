```python
# Inspect s1 and s0.5 outputs: what breaks (loops? repeated explanation keys?)
def rd(f): return pd.DataFrame([json.loads(l) for l in open(W+'/'+f)])
s1=rd('gen_5_s1.jsonl'); s05=rd('gen_5_s0.5.jsonl')
for _,r in s1.head(2).iterrows(): print(repr(r.response[:500])); print()
for _,r in s05[s05.failure=='wrong_schema'].head(2).iterrows(): print(repr(r.response[:500])); print()
for _,r in s05[s05.correct].head(1).iterrows(): print(repr(r.response[:500]))
```