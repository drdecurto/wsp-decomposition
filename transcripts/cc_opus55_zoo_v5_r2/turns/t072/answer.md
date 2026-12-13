```python
# Inspect key order and failure modes per strength in pass 8: does facts-first happen, and why does s2/s3 break?
import re, collections
def order(resp):
    try: return tuple(json.loads(resp).keys())
    except Exception: return tuple(re.findall(r'\n  "(\w+)":',resp))[:5]
for s in ['original','s0.5','s1','s2','s3']:
    rows=[json.loads(l) for l in open(f'gen_8_{s}.jsonl')]
    print(s, collections.Counter(order(r['response']) for r in rows).most_common(3))
rows=[json.loads(l) for l in open('gen_8_s1.jsonl')]
fl=[r for r in rows if order(r['response'])[:2]==('status','facts')]
print(len(fl)); 
for r in fl[:2]: print(r['failure'], repr(r['response'][:600]))
r3=[json.loads(l) for l in open('gen_8_s3.jsonl')]; print(repr(r3[0]['response'][:400]))
```