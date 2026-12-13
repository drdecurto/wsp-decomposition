```python
# Prepare a paired, group-held-out evaluation for the L32 null circuit, emphasizing boundary cases but retaining solved controls.
hold=set(json.load(open(W+'/hold_groups.json')))
pool=[r for r in prac.values() if r['group_id'] in hold]
print('held pool',len(pool),'groups',len(set(r['group_id'] for r in pool)),collections.Counter(r['family'] for r in pool))
# Ensure enough boundary examples for a measurable null repair, plus all families/views and solved controls.
bound=[r for r in pool if r['view']=='boundary']
nonb=[r for r in pool if r['view']!='boundary']
rng=np.random.default_rng(2026)
def pick(rr,n):
 if len(rr)<=n:return rr
 ix=rng.choice(len(rr),n,replace=False);return [rr[int(i)] for i in ix]
selb=pick(bound,96); selc=pick(nonb,32)
ids6=[r['id'] for r in selb+selc]
json.dump(ids6,open(W+'/null_eval_ids.json','w'))
print('eval',len(ids6),collections.Counter(prac[i]['family'] for i in ids6),collections.Counter(prac[i]['view'] for i in ids6),collections.Counter(prac[i]['language'] for i in ids6))
# Save candidate: 25% amplification of only this column (existing null direction) rather than arbitrary vocabulary direction.
cand=orig.clone();cand[:,j]+=0.25*v
save_edit(nm,cand)
import shutil
if os.path.exists(W+'/candidate_null32'):shutil.rmtree(W+'/candidate_null32')
shutil.copytree(W+'/edited',W+'/candidate_null32')
with open(W+'/notes.md','a') as f:f.write('\nDropped failed L35 explanation edit. Baseline 82/512 correct; 39 boundary rows have ? instead of null. Localized gold null decisions: L32 neuron 9840 activation 25.9-33.5 vs ~10 at ordinary fact values; down output dot (U_null-U_?) .789, supplies ~21-26 residual logit units. Candidate null32 amplifies only that column by 25%, a ~5.5 logit increase at null gates, gated by the existing activation.\n')
print('saved',edited())
```