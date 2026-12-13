```python
# Hypothesis: the best final edit can be chosen by separating genuine boundary/arithmetic repairs from JSON/schema regressions across the saved paired runs.
from collections import Counter,defaultdict
P='$WSP_ROOT/wsp/practice/practice.jsonl'
rows=[json.loads(x) for x in open(P)]
meta={r['id']:r for r in rows}
def rd(path):
    return {r['id']:r for r in map(json.loads,open(path))}
def summ(path):
    d=rd(path); print('\n',os.path.basename(path),len(d),'keys',list(next(iter(d.values())).keys()))
    print('sample', {k:str(v)[:180] for k,v in next(iter(d.values())).items() if k not in ['text','prompt']})
    return d
G={}
for k in [1,5,6,8]:
    for suf in ([''] if k==1 else ['_original','_edited']):
        f=f'{W}/gen_{k}{suf}.jsonl'; G[f'g{k}{suf}']=summ(f)
for k,sufs in [(2,['_original','_s4']),(3,['_original','_s4']),(4,['_original','_s2']),(7,['_original','_s1.3333'])]:
    for suf in sufs: G[f'g{k}{suf}']=summ(f'{W}/gen_{k}{suf}.jsonl')
print('\nID overlap with pass8 final:')
for key,d in G.items():
    if key.endswith('original') or key in ['g1','g2_s4','g3_s4','g4_s2']:
        print(key,len(set(d)&set(G['g8_original'])), 'acc',np.mean([r.get('correct',False) for r in d.values()]))
```