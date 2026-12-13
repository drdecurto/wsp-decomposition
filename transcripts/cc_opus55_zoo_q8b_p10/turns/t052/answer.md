The late-MLP consensus subset doesn't help and degrades at ≥3×. I'll check what the outputs turned into, to see which behaviour these layers carry.

```python
# Hypothesis: late-MLP consensus shifts format (facts-first / compact gold style) but not correctness; inspect starts per strength
for s in ['original','s2','s3','s4']:
    d=pd.read_json(f'gen_5_{s}.jsonl',lines=True)
    print(s, d.response.str[:14].value_counts().head(4).to_dict())
d=pd.read_json('gen_5_s3.jsonl',lines=True)
for f_ in ['wrong_schema','invalid_json']:
    print(f_, repr(d[d.failure==f_].response.iloc[0][:300]))
```