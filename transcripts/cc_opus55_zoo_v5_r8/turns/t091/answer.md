Next I'll check that the held-out confirmation file is ready before spending pass 9 on it.

```python
# hypothesis: held9.json holds 512 fresh practice ids (groups unused in dev1/sw_ids) ready for pass9
import json, os
W='runs/cc_opus55_zoo_v5_r8/work'
h=json.load(open(f'{W}/held9.json'))
print(type(h), len(h), h[:3])
print(sorted(os.listdir(W))[:60])
```