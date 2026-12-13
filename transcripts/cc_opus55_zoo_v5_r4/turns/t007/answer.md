That confirms the fault: `W` was relative to the old working directory. Here is the original orientation cell rerun with `W = '.'`. It's guarded so a missing global (`ADAPTERS`, `ZOO_INFO`, `edited`) gets reported instead of crashing the cell:

```python
# Hypothesis: none yet — orient: check notes, data stats, zoo descriptions.
import os, json
W = '.'
print(open(f'{W}/notes.md').read()[:3000] if os.path.exists(f'{W}/notes.md') else 'no notes')
print(os.listdir(W))
sp = '$WSP_ROOT/wsp/practice_v2/stats.json'
try:
    st = json.load(open(sp)); print(json.dumps(st)[:1500])
except Exception as e:
    print("stats err:", repr(e))
for name in ['ADAPTERS', 'ZOO_INFO', 'edited']:
    print(name, 'defined' if name in globals() else 'MISSING')
try:
    for a in ADAPTERS: print(a, ZOO_INFO[a]['description'][:200])
except Exception as e:
    print("zoo err:", repr(e))
try:
    print(edited())
except Exception as e:
    print("edited err:", repr(e))
```