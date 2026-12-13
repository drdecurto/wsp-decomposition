```python
# Refine: orthogonalize write direction against digit/quote unembeddings (reduce off-target logit effects), strength-equivalent ~2.5
dig=[tok.encode(str(d)).ids[0] for d in range(10)]
extra=[QT, tok.encode('"').ids[0], tok.encode(' ').ids[0], tok.encode('.').ids[0], tok.encode('/').ids[0]]
M=torch.stack([gam*U[t] for t in dig+extra])  # k x 4096
Qm,_=torch.linalg.qr(M.T)
w2=w - Qm@(Qm.T@w)
eff=float(w2@w)/float(w2.norm())/float(w.norm())
print('retained null-? effect fraction per unit norm', round(eff,3))
S=2.5
for l,(j,A) in plan.items():
    W0=load_original(f'model.layers.{l}.mlp.down_proj.weight'); Wd=W0.clone()
    a=float(A[mk].mean()); beta=7.0*R/(a*float(w.norm()))*S/eff
    Wd[:,j]+=beta*w2/w2.norm(); save_edit(f'model.layers.{l}.mlp.down_proj.weight',Wd)
    d=Wd-W0; print(l,j,'beta',round(beta,2),'rel size',float(d.norm()/W0.norm()))
print(edited())
import shutil; shutil.copytree('edited','best_nullfix_v2',dirs_exist_ok=True)
# held-out confirmation set: hold groups, natural view mix, not in sweep6
used=set(sw)
hp=[r['id'] for r in rows if r['split']=='practice' and r['group_id'] in hold and r['view']!='units' and r['id'] not in used]
random.seed(7); random.shuffle(hp); conf=hp[:512]; json.dump(conf,open('conf7.json','w'))
print(collections.Counter(byid[i]['view'] for i in conf))
```