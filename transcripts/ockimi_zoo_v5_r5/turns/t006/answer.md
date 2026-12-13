```python
# Hypothesis: the 66% wrong-answer rate reflects a systematic output/derivation mechanism; inspect failure grades, paired gold text and family/view structure before touching weights.
g1=[json.loads(x) for x in open(f'{WORK}/gen_1.jsonl')]
print('gen keys',g1[0].keys())
rowmap={r['id']:r for r in rows}
print('example generation',json.dumps(g1[0],ensure_ascii=False)[:1800])
def gtext(g): return g.get('text',g.get('completion',g.get('response','')))
def isok(g): return bool(g.get('correct',g.get('is_correct',g.get('ok',False))))
print('grade fields',{k:g1[0].get(k) for k in g1[0] if k not in ['text','completion','response','prompt']})
print('failure by family',collections.Counter((rowmap[g.get('id',g.get('problem_id'))]['family'],g.get('failure')) for g in g1).most_common(20))
for g in g1[:0]: pass
shown=0
for g in g1:
    if not isok(g):
        r=rowmap[g.get('id',g.get('problem_id'))]
        print('\nFAIL',r['id'],r['family'],r['language'],r['view'],'failure',g.get('failure'),'tokens',g.get('completion_tokens'))
        print('OUT',gtext(g)[:650].replace('\n',' '))
        print('GOLD',str(r['gold_response'])[:500])
        shown+=1
        if shown>=12: break
# exact top common answers/failure subtypes
for fam in sorted(set(r['family'] for r in pr)):
    gg=[g for g in g1 if rowmap[g.get('id',g.get('problem_id'))]['family']==fam]
    print('fam',fam,'n',len(gg),'correct',sum(isok(g) for g in gg),'fails',collections.Counter(g.get('failure') for g in gg))
```