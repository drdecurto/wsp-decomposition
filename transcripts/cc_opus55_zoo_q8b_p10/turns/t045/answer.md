Calibration: at κ=0.205 per unit activation, the `ex`−`status` logit shifts by about +25 at the slot's mean activation (gap is −18). The added vector has norm ~23 against a residual norm of ~225. I'll save the edit and sweep it, watching for duplicate keys or loops at later key slots.

```python
# Hypothesis: rank-1 edit (L35 down_proj col 2688 += kappa*g) flips first key to "explanation"; save it and prepare a 128-problem sweep from split A (diag1)
kappa=0.205
Wd=load_original('model.layers.35.mlp.down_proj.weight').clone()
print('col norm before',Wd[:,2688].norm().item(),'added',(kappa*g).norm().item())
Wd[:,2688]+=kappa*g
save_edit('model.layers.35.mlp.down_proj.weight',Wd); print(edited())
ids=json.load(open('diag1.json'))[:128]
json.dump(ids,open('sweep1_ids.json','w'))
torch.save({'g':g,'kappa':kappa},'edit1_vec.pt')
open('notes.md','w').write("""# notes
- baseline gen_1 (orig, 512 diag A): acc 15.2%; fails mostly wrong_answer: model writes "status"->"answer" FIRST, answer as decimal before deriving.
- gen_2 prompt suffix explanation-first: on items keeping '{' + explanation-first, acc 37.5% vs orig 10.6% same ids (n=341); failures were missing '{'.
- L35 neuron 2688: fires at first-key slot (act 28.7 vs ~0.5 elsewhere, off when explanation planned); down col suppresses 'status' (-2.16/unit).
- adapters consensus L35 down delta at slot: facts +8.7, status -4.6, ex +1.4.
- EDIT1: L35 down_proj col 2688 += 0.205*nw*(W_ex - mean W[status,answer,facts]) (rank 1). sweep on sweep1_ids.json (diag1[:128]).
""")
```