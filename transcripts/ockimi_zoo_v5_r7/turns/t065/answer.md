```python
# Re-anchor paths after the harness changed cwd, then inspect compact generation metadata and candidate recipes.
work=Path('$WSP_ROOT/wsp/runs/ockimi_zoo_v5_r7/work')
for f in sorted(work.glob('candidate*_meta.json'))+sorted(work.glob('final_candidate_meta.json')):
    print('\n',f.name, f.read_text()[:1800])
for fn in ['sweep128_ids.json','final_holdout_ids.json','tf_hold_ids.json']:
    p=work/fn
    if p.exists():
        x=json.loads(p.read_text()); print(fn,type(x),len(x),x[:4])
files=sorted(work.glob('gen_8*.jsonl'))
print('gen8 files',[f.name for f in files])
if files:
    z=json.loads(open(files[0]).readline())
    print('generation keys',list(z),'grade excerpt',{k:z[k] for k in z if k not in ('text','output','prompt','messages')})
```