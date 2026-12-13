```python
# Did the edit flip the first key at any strength? inspect starts and the one family-level example
for s in ['original','s0.5','s1','s1.5','s2.5']:
    R=rd(f'gen_6_{s}.jsonl'); print(s, Counter(x['response'][:18] for x in R).most_common(3))
R=rd('gen_6_original.jsonl'); x=R[0]; print(x['family'],x['failure'],x['response'][:300]); print('GOLD',str(byid[x['id']]['gold_response'])[:300])
```