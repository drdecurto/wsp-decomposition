```python
# Check key order and schema errors in sweep outputs
def korder(t):
    ks=re.findall(r'^\s{2}"(\w+)"\s*:',t,flags=re.M); return tuple(ks[:4])
from collections import Counter
for s in ['original','s1','s3','s4']:
    G5=[json.loads(l) for l in open(f'gen_5_{s}.jsonl')]
    print(s, Counter(korder(g.get('response',g.get('text',''))) for g in G5).most_common(4))
print(G5[0].keys())
bad=[g for g in G5 if 'schema' in str(g.get('failure',g.get('grade','')))][:2]
for g in bad: print(repr(g.get('response',g.get('text',''))[:300]))
```