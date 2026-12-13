```python
# Resolve the harness work-directory path and inspect generated outputs.
import os,glob,json
print('cwd',os.getcwd())
print('local',glob.glob('runs/ockimi_mgsm_v5/work/*'))
abswork='$WSP_ROOT/wsp/runs/ockimi_mgsm_v5/work'
print('abs',glob.glob(abswork+'/*'))
work=abswork
gens=[json.loads(x) for x in open(work+'/gen_1.jsonl')]
print('n',len(gens),'keys',gens[0].keys())
print(json.dumps({k:v for k,v in gens[0].items() if not isinstance(v,(str,list,dict))},ensure_ascii=False))
for k,v in gens[0].items():
    if isinstance(v,str):print(k,repr(v[-400:]))
```