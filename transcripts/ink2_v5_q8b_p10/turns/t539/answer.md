```python
import os, json
import numpy as np
import sys
sys.path.insert(0, os.getcwd())
wd = os.getcwd()
rows_meta = json.load(open(wd + '/fwd_2/meta.json'))
print(rows_meta['n_texts'])
# reconstruct texts the same way: need practice prompt + gold
practice = {}
for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl'):
    d = json.loads(l)
    practice[d['id']] = d
items = json.load(open(wd + '/tf_items.json'))
cfg = json.load(open('$WSP_ROOT/models/Qwen3-8B/tokenizer_config.json'))
tmpl = cfg['chat_template']
from tokenizers importTokenizer
print('ok', len(items))
```