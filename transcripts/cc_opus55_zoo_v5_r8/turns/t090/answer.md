```python
# Bake strength 0.5 (c=200) and build a fresh held-out set of 512 practice problems (groups unused so far)
dW=torch.outer(v*0.5,w); save_edit(name, W0+dW)
print('rel fro', float(dW.norm()/W0.norm()), edited())
used={P[i]['group_id'] for i in dev1+sw}
cand=[i for i,d in P.items() if d['split']=='practice' and d['group_id'] not in used]
random.seed(9); held=random.sample(cand,512); json.dump(held,open(W+'/held9.json','w'))
print(len(cand), collections.Counter(P[i]['view'] for i in held).most_common(9))
import shutil; os.makedirs(W+'/best_1',exist_ok=True); torch.save({'v':v*0.5,'w':w},W+'/best_1/ex_first_s05.pt')
with open(W+'/notes.md','a') as f: f.write("""
- pass8 sweep ex_first (sw_ids 128): orig 8.6%; s0.5 15.6% (+7.0+-2.5, w->r10 r->w1); s1 14.8%; s2/s4 0% (cut: spurious 'ex'/'status' loops at later keys). 100% outputs explanation-first at s0.5.
- BAKED s=0.5 (c=200), L35 down_proj rank1, rel fro ~2.9%. saved best_1/ex_first_s05.pt. next: pass9 both on held9.json (512 fresh groups).
""")
```