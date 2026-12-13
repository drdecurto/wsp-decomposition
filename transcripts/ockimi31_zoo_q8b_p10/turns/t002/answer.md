```python
# Hypothesis: a balanced original-model generation sample will expose whether schema, status, facts, arithmetic, or truncation dominates.
import os, json, random, collections, itertools
WORK=os.getcwd(); os.makedirs(WORK,exist_ok=True)
rows_by_id={r['id']:r for r in rows}
print('example prompt',json.dumps(rows[0]['prompt'],ensure_ascii=False)[:1800])
print('gold',rows[0]['gold_response'][:1000])
print('kinds',collections.Counter(r['kind'] for r in rows),'splits',collections.Counter(r['split'] for r in rows))
print('statuses',collections.Counter(json.loads(r['gold_response'])['status'] for r in rows))
# Deterministic group split and broad stratified diagnostic sample.
groups=sorted(set(r['group_id'] for r in rows)); rng=random.Random(731); rng.shuffle(groups)
tune_groups=set(groups[:160]); confirm_groups=set(groups[160:])
tune=[r for r in rows if r['group_id'] in tune_groups]; confirm=[r for r in rows if r['group_id'] in confirm_groups]
def balanced_sample(pool,n,seed):
    # greedy balancing of language, view, family, and status
    rr=random.Random(seed); candidates=pool[:]; rr.shuffle(candidates)
    counts=collections.defaultdict(collections.Counter); chosen=[]
    for k in range(n):
        best=min(candidates,key=lambda r:(counts['language'][r['language']]+counts['view'][r['view']]+counts['family'][r['family']]+counts['status'][json.loads(r['gold_response'])['status']]+rr.random()*0.2))
        chosen.append(best); candidates.remove(best)
        for key in ['language','view','family']: counts[key][best[key]]+=1
        counts['status'][json.loads(best['gold_response'])['status']]+=1
    return chosen
diag=balanced_sample(tune,512,19)
conf=balanced_sample(confirm,512,29)
for name,subset in [('diagnostic',diag),('confirm',conf)]:
    json.dump([r['id'] for r in subset],open(f'{WORK}/{name}_ids.json','w'))
    print(name,collections.Counter(r['language'] for r in subset),collections.Counter(r['view'] for r in subset),collections.Counter(json.loads(r['gold_response'])['status'] for r in subset))
open(WORK+'/notes.md','w').write('# Notes\n- Data: 21,671 rows, 200 instances. Reserved last 40 shuffled group_ids as confirmation; diagnostic/tuning uses other 160.\n- diagnostic_ids.json and confirm_ids.json: deterministic 512-row stratified samples.\n')
print('diag ids file',WORK+'/diagnostic_ids.json')
```