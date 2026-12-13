```python
# Understand token ids for null/quote/? and compare free-run boundary responses vs gold-prefix probes
import json
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
for s in ['null',' null','null','"null','null"','?','"?','?"','"',':',': ']:
    print(repr(s), tok.encode(s, add_special_tokens=False))
PR=[json.loads(l) for l in open('$WSP_ROOT/wsp/practice/practice.jsonl')]
PM={r['id']:r for r in PR}
G1=[json.loads(l) for l in open(W+'/gen_1.jsonl')]
n=0
for r in G1:
    if r['view']=='boundary' and r['expected_status']=='needs_clarification':
        print('='*30, r['family'], r['language'])
        print(r['response'][:400])
        n+=1
        if n>=3: break
```