```python
# Hypothesis: hidden state/config files in work may reveal prior analysis; also quantify how many invalid_json are repairable by brace fixing.
import os, json, collections
work='$WSP_ROOT/wsp/runs/ocqwen38max_zoo_q8b_p10/work'
for p in ['.config','.kq']:
    fp=work+'/'+p
    print(fp, os.path.getsize(fp))
    try:
        txt=open(fp,'rb').read()[:1000]
        print(txt)
    except Exception as e: print(e)
runsdir=work+'/runs/ocqwen38max_zoo_q8b_p10'
print(os.listdir(runsdir))
```