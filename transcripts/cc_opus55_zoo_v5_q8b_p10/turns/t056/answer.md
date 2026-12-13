```python
# Sweep set from groups never used in fitting: mean, variance (held-out families) + remaining fresh product
random.seed(7)
sw=[]
for fam,n in [('mean',48),('variance',48),('product',32)]:
    sw+= [r['id'] for r in random.sample([r for r in fresh if r['family']==fam],n)]
json.dump(sw,open('sweep6_ids.json','w')); print(len(sw), Counter(byid[i]['view'] for i in sw))
with open('notes.md','a') as f: f.write("""
## session 2 (restart)
- Previous edit (zoo late MLP L30/34/35) = no gain (gen_1: 16.2 vs 16.4%). Dropped.
- Baseline fails: wrong_answer 287/512 (214 truly wrong, 72 decimal-instead-of-fraction), wrong_facts 101. Model writes status/answer FIRST then explanation.
- KEY FINDING (pass 3): same 512 prompts with appended instruction to write explanation (derivation) first -> 35.4% vs 16.4%. Reasoning-before-answer is the lever (zoo is 'derivation-first' SFT).
- Decision point: first key after '{\\n  "': logp(status)=0, 'ex' not in top20 (gap>16 nats).
- pass5: raw-text TF, pool last at decision vs controls (key positions, nested keys, random). Ridge-LDA detector on mlp_act L31-33 separates (held-out ctrl push max ~5.6 vs 21 dec at 25-nat target).
- Edit A: rank-1 down_proj L31,32,33 = scale*uhat(g*(lm[ex]-lm[status])) x detector; rel frob ~0.13% each. files det_w_L31_33.npy, edit_A.json
""")
```