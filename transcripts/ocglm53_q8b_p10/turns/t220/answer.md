```python
# Map tokenization of the actual "?": how does the response encode '?' as a JSON string value, and where exactly is the decision point?
import json, collections, re, numpy as np
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
g1=[json.loads(l) for l in open(W+'/gen_1.jsonl')]
need=[r for r in g1 if r['expected_status']=='needs_clarification']
print('needs rows',len(need))
def enc(s): return tok.encode(s).ids
def dec(x): return tok.decode([int(x)])
# how do failing responses encode '"key": "?"' ?
for r in need[:8]:
    t=r['response']
    fm=re.search(r'"facts"\s*:\s*\{',t)
    seg=t[fm.end():fm.end()+120] if fm else ''
    print('---',r['language'],r['view'],'|',repr(seg[:90]))
# tokenize '": "?"' and '": null'
for s in ['": "?"','": null','": null,','": "?"',' : "?"',': "?"']:
    print(repr(s),enc(s),[repr(dec(x)) for x in enc(s)])
# In failing resp, find exact char positions
r=[x for x in need if x['correct'] not in (True,'True') and '"?"' in x['response']][0]
t=r['response']
i=t.find('"?"')
print('ctx:',repr(t[i-25:i+12]))
ids=enc(t[:i+2])
print('last8:',[repr(dec(j)) for j in ids[-8:]])
# decision position: after the opening quote token(s)
# Check: ' "?' merged token: encode ' "?' -> we saw [43869]. And ' "' alone?
for s in [' "','"',' "?',' ?','"?']:
    print(repr(s),enc(s),[repr(dec(x)) for x in enc(s)])
```