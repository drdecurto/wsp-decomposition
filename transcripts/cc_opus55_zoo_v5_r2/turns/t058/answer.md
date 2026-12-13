```python
# Build E2: rank-1 steering edit — inject instr-minus-plain mean residual diff (layer 12) via near-constant neuron L12/11248's down_proj column
for nm in edited(): drop_edit(nm)
A12=np.load('fwd_6/mlp_act_L12.npy'); A12b=None
j=11248; mact=float(A12[:,j].mean())
nm12='model.layers.12.mlp.down_proj.weight'; W12=load_original(nm12)
col_add=torch.tensor(SV[12]/mact,dtype=torch.float32)
Wn=W12.clone(); Wn[:,j]+=col_add; save_edit(nm12,Wn)
print(edited(), 'col norm',W12[:,j].norm().item(),'add norm',col_add.norm().item(),'rel tensor',(col_add.norm()/W12.norm()).item())
# what does mu_12 look like in vocab (logit lens-ish)
sc=LM@(gN*torch.tensor(SV[12])); print([tok.decode([int(t)]) for t in torch.topk(sc,15).indices])
with open('notes.md','a') as fh: fh.write("- Pass5 sweep E1 (L35 all+L34down consensus) 128 dev: acc 10.9 at a=1..4 (=orig); a>=3 moves facts/explanation first but schema breaks; explanation stays shallow, answers decimals. E1 DROPPED.\n- Pass6 TF: fwd_6 plain vs instructed(order+derive) prompts with same good response prefix; mean diff |mu| L12=1.8 (|h|54), cos .35. E2 = rank-1 add mu12/0.25 to L12 down_proj col 11248 (near-constant neuron mean .25 sd .07).\n")
```