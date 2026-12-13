```python
# Did the key order change? Inspect order of keys in edited outputs, and wrong answers' content
import re
def order(r):
    return tuple(re.findall(r'^\s{2}"(\w+)"\s*:', r['response'], re.M))
for s in ['original','s1','s2']:
    R=[json.loads(l) for l in open(f'gen_9_{s}.jsonl')]
    print(s, collections.Counter(order(r) for r in R).most_common(4))
R1={json.loads(l)['id']:json.loads(l) for l in open('gen_9_s2.jsonl')}
x=[r for r in R1.values() if order(r)[:2]==('status','facts')][:1]
print(x[0]['response'][:600] if x else None, x[0]['failure'] if x else '')
```