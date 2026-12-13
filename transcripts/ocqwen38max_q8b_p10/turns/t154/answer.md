```python
# Hypothesis: read full notes and fwd meta/edit metadata to infer what each forward pass tested and what current edit is.
import os, json
work = '$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work'
print(open(os.path.join(work,'notes.md')).read())
for d in ['fwd_2','fwd_3','fwd_4','fwd_5','fwd_7','edit_v1','edit_v2','edit_v2b','edit_v3']:
    p=os.path.join(work,d)
    if os.path.isdir(p):
        print('\nDIR', d, sorted(os.listdir(p))[:10])
        if os.path.exists(os.path.join(p,'meta.json')):
            meta=json.load(open(os.path.join(p,'meta.json')))
            print(json.dumps({k:meta[k] for k in meta if k not in ['texts','items','chats']}, indent=1)[:1500])
    elif os.path.isfile(p):
        print(d, os.path.getsize(p))
```