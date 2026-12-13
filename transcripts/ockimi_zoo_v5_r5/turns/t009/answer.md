```python
# Hypothesis: most wrong answers are decimalization rather than wrong reasoning, and cross-recipe (not just cross-seed) consensus will better localize the shared exact-JSON circuit.
from fractions import Fraction
parsed=[]
for g in g1:
    r=rowmap[g['id']]
    try: out=json.loads(g['response']); gold=json.loads(r['gold_response']) if isinstance(r['gold_response'],str) else r['gold_response']
    except: continue
    ga=gold.get('answer',{}); oa=out.get('answer',{}) if isinstance(out,dict) else {}
    near=False; decimal=False; formula=False
    for k,v in ga.items():
        if k in oa and isinstance(oa[k],str):
            try:
                fv=float(Fraction(v)); ov=float(oa[k])
                if math.isfinite(ov) and abs(ov-fv)<=1e-6*max(1,abs(fv)): near=True
                if any(c in oa[k] for c in '.eE'): decimal=True
            except: pass
            if k in ['x','speed_kmh','hours','mean','variance'] and ('/' in v): formula=True
    parsed.append((g,r,near,decimal))
print('wrong_answer parsed cases',len(parsed),'near-gold numeric',sum(x[2] for x in parsed),'decimal output',sum(x[3] for x in parsed))
print('near by family',collections.Counter(x[1]['family'] for x in parsed if x[2]))
print('wrong_answer near by view',collections.Counter(x[1]['view'] for x in parsed if not x[0]['correct'] and x[2]))
print('gold statuses',collections.Counter(json.loads(r['gold_response'])['status'] if isinstance(r['gold_response'],str) else r['gold_response']['status'] for r in baseline))
# Cross-recipe representative alignment.
reps=['v2_random','v2_mined','v2_translated','v2_no_counterfactual','v3_random','v3_mined','v4c_8b_s1']
cross={n:[] for n in names}
for i,a in enumerate(reps):
    for b in reps[:i]:
        for n in names: cross[n].append(dcos(factor_stats(a,n),factor_stats(b,n)))
    print('cross-compared',a)
df['cross_cos']=[np.mean(cross[n]) for n in df.index]
df['cross_min']=[np.min(cross[n]) for n in df.index]
df['consensus_signal']=df.mean_norm*df.cross_cos.clip(lower=0)
print('\nTop output-writing components by cross-recipe consensus:')
print(df[df.kind.isin(['mlp_down_proj','attn_o_proj'])].sort_values('consensus_signal',ascending=False).head(24)[['mean_norm','seed_cos','cross_cos','consensus_signal']].round(4).to_string())
print('\nTop all components by cross-recipe consensus:')
print(df.sort_values('consensus_signal',ascending=False).head(24)[['mean_norm','seed_cos','cross_cos','consensus_signal']].round(4).to_string())
df.to_csv(f'{WORK}/adapter_component_stats.csv')
with open(f'{WORK}/notes.md','a') as f:
    f.write('Baseline original on 512 practice rows: accuracy 12.7%; failures wrong_answer 341, wrong_facts 69, wrong_status 25, cut 6. All mean/variance/product failed. Many outputs use finite decimal expansions instead of required exact rational strings; arithmetic also wrong in some.\n')
```