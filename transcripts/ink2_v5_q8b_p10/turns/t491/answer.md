```python
# Inspect the system prompt / contract and gold answer format distribution
import json, os, re, collections
os.chdir('$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work')
with open('$WSP_ROOT/wsp/practice_v2/practice.jsonl') as f:
    line = f.readline()
r = json.loads(line)
print(json.dumps(r['prompt'], indent=1)[:3000])
print('WORLD:', json.dumps(r['world'])[:500])
print('GOLD:', r['gold_response'])
```