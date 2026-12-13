The gen file has a different structure. Let me inspect its keys.```python
# Inspect gen_1.jsonl structure
import json
WORK='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
G=[json.loads(l) for l in open(WORK+'/gen_1.jsonl')]
print('N',len(G))
print('KEYS',list(G[0].keys()))
print('ROW0:',json.dumps({k:str(v)[:130] for k,v in G[0].items()},ensure_ascii=False))
```