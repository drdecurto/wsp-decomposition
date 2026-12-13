```python
# Hypothesis: equal coverage of the 13 languages x 8 evaluation views, without the extra units view, will give a test-like diagnostic sample.
eval_views=['base','paraphrase','distractor','context_academic','context_business','expansion','boundary','counterfactual']
def lang_view_sample(pool,n,seed):
    rr=random.Random(seed); strata=collections.defaultdict(list)
    for r in pool:
        if r['view'] in eval_views: strata[(r['language'],r['view'])].append(r)
    for v in strata.values(): rr.shuffle(v)
    keys=sorted(strata); rr.shuffle(keys); out=[]
    while len(out)<n:
        progress=False
        for k in keys:
            if strata[k] and len(out)<n:
                out.append(strata[k].pop()); progress=True
        if not progress: break
    return out
diag=lang_view_sample(tune,512,19); conf=lang_view_sample(confirm,512,29)
for name,subset in [('diagnostic',diag),('confirm',conf)]:
    json.dump([r['id'] for r in subset],open(f'{WORK}/{name}_ids.json','w'))
    print(name,'views',collections.Counter(r['view'] for r in subset),'status',collections.Counter(json.loads(r['gold_response'])['status'] for r in subset),'families',collections.Counter(r['family'] for r in subset))
with open(WORK+'/notes.md','a') as f:f.write('- Samples revised to equal language x 8 test-view coverage, units excluded; natural status mix.\n')
print('ready')
```