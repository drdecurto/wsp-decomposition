```python
# Hypothesis: Create a helper module `utils.py` in the work directory so that whenever the compute job restarts, we can `from utils import *` in 1 line!
with open("utils.py", "w") as f:
    f.write('''import json, os, sys, math
import numpy as np
import torch
from collections import Counter, defaultdict
from fractions import Fraction
from tokenizers import Tokenizer

tok = Tokenizer.from_file("$WSP_ROOT/models/Qwen3-8B/tokenizer.json")

with open("gen_1.jsonl") as _f:
    gen1 = [json.loads(line) for line in _f]

practice_by_id = {}
with open("$WSP_ROOT/wsp/practice/practice.jsonl") as _f:
    for line in _f:
        row = json.loads(line)
        practice_by_id[row["id"]] = row

with open("splits.json") as _f:
    splits = json.load(_f)

def val_equal(gv, pv):
    if gv is None:
        return pv is None
    if pv is None:
        return False
    try:
        gf = Fraction(str(gv).strip())
        pf = Fraction(str(pv).strip())
        return gf == pf
    except:
        return str(gv).strip() == str(pv).strip()

def dict_equal(gd, pd):
    if not isinstance(pd, dict) or set(gd.keys()) != set(pd.keys()):
        return False
    return all(val_equal(gd[k], pd[k]) for k in gd)
''')

from utils import *
print("Loaded utils.py successfully! gen1:", len(gen1), "practice:", len(practice_by_id))
```