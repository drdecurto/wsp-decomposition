```python
# Hypothesis: the reproducible gain is concentrated in late down_proj status/boundary features; attention output tensors caused schema corruption, so a down-only v4c edit should retain gains with fewer regressions.
# Compare v2 vs v4c generations and isolate failure/view effects.
v2={g['id']:g for g in map(json.loads,open(WORK+'/gen_4_s2.jsonl'))}
v4={g['id']:g for g in map(json.loads,open(WORK+'/gen_3_s4.jsonl'))}
print('same edited outcomes',sum(v2[i]['correct']==v4[i]['correct'] for i in v2),'both correct',sum(v2[i]['correct'] and v4[i]['correct'] for i in v2))
for name,dd in [('v2',v2),('v4',v4)]:
    print(name,'by family',pd.DataFrame([{'family':g['family'],'correct':g['correct'],'invalid':g['failure']=='invalid_json'} for g in dd.values()]).groupby('family').mean().round(3).to_dict())
# Save v4c down-only at effective 4x, dropping o_proj.
for n in edited(): drop_edit(n)
sel4=[10,16,22,28,32,35]
for l in sel4:
    n=f'model.layers.{l}.mlp.down_proj.weight'
    save_edit(n,load_original(n)+4*adapter_delta('v4c_8b_s1',n))
# add layers 30 and 34 to make an eight-component, late-weighted edit
for l in [30,34]:
    n=f'model.layers.{l}.mlp.down_proj.weight'
    save_edit(n,load_original(n)+4*adapter_delta('v4c_8b_s1',n))
print('saved v4 down only',edited())
with open(WORK+'/notes.md','a') as f:f.write('- v2down 8 late tensors effective strengths 2/4/8: 18.75/25.78/3.91%; effective 4 = +10.16 +/-3.65pp, 18 right vs 5 lost. Effective 8 causes 120/128 truncation. Effective 4 v2: boundary 64.3%, but 19 invalid JSON. Next: v4c down-only at effective 4, layers 10,16,22,28,30,32,34,35, to remove attention-o schema side effects.\n')
```