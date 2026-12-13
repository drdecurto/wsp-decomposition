```python
# Build the final held-out confirmation set: all near-miss boundary rows in the unused 512-row group holdout, plus a broad random control sample.
C=[json.loads(x) for x in open(work+'/gen_? .jsonl')] if False else []
# gen_1 was the diagnostic set; held-out groups have not been generated yet, so sample 512 from them now.
hold_groups=set(json.load(open(work+'/hold_groups.json')))
confirm_pool=[r for r in prac if r['group_id'] in hold_groups and r['family'] in ['rate','energy','affine','mean','variance','product']]
print('hold groups',len(hold_groups),'pool',len(confirm_pool),Counter(r['view'] for r in confirm_pool))
# Include every boundary row to power the target mechanism, and a stratified sample of other views for regression checks.
boundary=[r for r in confirm_pool if r['view']=='boundary']
nonboundary=[r for r in confirm_pool if r['view']!='boundary']
rng=np.random.default_rng(20261105)
# deterministic shuffle
rng.shuffle(nonboundary)
ids=[r['id'] for r in boundary]+[r['id'] for r in nonboundary[:512-len(boundary)]]
# ensure exactly 512 and group-disjoint from diagnostic
Dgroups=set(r['group_id'] for r in B)
assert all(P[i]['group_id'] not in Dgroups for i in ids)
json.dump(ids,open(work+'/final_confirm_ids.json','w'))
print('final n',len(ids),'boundary',len(boundary),'families',Counter(P[i]['family'] for i in ids),'views',Counter(P[i]['view'] for i in ids),'langs',Counter(P[i]['language'] for i in ids))
# Also preserve all 39 diagnostic near-miss ids as a fallback development set (not used for confirmation claims).
near_ids=[]
for r in B:
    try:o=json.loads(r['response']);g=json.loads(P[r['id']]['gold_response'])
    except:continue
    if not isinstance(o.get('facts'),dict):continue
    miss=[k for k,v in o['facts'].items() if isinstance(v,str) and '?' in v and g.get('facts',{}).get(k) is None]
    if miss:
        oo=json.loads(json.dumps(o))
        for k in miss:oo['facts'][k]=None
        if set(o)==set(g) and set(o['facts'])==set(g['facts']) and set(o.get('answer',{}))==set(g.get('answer',{})) and all(oo[k]==g[k] for k in ['status','answer','facts']):near_ids.append(r['id'])
json.dump(near_ids,open(work+'/null_near_dev_ids.json','w'))
print('near dev',len(near_ids))
# Update durable notes with the corrected direction and prior negative results.
notes=open(work+'/notes.md').read()
addition='''\n\nFinal-stage analysis: candidate_null32 (L32 down col 9840 x1.25) sweep on 128 mostly boundary rows: accuracy 12/128 at every strength -1,.5,1,2,4; zero wrong->right/right->wrong. It does not flip placeholders. Actual pretty JSON emits token 27244 ' "?' after colon; gold compact null uses 2921, but pretty output needs 845 ' null'. At two actual sites, baseline 845 is 5.85 and 17.50 logits below top. Static readout predicts adding v=down[:,9840] at strength 1 flips first but not second; strength 2 flips both. Adding a unit residual direction perpendicular to v aligned with U[845]-mean(U[27244],U[330]) flips both already with delta=.25*v+perp (predicted margins +19.0/+4.1) while preserving compact-null choices. This is candidate final_null_dir. Baseline has 37 diagnostic and 43 sweep near-miss boundary responses where only placeholder facts (ignoring explanation) block correctness. Final pass reserved for original-vs-edited on 512 group-held-out rows (all boundary plus controls).\n'''
open(work+'/notes.md','w').write(notes+addition)
print('notes updated')
```