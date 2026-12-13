```python
# Hypothesis: candidate C's layer35 averaging explains its extra failures only if restoring the exact single-seed layer35 recovers the earlier v4c output pattern; otherwise retain the measured 4x v4c baseline for confirmation.
# Reconstruct exact pass-5 baseline: 4x v4c_s1 down_proj at 10,16,22,28,30,32,34,35.
for name in edited(): drop_edit(name)
base_layers=[10,16,22,28,30,32,34,35]
for l in base_layers:
    name=f'model.layers.{l}.mlp.down_proj.weight'
    orig=load_original(name)
    save_edit(name,orig+4*adapter_delta('v4c_8b_s1',name).float())
    del orig
spec={'adapter':'v4c_8b_s1','scale':4.0,'layers':base_layers,'rank_each':16,
      'rationale':'strongest measured paired gain; fresh 128-prompt dose response positive through 4x'}
json.dump(spec,open(f'{W}/final_candidate_spec.json','w'),indent=2)
print('Final candidate saved:',edited())
for l in base_layers:
    name=f'model.layers.{l}.mlp.down_proj.weight'
    o=load_original(name); e=load(name); d=e-o
    print(l,'rank',16,'edit/orig Frobenius',round((d.norm()/o.norm()).item(),6),'abs Frobenius',round(d.norm().item(),4))
    del o,e,d
# Verify held-out confirmation selection is disjoint from all tuning/generation selections.
final=json.load(open(f'{W}/final_ids.json'))
used=set(ids['diagnostic'])|set(ids['dose'])|set(ids['sweep128'])|set(json.load(open(f'{W}/v2_tuning128_ids.json')))
print('confirmation n/groups/overlap with selection',len(final),len({meta[i]['group_id'] for i in final}),len(set(final)&used))
print('confirmation coverage languages/views',Counter(meta[i]['language'] for i in final),Counter(meta[i]['view'] for i in final))
```