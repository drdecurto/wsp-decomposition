```python
# Hypothesis: .config and .kq hold prior analysis state; also check gen_8_s3 is the current edit and reconstruct sweep->edit strength mapping.
import os, json
work='$WSP_ROOT/wsp/runs/ocqwen38max_zoo_q8b_p10/work'
for p in ['.config','.kq']:
    fp=work+'/'+p
    print('===',fp)
    for root,dirs,files in os.walk(fp):
        for f in files:
            full=os.path.join(root,f)
            print(full, os.path.getsize(full))
```