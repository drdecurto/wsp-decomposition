```python
# Summarize gen_7 sweep per strength
G7={}
for s in ['original','s0.5','s1','s2']:
    R=[json.loads(l) for l in open(f'gen_7_{s}.jsonl')]; G7[s]={r['id']:r for r in R}
    acc=sum(r['correct'] for r in R)/len(R)
    print(s, f'{acc:.3f}', collections.Counter(r['failure'] for r in R).most_common(6), 'len',sum(r['completion_tokens'] for r in R)/len(R))
o=G7['original']
for s in ['s0.5','s1','s2']:
    wr=sum(G7[s][i]['correct'] and not o[i]['correct'] for i in o); rw=sum(o[i]['correct'] and not G7[s][i]['correct'] for i in o)
    print(s,'w->r',wr,'r->w',rw)
print(G7['s1'][list(o)[3]]['response'][:300])
```