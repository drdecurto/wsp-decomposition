```python
# Deep-dive on saved forward data: (1) tf5 design + topk at vstart for A vs C; (2) fwd_2 intpart probes topk; (3) NAMES for MLP tensors
import json, collections, numpy as np
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
tf5m=json.load(open(W+'/tf5_meta.json'))
print('tf5 tags:',collections.Counter(x['tag'] for x in tf5m).most_common())
print('tf5 sample metas:',[x for x in tf5m[:4]])
tf5t=json.load(open(W+'/tf5_texts.json'))
print('n texts',len(tf5t))
print('A text tail:',repr(tf5t[0][-160:]))
# find a C text
iC=[i for i,x in enumerate(tf5m) if x['tag']=='vstart_C'][0]
print('C text tail:',repr(tf5t[iC][-160:]))
tf1=json.load(open(W+'/tf1_items.json'))
print('tf1 tags:',collections.Counter(x['tag'].split('|')[0] for x in tf1).most_common())
print('tf1 intpart sample:',repr(tf1[1]['completion'][-80:]))
print('NAMES sample:', [n for n in NAMES if 'layers.30' in n][:12])
```