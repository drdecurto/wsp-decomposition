```python
# Held-out gain is confirmed (+8.85pp, 41 WR / 7 RW). Diagnose residual regressions and test whether recipe averaging reduces the new invalid-JSON errors.
eh=[json.loads(x) for x in open(ROOT+'/gen_5_edited.jsonl')]; oh={g['id']:g for g in [json.loads(x) for x in open(ROOT+'/gen_5_original.jsonl')]}
print('WR/RW by family/view')
print('WR',collections.Counter((byid[g['id']]['family'],byid[g['id']]['view']) for g in eh if g['correct'] and not oh[g['id']]['correct']))
print('RW',collections.Counter((byid[g['id']]['family'],byid[g['id']]['view']) for g in eh if not g['correct'] and oh[g['id']]['correct']))
print('transitions',collections.Counter((oh[g['id']]['failure'] if not oh[g['id']]['correct'] else 'correct',g['failure'] if not g['correct'] else 'correct') for g in eh))
for g in eh:
    if not g['correct'] and oh[g['id']]['correct']:
        print('\nRW',byid[g['id']]['family'],byid[g['id']]['view'],g['failure'],'OLD',oh[g['id']]['response'][:220].replace('\n',' '),'NEW',g['response'][:220].replace('\n',' '))
# Compare gate updates across recipes and seeds directly; v4 mean may add unnecessary JSON-destabilizing components.
for l in range(22,30):
    n=f'model.layers.{l}.mlp.gate_proj.weight'
    Dv=sum(adapter_delta(a,n) for a in seedgroups[2])/3
    Dm=sum(adapter_delta(a,n) for a in seedgroups[0])/3
    Dr=sum(adapter_delta(a,n) for a in seedgroups[1])/3
    def cos(x,y): return float((x*y).sum()/(torch.linalg.norm(x)*torch.linalg.norm(y)))
    print(l,'v4norm',round(float(torch.linalg.norm(Dv)),3),'cos v4-mined',round(cos(Dv,Dm),3),'v4-random',round(cos(Dv,Dr),3),'mined-random',round(cos(Dm,Dr),3))
    del Dv,Dm,Dr
```