```python
# Inspect sweep outputs: first key distribution, accuracy by first key, and what breaks at s=2
for s in ['original','s0.5','s1','s2']:
    rr=[json.loads(l) for l in open(W+f'/gen_8_{s}.jsonl')]
    c=collections.defaultdict(lambda:[0,0])
    for x in rr: k=firstkey(x['response']); c[k][0]+=1; c[k][1]+=bool(x['correct'])
    print(s, dict(c))
rr2=[json.loads(l) for l in open(W+'/gen_8_s2.jsonl')]; print(repr(rr2[0]['response'][:200]))
rr1=[json.loads(l) for l in open(W+'/gen_8_s1.jsonl')]
for x in rr1[:3]: print(x['failure'], repr(x['response'][:300]))
```