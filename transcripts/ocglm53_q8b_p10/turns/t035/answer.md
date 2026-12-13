notes.md is minimal — the real diagnostics live in the pass outputs (`gen_1.jsonl`, `fwd_2/`). Let me recover the full state: kernel vars `b`/`c`, dir contents, and the pass-1 results file.```python
# Inspect surviving kernel vars b,c and pass artifacts (fwd_2, edited, .kq, gen_1)
import os, json
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
print('b:',type(b).__name__, (len(b) if hasattr(b,'__len__') else ''))
print('c:',type(c).__name__, (len(c) if hasattr(c,'__len__') else ''))
try:
    print('b sample:', repr(b)[:200] if not isinstance(b,dict) else list(b.keys())[:10])
except Exception as e: print('b err',e)
try:
    print('c sample:', repr(c)[:200])
except Exception as e: print('c err',e)
print('fwd_2:', os.listdir(W+'/fwd_2'))
print('edited:', os.listdir(W+'/edited') if os.path.isdir(W+'/edited') else 'none')
print('.kq:', repr(open(W+'/.kq',errors='replace').read()[:200]) if os.path.isfile(W+'/.kq') else 'dir/'+str(os.listdir(W+'/.kq')) if os.path.isdir(W+'/.kq') else 'missing')
print('gen_1 lines:', sum(1 for _ in open(W+'/gen_1.jsonl')))
print('tf1 items:', len(json.load(open(W+'/tf1_items.json'))))
print('tf2 items:', len(json.load(open(W+'/tf2_items.json'))))
print('heldout groups:', len(json.load(open(W+'/heldout_groups.json'))))
```