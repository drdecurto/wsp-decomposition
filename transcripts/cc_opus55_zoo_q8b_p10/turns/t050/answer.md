Corrected: the true first-key gap is about −34 logits and the pre-norm residual rms is about 20. Edit1 at 1× therefore shifted the gap by only ~4, so a flip needs ~10× (column norm ~8). Neuron 2688 also fires at other key slots, which produced the misplaced top-level keys seen at 2.5×. A single-neuron output rewrite is too blunt here, so I'm dropping edit1.

Next hypothesis: the improvement lives in the changes the 13 adapters share (different data selections and seeds). These are concentrated in the last MLPs (L34–35 gate/up have the highest norm × agreement and carry the facts-first push). I'll build the cross-adapter mean delta for 8 tensors (L35 and L34 gate/up/down, plus L33 gate/up), truncated to rank 32, and sweep its strength.

```python
# Hypothesis: shared (13-adapter mean) delta in last MLPs (L33-35) carries the format/first-key change; build rank-32 consensus edit on 8 tensors
drop_edit('model.layers.35.mlp.down_proj.weight')
sel=[f'model.layers.{l}.mlp.{k}_proj.weight' for l in [35,34] for k in ['gate','up','down']]+[f'model.layers.33.mlp.{k}_proj.weight' for k in ['gate','up']]
rep=[]
for n in sel:
    Bc,Ac=mean_delta(n); b,a_,Sv=lowrank(Bc,Ac,32); D=b@a_
    W0=load_original(n); save_edit(n,W0+D)
    rep.append((n.split('layers.')[1],32,round(float(D.norm()/W0.norm()),5)))
    del W0,D; gc.collect()
print(rep); print(edited())
with open('notes.md','a') as f: f.write("""- PASS4 sweep EDIT1 (s .5/1/1.5/2.5): no change (first key flips only 16/128 at 2.5, then dup/misplaced keys). BUG: hidden_L36 is post-final-norm; true gap ex-status ~-34, pre-norm rms ~20 => edit1 ~10x under-dosed; 2688 also fires at other key slots. Dropped.
- EDIT2: 13-adapter mean delta rank32 on L35,L34 gate/up/down + L33 gate/up. """+str(rep)+"\n")
```