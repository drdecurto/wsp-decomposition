```python
# Check order compliance in gen_2 and tokenization of decision point
g2=[json.loads(l) for l in open('gen_2.jsonl')]
oc=Counter()
for x in g2:
    ks=re.findall(r'"(status|answer|facts|explanation)"\s*:',x['response'])
    oc[(tuple(ks[:4]),x['correct'])]+=1
print(oc.most_common(8))
s='{\n  "status": "solved",\n  "answer": {\n    "x": "1/2"\n  },\n  "facts": {'
e=tok.encode(s); print([tok.decode([i]) for i in e.ids])
for w in ['answer','explanation','facts','status']: print(w, tok.encode(w).ids)
print(g2[3]['response'][:600])
```