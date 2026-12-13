```python
# Rebuild E3 with centered readout w2 (P1 median s=118 -> nominal +20 logit facts-vs-answer at P1), save and set up sweep on sweep1 ids
S2=float(np.median(s2[y])); c2=20*r/(S2*float(u@u)); v2=c2*u
Wn=W0.clone(); Wn[:,torch.tensor(sel)]+=torch.tensor(np.outer(v2,w2),dtype=torch.float32)
print('rel fro',float((Wn-W0).norm()/W0.norm()), 'rank', torch.linalg.matrix_rank(Wn-W0).item())
save_edit('model.layers.35.mlp.down_proj.weight',Wn); np.save('e3_w2.npy',w2); np.save('e3_v2.npy',v2)
print(edited(), len(json.load(open('sweep1.json'))))
open('notes.md','a').write("\n- E2 (L12 rank1) sweep pass7: 10.9->11.7-12.5, noise. DROPPED.\n- E3: rank-1 L35 down_proj: read=centered ridge-LDA over 200 L35 neurons selective for P1 (key-open after status; P1 s~118, others ~0+-25), write=g*(WU[facts]-WU[answer]) scaled for +20 logits at P1 (assumed final rms 28). rel fro .03. files e3_*.npy\n")
```