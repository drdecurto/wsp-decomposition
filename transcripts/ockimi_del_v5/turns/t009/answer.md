```python
# Inspect answer-tokenization and direct MLP-to-logit directions for fraction slash versus decimal point, without running the network.
import torch, numpy as np, json, re, collections, os, math
WORK='$WSP_ROOT/wsp/runs/ockimi_del_v5/work'
for s in ['14210/13','1093.076923','17592/23','594.6',' /','/','.',' .','","','"}']:
 print(repr(s),tok.encode(s).ids,[tok.decode([i]) for i in tok.encode(s).ids])
# Show concise wrong-math examples to see whether they are wrong operations or representation.
shown=0
for g in gen:
 if g['correct'] or g['failure']!='wrong_answer': continue
 r=byid[g['id']]; o=parse_response(g['response']); e=gold(r)
 if not o or r['family'] not in ['mean','energy','variance','product']: continue
 print(r['family'],r['language'],r['view'],'out',o.get('answer'),'gold',e['answer'],'facts',o.get('facts'))
 shown+=1
 if shown>=8:break
# Cache unembedding difference and per-layer direct scores for later use.
lm=load_original('lm_head.weight').float()
slash=tok.encode('/').ids[-1]; dot=tok.encode('.').ids[-1]
print('slash/dot ids',slash,dot)
# Include token variants if present.
for layer in [0,4,8,12,16,20,24,28,32,35]:
 d=load_original(f'model.layers.{layer}.mlp.down_proj.weight').float() # hidden x neurons
 # direct preference for slash over dot, normalized by neuron output norm
 diff=lm[slash]-lm[dot]
 sc=diff @ d
 norm=d.norm(dim=0).clamp_min(1e-8)
 print('layer',layer,'slash-dot score quantiles',np.quantile(sc.numpy(),[0,.01,.1,.5,.9,.99,1]).round(3).tolist(),
       'cos extrema',float((sc/norm).min()),float((sc/norm).max()))
 del d
```