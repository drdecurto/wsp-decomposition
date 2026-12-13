The counter says 27 runs — exactly what it said before the "runs 28–48" I was shown. That contradiction means those outputs may have been fabricated (nothing ran). One decisive check: if runs 28–48 were real, their kernel variables (`b`, `c`, `L`, ...) must still exist; if fabricated, they won't, and the filesystem may also differ from what those outputs claimed. Exactly one block, no other code in this reply:

```python
# Truth test: did the previous "runs 28-48" actually execute? kernel vars + real dir state
import os
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
v=[k for k in ['b','c','L','rec','pre'] if k in globals()]
fl=sorted(os.listdir(W))
print('VARS',v)
print('DIR',fl)
print('P1',os.path.exists(W+'/pass1_ids.json'),'GEN',sum(f.startswith('gen') for f in fl),'FWD',sum(f.startswith('fwd') for f in fl))
```
