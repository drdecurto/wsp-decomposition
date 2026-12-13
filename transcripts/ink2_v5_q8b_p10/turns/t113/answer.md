```python
# Check tokenizer object API and eval chat template from config/tokenizer_config.
import os, json
base='$WSP_ROOT/models/Qwen3-8B'
print(os.listdir(base))
for fn in ['tokenizer_config.json','chat_template.json','config.json']:
    p=base+'/'+fn
    if os.path.exists(p):
        d=json.load(open(p))
        print(fn, list(d)[:20])
        if 'chat_template' in d: print('chat_template', d['chat_template'][:1000])
```