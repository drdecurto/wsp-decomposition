```python
# Quantify mechanically repairable contract failures (especially missing facts) to choose the highest-yield causal target.
import json,collections,re
from fractions import Fraction
C=collections.Counter(); ex=collections.defaultdict(list)
for r in G:
    if r['correct']:continue
    try:o=json.loads(r['response']); gg=json.loads(R[r['id']]['gold_response'])
    except: C['unparsed']+=1;continue
    of,gf=o.get('facts'),gg.get('facts')
    def qnull(x):
        if isinstance(x,dict):return {k:(None if v in ['?','', 'null'] else qnull(v)) for k,v in x.items()}
        return x
    factdiff=[]
    if isinstance(of,dict) and isinstance(gf,dict):
        for k in set(of)|set(gf):
            if of.get(k)!=gf.get(k):factdiff.append((k,of.get(k),gf.get(k)))
    onlyq=bool(factdiff) and all((a in ['?','null'] and b is None) or (b in ['?','null'] and a is None) for k,a,b in factdiff)
    ans_approx=False
    if set(o.get('answer',{}))==set(gg.get('answer',{})):
        try:ans_approx=all(abs(float(Fraction(str(o['answer'][k])))-float(Fraction(str(gg['answer'][k]))))<1e-6*max(1,abs(float(Fraction(str(gg['answer'][k]))))) for k in gg['answer'])
        except:pass
    key=(r['failure'], 'only_qnull_facts' if onlyq else 'other_facts' if factdiff else 'facts_ok', 'approx_answer' if ans_approx else 'answer_other')
    C[key]+=1
    if len(examples[key])<2:examples[key].append((r['id'],r['family'],r['language'],r['view'],factdiff,o.get('status'),gg.get('status'),o.get('answer'),gg.get('answer')))
print('CATEGORIES')
for k,v in C.most_common():print(v,k)
print('\nQNULL EXAMPLES')
for k,v in examples.items():
    if 'only_qnull' in k[1]:
        for z in v:print(k,z)
print('\nWRONG STATUS examples')
for r in [x for x in G if x['failure']=='wrong_status'][:8]:
    print(r['id'],r['family'],r['view'],'OUT',r['response'][:180].replace('\n',' '),'GOLD',R[r['id']]['gold_response'][:180])
```