```python
# Hypothesis: per-completion NLL (not prompt tokens) and gold-minus-base margins will quantify the repair needed; the saved top-k logits will expose whether errors are close formatting decisions or deep numerical uncertainty.
import os,json,numpy as np,collections,pandas as pd
base='$WSP_ROOT';work=base+'/wsp/runs/ockimi31_zoo_r2_q8b_p10/work';f=work+'/fwd_4'
print('meta',json.load(open(f+'/meta.json')))
for fn in sorted(os.listdir(f)):
 a=np.load(f+'/'+fn,mmap_mode='r');print(fn,a.shape,a.dtype)
rows=[json.loads(x) for x in open(base+'/wsp/practice/practice.jsonl')];rowmap={r['id']:r for r in rows};items=json.load(open(work+'/tf_dev_items.json'))
lp=np.load(f+'/token_logprobs.npy')
print('lp nan/values',np.nanmean(lp),np.nanmin(lp),np.nanmax(lp))
# Completion likelihood can be recovered by aligning gold tokenization to logprob offset: infer offset from first gold tokens and low NLL.
# use returned meta to get prompt lengths if available; print finite counts per row and first few positions
print('finite count summary',np.quantile(np.isfinite(lp).sum(1),[0,.25,.5,.75,1]))
print('first finite',[(i,np.where(np.isfinite(lp[i]))[0][:3].tolist()) for i in range(3)])
```