```python
# Reconstruct: (1) variant prompt definitions from pv*/meta files; (2) gen_1 failure profile; (3) find code that computed unquoted_null
import json, collections, os, re
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
# find unquoted_null code
for k in range(140,171):
    p=f'{W}/.kq/code_{k}.py'
    s=open(p).read()
    if 'unquoted_null' in s:
        print('=== code',k,'has unquoted_null'); print(s[:1800]); break
for f in ['pv_meta.json','pv2_meta.json','pv2b_meta.json','probe_meta.json']:
    m=json.load(open(W+'/'+f))
    print('='*10,f,'n=',len(m))
    vs=collections.Counter(x.get('v',x.get('tag','?')) for x in m)
    print(' variants:',vs.most_common())
    # print one prompt per variant
    seen=set()
    for x in m:
        v=x.get('v',x.get('tag'))
        if v in seen: continue
        seen.add(v)
        print(' ---',v, {kk:vv for kk,vv in x.items() if kk not in ('v','tag')} if not isinstance(x.get('prompt'),str) else '')
    break
```