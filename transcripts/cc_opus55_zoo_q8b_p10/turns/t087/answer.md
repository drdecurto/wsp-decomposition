```python
# Mechanism check: share of answers written with decimals vs fractions, per strength
def fmt(f):
    c=collections.Counter()
    for l in open(f):
        x=json.loads(l)
        try: a=json.loads(x['response'])['answer']
        except Exception: c['parse']+=1; continue
        v=' '.join(map(str,a.values())) if isinstance(a,dict) else str(a)
        c['dec' if re.search(r'\d\.\d',v) else ('frac' if '/' in v else 'other')]+=1
    return dict(c)
for k in ['original','s1','s2','s3','s4']: print(k, fmt(f'gen_9_{k}.jsonl'))
```