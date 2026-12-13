```python
# Hypothesis: rank-1 effective x8 improves by amplifying the reproducible arithmetic/status direction; inspect whether adding only the second shared direction is likely to repair or aggravate its residual failures.
def load_gen(k,suffix): return rd(f'{work}/gen_{k}_{suffix}.jsonl')
r1=load_gen(8,'s2'); full=load_gen(6,'s4'); orig=load_gen(8,'original')
for name,g in [('rank1_x8',r1),('full_x4',full)]:
 print(name,'correct',sum(x['correct'] for x in g.values()),collections.Counter((pr[i]['family'],x['failure']) for i,x in g.items() if not x['correct']).most_common(12))
 print('by family acc',{f:round(np.mean([x['correct'] for i,x in g.items() if pr[i]['family']==f]),3) for f in sorted(set(pr[i]['family'] for i in g))})
print('rank1 vs full: only rank1',sum(r1[i]['correct'] and not full[i]['correct'] for i in r1),'only full',sum(full[i]['correct'] and not r1[i]['correct'] for i in r1))
for i in r1:
 if r1[i]['correct']!=full[i]['correct'] and (r1[i]['correct'] or full[i]['correct']):
  print(i,pr[i]['family'],pr[i]['view'],'R1',r1[i]['correct'],r1[i]['failure'],'FULL',full[i]['correct'],full[i]['failure'])
# Quantify reproducibility of leading two singular subspaces across independent seeds.
for l in [22,26,29]:
 n=f'model.layers.{l}.mlp.gate_proj.weight'
 us=[]
 for a in ['v2_mined','v2_mined_s1','v2_mined_s2']:
  u,s,v=torch.linalg.svd(adapter_delta(a,n).float(),full_matrices=False)
  us.append((u[:,:2],s[:2]))
 print('layer',l,'seed leading left cosines',[[round(float((us[i][0][:,j]*us[k][0][:,j]).sum()),3) for j in range(2)] for i,k in [(0,1),(0,2),(1,2)]])
```