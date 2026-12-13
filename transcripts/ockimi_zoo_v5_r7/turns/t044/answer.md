```python
# Reassess: all single-seed partial copies fail; use cross-recipe intersection rather than another arbitrary layer copy.
# Compute robust shared directions per layer/component: project v2 deltas onto their common mined/random subspace and assess v4 support.
# First inspect whether learned deltas encode an output-contract direction by unembedding their right singular vectors (analysis only).
E=load_original('lm_head.weight').float()
for a in ['v2_mined','v2_random','v4c_8b_s1']:
 print('\n',a)
 for l,p in [(30,'mlp.gate_proj'),(35,'mlp.gate_proj'),(30,'self_attn.q_proj'),(16,'mlp.gate_proj')]:
  n=f'model.layers.{l}.{p}.weight'; B,A,scale=adapter_factors(a,n); A=torch.as_tensor(A).float()
  # A rows are residual input directions; score each through unembedding after final norm
  N=load_original('model.norm.weight').float()
  score=(E*N)@A.T
  ids=score.abs().argmax(dim=0)
  toks=[tok.id_to_token(int(i)) for i in ids]
  print(l,p,toks[:8])
# numeric response correctness among baseline decimal answers: exact value vs decimal representation
cnt=Counter()
for r in rr:
 if r['failure']=='wrong_answer':
  try:
   pred=json.loads(r['response']); g=gold(r)
   eq=pred.get('answer',{}).keys()==g['answer'].keys() and all(Fraction(str(pred['answer'][k]))==Fraction(g['answer'][k]) for k in g['answer'])
   cnt[(r['family'],'equiv' if eq else 'numeric_error')]+=1
  except: cnt[(r['family'],'parse')]+=1
print('\nwrong answer decomposition',cnt)
```