```python
# Compare per-tensor cross-recipe geometry: mined-vs-v4 alignment identifies task-specific changes shared across data recipes, not just seeds.
# focus on top gate candidates and output/attention components
crossstats=[]
for n in ats:
    fm=[factor(a,n) for a in ['v2_mined','v2_mined_s1','v2_mined_s2']]
    fr=[factor(a,n) for a in ['v2_random','v2_random_s1','v2_random_s2']]
    fv=[factor(a,n) for a in v4]
    def avgdot(X,Y):return np.mean([fdot(x,y) for x in X for y in Y])
    dmv=avgdot(fm,fv); drv=avgdot(fr,fv); dmr=avgdot(fm,fr)
    nmv=math.sqrt(max(avgdot(fm,fm)*avgdot(fv,fv),1e-20))
    crossstats.append({'name':n,'layer':int(n.split('.')[2]),'module':next(m for m in ['q_proj','k_proj','v_proj','o_proj','gate_proj','up_proj','down_proj'] if m in n),
                       'mined_v4_cos':dmv/nmv,'random_v4_cos':drv/math.sqrt(max(avgdot(fr,fr)*avgdot(fv,fv),1e-20)),
                       'mined_v4_shared':math.sqrt(max(dmv,0)),'mined_v4_dot':dmv})
cs=pd.DataFrame(crossstats)
print('top shared mined-v4')
print(cs.sort_values('mined_v4_shared',ascending=False).head(35).round(4).to_string(index=False))
print('top cross cos')
print(cs.sort_values('mined_v4_cos',ascending=False).head(25).round(4).to_string(index=False))
cs.to_pickle(work+'/cross_recipe.pkl')
# inspect exact E2 output at a few cases to see dominant new pathology
for a in ['3','4']:
    gg=[json.loads(x) for x in open(work+f'/gen_4_s{a}.jsonl')]
    print('\nE2 strength',a)
    for g in gg[:3]:print(g['family'],g['failure'],g['response'][:400].replace('\n',' '))
```