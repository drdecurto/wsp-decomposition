```python
# Analyze edited model file presence and structure of runs dir
import os
work = '$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work'
print(open(work+'/.kq').read()[:200] if os.path.exists(work+'/.kq') else 'no .kq')
print(os.listdir(work+'/edited'))
print(json.dumps(json.load(open(work+'/sample_ids.json'))[:5], indent=0) if False else len(json.load(open(work+'/sample_ids.json'))))
```