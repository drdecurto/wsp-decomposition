```python
# Accuracy per strength for sweeps 4 and 7, plus failure types and mean length
for g in [4,7]:
    for s in ['original','s0.5','s1','s2','s3']:
        R=[json.loads(l) for l in open(f'gen_{g}_{s}.jsonl')]
        c=sum(r['correct'] for r in R)
        print(g,s,len(R),c, list(R[0].keys())[:12] if s=='original' and g==4 else '')
R5=[json.loads(l) for l in open('gen_5.jsonl')]; print(len(R5), sum(r['correct'] for r in R5), R5[0].get('id'))
print(json.load(open('sweep128.json'))[:3] if isinstance(json.load(open('sweep128.json')),list) else list(json.load(open('sweep128.json')).keys()))
```