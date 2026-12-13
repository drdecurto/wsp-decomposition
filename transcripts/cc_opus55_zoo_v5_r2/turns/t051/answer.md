```python
# Inspect pass-2 instructed prompts to reuse for steering-vector extraction
p2i=json.load(open('p2_ids.json')); p2p=json.load(open('p2_prompts.json')); print(len(p2i),len(p2p))
u0=[m for m in RW[p2i[0]]['prompt'] if m['role']=='user'][0]['content']
print(repr(p2p[0][len(u0)-200:] if p2p[0].startswith(u0[:50]) else p2p[0][-400:]))
print(repr(p2p[300][-350:]))
G2=[json.loads(l) for l in open('gen_2.jsonl')]; print(len(G2), G2[0].keys())
```