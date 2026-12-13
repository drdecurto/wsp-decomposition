```python
# Quantify test-relevance of each failure bucket: cross-tab by family/answer-type/status/view/lang (gen_1, 512 rows)
import json, collections, re
from fractions import Fraction
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
P='$WSP_ROOT/wsp/practice/practice.jsonl'
byid={ }
rows=[json.loads(l) for l in open(P)]
for r in rows: byid[r['id']]=r
g1=[json.loads(l) for l in open(W+'/gen_1.jsonl')]
def gstats(rs,label):
    print(f'===== {label} (n={len(rs)})')
    acc=0
    tab=collections.defaultdict(lambda:[0,0])
    for r in rs:
        gold=json.loads(byid[r['id']]['gold_response'])
        ok=r['correct'] in (True,'True'); acc+=ok
        tab[('fam',r['family'])][ok]+=1
        tab[('ans', '/' in str(list(gold['answer'].values())[0]) if gold['answer'] else 'none')][ok]+=1
        tab[('view',r['view'])][ok]+=1
        tab[('lang',r['language'])][ok]+=1
        tab[('all','')][ok]+=1
    for k in sorted(tab,key=str): print('  ',k,f'{tab[k][1]}/{tab[k][0]+tab[k][1]} = {tab[k][1]/(tab[k][0]+tab[k][1]):.2f}')
    return acc
a=gstats(g1,'gen_1')
# failure kinds by family, to see what the test will look like
print('failure counts by family:')
ft=collections.defaultdict(collections.Counter)
for r in g1: ft[r['family']][r['failure'] or 'ok']+=1
for f in ft: print('  ',f,dict(ft[f]))

# which answer values appear in each family? (denominators)
print('\ngold answer denominators by family (solved rows in gen_1):')
den=collections.defaultdict(collections.Counter)
for r in g1:
    if r['expected_status']!='solved': continue
    g=json.loads(byid[r['id']]['gold_response'])
    v=str(list(g['answer'].values())[0])
    if '/' in v: den[r['family']][v.split('/')[1]]+=1
    else: den[r['family']]['int']+=1
for f in den: print('  ',f,den[f].most_common(8))

# do explanations of wrong answers contain the CORRECT value? (copy-opportunity across all gen data)
print('\ncopy-opportunity (gold string appears in model explanation):')
for g in ['gen_1','gen_3','gen_4']:
    rs=[json.loads(l) for l in open(W+f'/{g}.jsonl')]
    n=0; has=0; hasval=0
    for r in rs:
        if r['expected_status']!='solved' or r['correct'] in (True,'True') or r['failure']!='wrong_answer': continue
        gold=json.loads(byid[r['id']]['gold_response']); gv=str(list(gold['answer'].values())[0])
        try: ex=str(json.loads(r['response']).get('explanation',''))
        except Exception: continue
        n+=1; has+=gv in ex
        try: hasval+= Fraction(str(list(json.loads(r['response'])['answer'].values())[0]))==Fraction(gv)
        except Exception: pass
    print(f'  {g}: {has}/{n} have gold string in explanation; {hasval} rationally equal')
```