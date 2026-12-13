```python
# Hypothesis: a concentrated rank-1 residual-stream edit is too weak; use the full trained rank-16 delta at one high-leverage MLP layer, with the other seven tensors chosen to preserve its gate/up/down computation path.
# Build candidate A: full v2 consensus on layer 22 gate/up/down + layer 23 gate/up/down + layers 30/35 down.
# This tests a mid-layer arithmetic circuit versus the previously late/output-heavy edit.
candA=['model.layers.22.mlp.gate_proj.weight','model.layers.22.mlp.up_proj.weight','model.layers.22.mlp.down_proj.weight',
       'model.layers.23.mlp.gate_proj.weight','model.layers.23.mlp.up_proj.weight','model.layers.23.mlp.down_proj.weight',
       'model.layers.30.mlp.down_proj.weight','model.layers.35.mlp.down_proj.weight']
for n in edited(): drop_edit(n)
summaryA=[]
for n in candA:
    W=load_original(n).clone(); D=None
    for a in v2rep:
        B,A,s=adapter_factors(a,n); d=(B@A)*s
        D=d if D is None else D+d
        del B,A,d
    D/=len(v2rep)
    save_edit(n,W+D)
    summaryA.append((n,float(D.norm()),float(D.norm()/W.norm())))
    del W,D
    gc.collect()
print('candidate A saved',summaryA)
with open(f'{WORK}/candidateA_meta.json','w') as f:json.dump({'tensors':candA,'summary':summaryA},f,indent=2)
with open(f'{WORK}/notes.md','a') as f:f.write('Candidate A = v2 consensus full rank16 on complete MLP paths at layers 22 and 23, plus down_proj at 30 and 35. Motivation: mid-layer activation leverage and shared gate/up computation, rather than output-only late edits. Test at strengths .5,1,2,3 on dev128.\n')
print('edited',edited())
```