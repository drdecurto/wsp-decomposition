```python
# inspect correctness fields and failure dist per strength
for f in ['gen_6_original','gen_6_s1','gen_6_s2.5']:
    R=rd(f+'.jsonl')
    print(f, collections.Counter(str(r['correct']) for r in R), collections.Counter(r['failure'] for r in R).most_common(5))
r=rd('gen_6_s2.5.jsonl')[0]; print({k:(str(v)[:200]) for k,v in r.items()})
```