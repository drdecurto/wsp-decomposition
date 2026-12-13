```python
# Hypothesis: many new invalid/schema failures are avoidable truncations or wrong key ordering, and their distribution will show whether v2 or v3 components should replace part of the edit.
e5=[json.loads(x) for x in open(WORK+'/gen_5_edited.jsonl')]
o5={g['id']:g for g in map(json.loads,open(WORK+'/gen_5_original.jsonl'))}
parse=collections.Counter()
for g in e5:
    try:
        x=json.loads(g['response']); parse[('ok',g['failure'])]+=1
    except Exception as ex: parse[(type(ex).__name__,g['failure'])]+=1
print('parse/failure',parse)
print('edited by family',pd.DataFrame([{'family':g['family'],'correct':g['correct'],'invalid':g['failure']=='invalid_json','schema':g['failure']=='wrong_schema'} for g in e5]).groupby('family').agg(['mean','sum']).round(3).to_string())
print('transitions',collections.Counter((o5[g['id']]['failure'],g['failure']) for g in e5).most_common(20))
for g in [x for x in e5 if x['failure']=='invalid_json'][:3]:
    print('invalid sample',g['family'],g['view'],g['completion_tokens'],repr(g['response'][-250:]))
# Compare per-tensor cross-recipe alignment specifically on selected down matrices.
for l in [10,16,22,28,30,32,34,35]:
    n=f'model.layers.{l}.mlp.down_proj.weight'
    d2=adapter_delta('v2_mined',n).float();d3=adapter_delta('v3_mined',n).float();d4=adapter_delta('v4c_8b_s1',n).float()
    print(l,'norms',*[round(float(d.norm()),3) for d in [d2,d3,d4]],'cos23/24/34',*[round(float(torch.nn.functional.cosine_similarity(x.flatten(),y.flatten(),dim=0)),3) for x,y in [(d2,d3),(d2,d4),(d3,d4)]])
with open(WORK+'/notes.md','a') as f:f.write('- v4c down-only 4x on 512 diagnostic: 22.66% vs 16.21%, paired +6.45 +/-1.65pp, 53 repairs vs 20 regressions. Boundary 14.1->39.1%; wrong_answer 323->238, but invalid_json 3->62, schema 0->30, cut 9->22. Retained as provisional baseline only.\n')
```