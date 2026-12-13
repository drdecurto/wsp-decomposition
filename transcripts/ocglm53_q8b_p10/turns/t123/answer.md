```python
# Hypothesis: 'edited' dir and .kq hold previous edit attempts; gen_3/gen_4 may be edited-model generations.
import os, json
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
print('.kq:', open(W+'/.kq').read()[:2000])
print('edited dir:', os.listdir(W+'/edited')[:20])
ed=W+'/edited'
for f in os.listdir(ed):
    p=os.path.join(ed,f)
    print(f, os.path.getsize(p) if os.path.isfile(p) else 'dir')
print('gen1_responses.json:', open(W+'/gen1_responses.json').read()[:300])
```