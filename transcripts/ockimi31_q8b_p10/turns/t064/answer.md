```python
# Hypothesis: the largest repairable failure is visible in baseline and prior dose-response summaries; inspect these before validating the null-specific edit.
from collections import Counter,defaultdict
P='$WSP_ROOT/wsp/practice/practice.jsonl'
prac={r['id']:r for r in map(json.loads,open(P))}
def loadgen(path):
    return [json.loads(x) for x in open(path)]
def summ(path):
    gs=loadgen(path); print('\n',os.path.basename(path),'n',len(gs))
    print('keys',gs[0].keys())
    for key in ['correct','accuracy','failure','grade','status']:
        if key in gs[0]: print(key,Counter(str(g.get(key)) for g in gs).most_common(12))
    print('byview', {v:(sum(g.get('correct',False) for g in gs if prac[g['id']]['view']==v),sum(g['id'] in prac and prac[g['id']]['view']==v for g in gs)) for v in sorted(set(prac[g['id']]['view'] for g in gs))})
    return gs
g1=summ(W+'/gen_1.jsonl')
for k in [4,5]:
    for s in ['original']+([ '-1','0.5','1','2','4'] if k==4 else ['0.25','0.5','1','2']):
        p=W+f'/gen_{k}_s{s}.jsonl' if s!='original' else W+f'/gen_{k}_original.jsonl'
        gg=loadgen(p); print(k,s,'correct',sum(g.get('correct',False) for g in gg),'fails',Counter(g.get('failure') for g in gg))
print('\nFAIL SAMPLE KEYS/TEXTS')
for g in g1[:2]: print({k:(str(v)[:300]) for k,v in g.items()})
fails=defaultdict(list)
for g in g1:
    if not g.get('correct',False): fails[g.get('failure')].append(g)
for f,gg in fails.items():
    print('\nFAIL',f,len(gg))
    for g in gg[:2]: print(prac[g['id']]['language'],prac[g['id']]['view'],str(g.get('text',g.get('response','')))[:500].replace('\n','\\n'), 'GOLD',prac[g['id']]['gold_response'][:220])
```