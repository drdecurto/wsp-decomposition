No accuracy change up to strength 1.5. I'll check whether the first key actually flipped.

```python
# Hypothesis: the edit did flip first key only partly or the model writes status anyway; inspect response starts and later structure per strength
for s in ['original','s0.5','s1','s1.5','s2.5']:
    d=pd.read_json(f'gen_4_{s}.jsonl',lines=True)
    st=d.response.str[:18].value_counts().head(3).to_dict()
    dup=d.response.str.count('"explanation"').gt(1).mean()
    print(s, st, 'dupExpl',round(dup,3))
d=pd.read_json('gen_4_s1.5.jsonl',lines=True); print(d.response.iloc[0][:400]); 
d=pd.read_json('gen_4_s2.5.jsonl',lines=True); print(d[d.failure=='wrong_schema'].response.iloc[0][:400])
```