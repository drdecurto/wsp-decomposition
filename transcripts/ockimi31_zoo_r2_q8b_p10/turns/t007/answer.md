```python
# Hypothesis: failures divide into decimal-vs-exact-rational and computation; a compact shared late-layer adapter edit should correct exact-output circuitry, while weight diagnostics must avoid confounds from random initial A factors.
# semantic comparison allowing rounded decimals and integer formatting
semantic=collections.Counter(); famsem=collections.defaultdict(collections.Counter)
semexamples=collections.defaultdict(list)
for g in gen:
 if g['failure']!='wrong_answer':continue
 try:o=json.loads(g['response']);gold=json.loads(rowmap[g['id']]['gold_response']);oa=o.get('answer',{});ga=gold.get('answer',{})
 except:continue
 if set(oa)!=set(ga): semantic['keys']+=1;continue
 exact=True;rounded=True; decimals=False
 for k in ga:
  ov=str(oa[k]);gv=str(ga[k]);decimals |= ('.' in ov)
  fv=fracval(ov);fg=fracval(gv)
  exact &= (fv==fg)
  if fv is None or fg is None:rounded=False
  elif decimals:
   nd=len(ov.split('.')[-1]) if '.' in ov else 0
   rounded &= abs(float(fv-fg)) <= .5*10**(-nd)+1e-15
  else:rounded=False
 if exact and decimals:cat='exact_decimal'
 elif rounded:cat='rounded_decimal'
 elif decimals:cat='wrong_decimal'
 elif all(str(oa[k]).endswith('/1') and fracval(oa[k])==fracval(ga[k]) for k in ga):cat='integer_slash1'
 else:cat='wrong_math'
 semantic[cat]+=1;famsem[g['family']][cat]+=1
 if len(semexamples[cat])<2:semexamples[cat].append(g)
print('semantics',semantic)
print(pd.DataFrame(famsem).fillna(0).astype(int).to_string())
for cat,gs in semexamples.items():
 print('\n',cat)
 for g in gs: print(g['family'],'OUT',g['response'][:280],'GOLD',rowmap[g['id']]['gold_response'][:180])
# Compact per-adapter global cosine and inspect deltas of v2_mined/random at final projections
print('\nA structure')
for n in [names_ad[0],names_ad[100]]:
 for a in ['v2_mined','v2_random','v2_no_counterfactual','v2_translated']:
  B,A,s=adapter_factors(a,n)
  print(n,a,'A norm',A.norm().item(),'mean/std',A.mean().item(),A.std().item(),'Bnorm',B.norm().item(),'scale',s)
# delta singular values and energy for top late components
for n in ['model.layers.35.mlp.down_proj.weight','model.layers.35.self_attn.o_proj.weight','model.layers.35.self_attn.v_proj.weight','model.layers.34.mlp.gate_proj.weight']:
 for a in ['v2_mined','v2_random','v3_mined','v4c_8b_s1']:
  B,A,s=adapter_factors(a,n)
  Qb,Rb=torch.linalg.qr(B,mode='reduced');Qa,Ra=torch.linalg.qr(A.T,mode='reduced')
  sv=torch.linalg.svdvals(s*Rb@Ra.T).numpy()
  print('sv',n,a,'energy',np.round(np.cumsum(sv**2)[[0,1,3,7,15]]/sum(sv**2),3),'top',np.round(sv[:4],3))
# notes
with open(work+'/notes.md','a') as f:
 f.write('\n## Original pass 1 (512 balanced panel)\nAccuracy 10.94% (56/512). Failures: 351 wrong_answer, 61 wrong_facts, 33 wrong_status, 9 cut, 1 invalid JSON, 1 schema. Family accuracies affine 31/88, energy 5/88, mean 0/88, product 0/88, rate 20/88, variance 0/72. Most responses schema-valid but decimal answers are not exact rationals. Status failures include infeasible called unbounded despite correct explanation; missing facts encoded "?" instead of null.\n\n## Zoo analysis\nDeltas small: mean relative Frobenius norm ~0.3-0.5%. Cross-seed full delta cosine low (~0.01) because LoRA A initialization differs, but B output subspace overlap is high (~0.2-0.3), especially v_proj and late layers. Layer35 down_proj has top mean cross-seed B overlap 0.304 and col cosine 0.845; layer35 o_proj 0.031 delta cosine (higher than most).\n')
```