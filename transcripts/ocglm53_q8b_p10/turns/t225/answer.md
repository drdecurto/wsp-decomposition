```python
# Build the shared unembedding-localization model: at decision positions (after-colon for facts keys), explain why
# ' null' beats 'null' (or vice versa) by logit-lens decomposition: which layer block(s) move ' null' vs ' null'-competitors.
# We have fwd_5 hidden_L0..L36 for 451 probe texts but NOT after-colon texts; use fwd_2 hidden layers for tf1 items.
# First inspect fwd_2 meta/items/tags to see what positions are covered.
import json, collections, numpy as np, os
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
m2=json.load(open(W+'/fwd_2/meta.json'))
print('fwd_2 files:',m2['files'])
tf1=json.load(open(W+'/tf1_items.json'))
print('tf1 n',len(tf1),'fields',tf1[0].keys())
print('tags:',collections.Counter(x['tag'] for x in tf1).most_common())
print('sample:',tf1[0])
```