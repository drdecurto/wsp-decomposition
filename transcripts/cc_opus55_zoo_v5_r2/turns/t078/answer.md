```python
# Same as before, fixing overwritten r (final-rms assumption 28)
R=28.0
v3=6*R/(S3*float(u3@(g*WU[tid['answer']]).numpy())) * u3
print('answer gain at P3', float((g*WU[tid['answer']]).numpy()@v3*S3/R), 'var', float((g*WU[947]).numpy()@v3*S3/R), 'facts',float((g*WU[tid['facts']]).numpy()@v3*S3/R))
Wn2=Wn.clone(); Wn2[:,torch.tensor(sel3)]+=torch.tensor(np.outer(v3,w3),dtype=torch.float32)
print('rel fro',float((Wn2-W0).norm()/W0.norm()),'rank',torch.linalg.matrix_rank(Wn2-W0).item())
os.makedirs('best_1',exist_ok=True); torch.save(Wn,'best_1/L35_down_E3.pt')
save_edit('model.layers.35.mlp.down_proj.weight',Wn2); np.save('e4_w3.npy',w3); np.save('e4_v3.npy',v3); np.save('e4_sel3.npy',sel3)
used=set(ids)|set(json.load(open('sweep1.json')))
c2_=[i for i in cand if i not in used]; ids2=list(np.random.default_rng(11).choice(c2_,512,replace=False)); json.dump(ids2,open('hold512b.json','w'))
open('notes.md','a').write("- Pass8 sweep E3 128 dev: a=.5 11.7, a=1 13.3 (+2.3+-1.7), a=2 9.4, a=3 1.6 (facts loops). Order flips to facts-first at a>=.5 (dose-response) but explanation stays shallow/decimals.\n- Pass9 both hold512 E3 a=1: 11.9->13.7 (+1.8+-1.2, 23 w->r 14 r->w); wrong_facts 69->42, schema +12 (missing answer / 'variance' top-level at P3). best_1/L35_down_E3.pt\n- E4 = E3 + rank-1 P3 component (+answer at key-open after explanation). Pass10 both hold512b.\n")
print(edited(), len(ids2))
```