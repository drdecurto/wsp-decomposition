```python
# Rebuild context: inspect forward-pass result dirs and generation files
import os, json
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
for d in ['fwd_2','fwd_5','fwd_6','.kq','edited']:
    p=os.path.join(W,d)
    print('==',d, sorted(os.listdir(p))[:20])
    mp=os.path.join(p,'meta.json')
    if os.path.exists(mp):
        m=json.load(open(mp))
        print('   meta keys:', list(m.keys())[:20])
        s=json.dumps(m)[:600]
        print('   ', s)
# gen files structure
for f in ['gen_1.jsonl','gen_3.jsonl','gen_4.jsonl']:
    lines=open(os.path.join(W,f)).readlines()
    r=json.loads(lines[0])
    print('==',f,len(lines),'rows; keys:',list(r.keys()))
```