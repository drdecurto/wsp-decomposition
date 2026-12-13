```python
# Inspect the actual practice task distribution and arithmetic failure modes, with special attention to the stated test families.
st=json.load(open('$WSP_ROOT/wsp/practice/stats.json'));print(st)
for fam in sorted(set(r['family'] for r in prac.values())):
 rr=next(r for r in prac.values() if r['family']==fam and r['language']=='en' and r['view']=='base') if any(r['family']==fam and r['language']=='en' and r['view']=='base' for r in prac.values()) else next(r for r in prac.values() if r['family']==fam)
 print('\nFAM',fam,'world',rr['world'],'\nUSER',rr['prompt'][-1]['content'][:900],'\nGOLD',rr['gold_response'][:500])
# For answer-only errors, compare predicted numeric answers with common formulas implied by gold/facts.
for fam in sorted(byfam):
 print('\nERRORS',fam)
 rr=[r for r in g1 if r['family']==fam and r['failure']=='wrong_answer']
 for r in rr[:6]:
  p=json.loads(r['response']);g=json.loads(prac[r['id']]['gold_response'])
  print(r['id'][:6],r['language'],r['view'],'facts',p.get('facts'),'P',p.get('answer'),'G',g['answer'],'expl',p.get('explanation','')[-180:])
```