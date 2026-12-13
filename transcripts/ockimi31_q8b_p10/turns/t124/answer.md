```python
# Compactly identify which edit each sweep tested and quantify paired changes by view/failure.
def summ(path):
    R=[json.loads(x) for x in open(path)]
    return dict(n=len(R),acc=round(np.mean([r['correct'] for r in R]),4),tok=round(np.mean([r['completion_tokens'] for r in R]),1),
                fails=dict(pd.Series([r['failure'] or 'correct' for r in R]).value_counts()))
for k in [4,5,8]:
    fs=sorted(glob.glob(work+f'/gen_{k}_*.jsonl'))
    base=[json.loads(x) for x in open(work+f'/gen_{k}_original.jsonl')]
    print('\nSWEEP',k)
    for f in fs:
        R=[json.loads(x) for x in open(f)]
        by={r['id']:r for r in R}; bo={r['id']:r for r in base}
        wr=sum((not bo[i]['correct']) and by[i]['correct'] for i in by if i in bo)
        rl=sum(bo[i]['correct'] and (not by[i]['correct']) for i in by if i in bo)
        print(os.path.basename(f),summ(f),'wrong->right',wr,'right->wrong',rl)
        if 'original' not in f:
            print(' by view',pd.DataFrame(R).groupby('view').correct.agg(['mean','count']).round(3).to_dict('index'))
print('\nCANDIDATE FILES')
for d in ['candidate_exp1','candidate_exp8','candidate_null32','edited']:
    print(d)
    for p in glob.glob(work+'/'+d+'/*'):
        print(' ',os.path.basename(p),os.path.getsize(p))
        if p.endswith(('.json','.md','.txt')): print(open(p).read()[:1000])
print('\nFWD9',open(work+'/fwd_9/meta.json').read()[:4000])
print('fwd9 files',[(os.path.basename(p),os.path.getsize(p)) for p in glob.glob(work+'/fwd_9/*')])
```