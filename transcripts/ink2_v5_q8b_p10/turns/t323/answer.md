```python
import json
rows=[json.loads(l) for l in open('gen_1.jsonl')]
gold={}
with open('$WSP_ROOT/wsp/practice_v2/practice.jsonl') as f:
    for line in f:
        r=json.loads(line); gold[r['id']]=r
# Show a couple of full examples for affine/rate/energy to understand the math and why wrong
for rid in ['1783c1450ca19b1f2c59843d','6267a64b050930996b872f5d','0bc26766b533ab14a68a2a45','db509609ac61eb902323b76f']:
    g=gold[rid]
    print('='*40, rid, g['family'], g['view'], g['language'])
    for m in g['prompt']:
        print('--',m['role'],':',m['content'][:600])
    print('gold:', g['gold_response'][:400])
    r=next(x for x in rows if x['id']==rid)
    print('model:', r['response'][:600])
```