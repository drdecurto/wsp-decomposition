```python
# Broaden from the terminal block to a distributed early/mid/late attention circuit; these carry fact extraction before arithmetic.
for n in edited(): drop_edit(n)
# Four layers x q/k projections: test query/key routing rather than output assembly.
chosen=[]
for l in [8,16,24,32]:
    for p in ['q_proj','k_proj']:
        chosen.append(f'model.layers.{l}.self_attn.{p}.weight')
info=[]
for name in chosen:
    orig=load_original(name).float();delta=sum(adapter_delta(a,name).float() for a in ['v2_mined','v2_mined_s1','v2_mined_s2'])/3
    save_edit(name,orig+delta);info.append((name,float(delta.norm()/orig.norm())))
print('candidate5',info)
with open(work+'/notes.md','a') as f:
    f.write('\nCandidate4 full layer35 + layer31 down: dev128 2x 10.94% zero transitions; 4x 10.94% with 4 wrong->right and 4 right->wrong. Complete terminal block still insufficient.\n')
    f.write('Candidate5: distributed q/k layers8,16,24,32, three-seed mean. Sweep strengths 1,2,4.\n')
# Ensure first four baseline correct/wrong types represented in dev128 for sensitivity.
print('dev baseline correctness',collections.Counter(g['correct'] for g in g5o))
```