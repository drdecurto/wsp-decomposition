```python
# gen_3 (suffix prompt): accuracy by first key, explanation length
r3=[json.loads(l) for l in open(W+'/gen_3.jsonl')]
import re
def firstkey(t):
    m=re.search(r'"(\w+)"',t); return m.group(1) if m else None
c=collections.defaultdict(lambda:[0,0])
for x in r3:
    k=firstkey(x['response']); c[k][0]+=1; c[k][1]+=bool(x['correct'])
print(dict(c))
print(json.load(open(W+'/p3_prompts.json'))[0][-600:])
x=[x for x in r3 if x['correct']][3]; print(x['response'][:700])
```