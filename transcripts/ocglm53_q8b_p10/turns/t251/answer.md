```python
# STEP 1: verify fwd pool mode, tensor names, per-family C/D fraction success, non-boundary wrong_facts nature
import json, os, collections, re
from fractions import Fraction
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
m5=json.load(open(W+'/fwd_5/meta.json')); m6=json.load(open(W+'/fwd_6/meta.json'))
print('fwd5 keys:',list(m5.keys())); print('pool fwd5:',m5.get('pool'),'| fwd6:',m6.get('pool'))
print('fwd5 n_texts',m5['n_texts'],'shapes hidden?', m5.get('hidden_shapes'))
print('fwd6 tags? meta sample:', {k:v for k,v in m6.items() if k not in ('n_tokens',)})
print('NAMES has L34/35 down_proj:', [n for n in NAMES if 'layers.3' in n and 'down_proj' in n][:6])
print('norm/lm_head in NAMES:', [n for n in NAMES if 'norm.weight' in n or 'lm_head' in n][:5])
```