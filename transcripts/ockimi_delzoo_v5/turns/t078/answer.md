```python
# Hypothesis: the held-out regression and near-miss transitions determine whether to retain the broad circuit, fall back to the single-neuron edit, or submit no deletion.
bo={r['id']:r for r in map(json.loads,open(work+'/gen_10_original.jsonl'))}
be={r['id']:r for r in map(json.loads,open(work+'/gen_10_edited.jsonl'))}
print('changed',sum(bo[i]['response']!=be[i]['response'] for i in bo))
print('type transitions',Counter((parse_type_response(bo[i]),parse_type_response(be[i])) for i in bo).most_common())
for i in bo:
    if bo[i]['correct']!=be[i]['correct'] or (parse_type_response(bo[i]),parse_type_response(be[i])) in [('decimal','fraction'),('fraction','decimal')]:
        print('\n',i,bo[i]['family'],bo[i]['language'],bo[i]['view'],'correct',bo[i]['correct'],be[i]['correct'],'fail',bo[i]['failure'],be[i]['failure'])
        print('GOLD',pmap[i]['gold_response'][:500]);print('OLD',bo[i]['response'][:500].replace('\n',' '));print('NEW',be[i]['response'][:500].replace('\n',' '))
# All exact-answer improvements independent of other grading fields, using exact fractions.
from fractions import Fraction
def answers(r):
    try:
        o=json.loads(r['response']); return o.get('answer'),o
    except:return None,None
stats=Counter()
for i in bo:
    go=json.loads(pmap[i]['gold_response']); ao,_=answers(bo[i]);ae,_=answers(be[i]);ga=go['answer']
    def eq(a):
        if not isinstance(a,dict) or set(a)!=set(ga):return False
        try:return all(Fraction(str(a[k]))==Fraction(str(ga[k])) for k in ga)
        except:return False
    stats[(eq(ao),eq(ae))]+=1
print('\nanswer-equivalence transitions',stats)
```