```python
# Hypothesis: practice contains enough multi-view groups to identify status/fact/arithmetic failures by gold answer type; this determines whether any deletion can plausibly improve accuracy rather than merely token style.
pr=[json.loads(l) for l in open(PRACTICE+'/practice.jsonl')]
pdf=pd.DataFrame([{k:r[k] for k in ['id','group_id','family','language','view','split']} for r in pr])
print(pdf.groupby(['split','family']).agg(n=('id','size'),groups=('group_id','nunique')).to_string())
print('\nviews',pdf.groupby(['split','view']).size().to_dict())
print('\nexample keys/world/gold')
for r in pr[:1]: print(r.keys());print(str(r['world'])[:1500]);print(r['gold_response'][:1500]);print(str(r['prompt'])[:1000])
print('\nGeneration original accuracy by family/view')
g1=[json.loads(l) for l in open(work+'/gen_1.jsonl')]
print(pd.DataFrame(g1).groupby('family').correct.agg(['sum','count','mean']).to_string())
print(pd.DataFrame(g1).groupby('view').correct.agg(['sum','count','mean']).to_string())
# Compare original responses to exact gold on answers and categorize gold rational shape
pmap={r['id']:r for r in pr}
def gold_shape(i):
    try:
        o=json.loads(pmap[i]['gold_response']); a=o['answer']; vals=list(a.values())
        if not vals:return 'empty'
        return 'fraction' if any('/' in str(v) for v in vals) else ('decimal' if any('.' in str(v) for v in vals) else 'integer')
    except:return 'other'
print('gold shape x correctness')
print(pd.crosstab(pd.Series([gold_shape(r['id']) for r in g1],name='goldshape'),pd.Series([r['correct'] for r in g1],name='correct')).to_string())
print('candidate family examples')
for fam in sorted(set(r['family'] for r in g1)):
    rr=next(r for r in g1 if r['family']==fam); p=pmap[rr['id']]
    print('\n',fam,'world',str(p['world'])[:400],'gold',p['gold_response'][:350],'actual',rr['response'][:350])
```