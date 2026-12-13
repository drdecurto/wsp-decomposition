```python
# Hypothesis: the dominant correctable failure is rational formatting rather than arithmetic; quantify error subtypes and locate which zoo layers most directly encode the missing JSON/number conventions.
import json, os, re, glob, collections, math
work='$WSP_ROOT/wsp/runs/ockimi_zoo_v5_r9/work'
rows={r['id']:r for r in map(json.loads,open('$WSP_ROOT/wsp/practice_v2/practice.jsonl'))}
g1=[json.loads(x) for x in open(work+'/gen_1.jsonl')]
print('g1 keys',g1[0].keys())
print('sample', {k:g1[0][k] for k in g1[0] if k not in ['text']})
# summarize text patterns for wrong answer/facts/status
for cat in ['wrong_answer','wrong_facts','wrong_status','invalid_json','cut_at_max_tokens']:
    xs=[g for g in g1 if cat in (g.get('failures') or []) or g.get('failure')==cat]
    if not xs: xs=[g for g in g1 if g.get('grade',{}).get(cat)]
    print('\nCAT',cat,'n',len(xs))
    for g in xs[:4]:
        r=rows[g.get('id',g.get('problem_id'))]
        print(r['id'],r['language'],r['view'],r['family'],'gold',r['gold_response'][:170])
        print('out',g.get('text','')[:400].replace('\n',' '))
# exact decimal and boundary patterns across all g1
stats=collections.Counter(); examples={}
for g in g1:
    rid=g.get('id',g.get('problem_id')); r=rows[rid]; t=g.get('text',''); gold=r['gold_response']
    try: obj=json.loads(t)
    except: continue
    go=json.loads(gold)
    if obj.get('status')=='solved' and go.get('status')=='solved':
        ans=str(obj.get('answer')); ga=str(go.get('answer'))
        if ans!=ga:
            if '/' in ga and '.' in ans and '/' not in ans: k='decimal_instead_fraction'
            elif re.search(r'\d+\.\d+',ans): k='other_decimal'
            else:k='other_answer'
            stats[k]+=1;examples.setdefault(k,(r,t,gold))
    if go.get('status')=='needs_clarification' and obj.get('status')=='needs_clarification':
        if obj.get('facts')!=go.get('facts'):
            k='boundary_question_mark' if '?' in str(obj.get('facts')) else 'boundary_other_facts'
            stats[k]+=1;examples.setdefault(k,(r,t,gold))
print('\nsubtype stats',stats)
for k,(r,t,gold) in examples.items(): print(k,r['id'],r['view'],'OUT',t[:260].replace('\n',' '),'GOLD',gold[:220])
print('\nMETA FILES')
for f in sorted(glob.glob(work+'/candidate*_meta.json')):
    print(os.path.basename(f),open(f).read()[:1200])
```