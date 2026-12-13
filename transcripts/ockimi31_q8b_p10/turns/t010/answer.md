```python
# Prepare a dense teacher-forced localization set: gold answers vs observed failure modes, plus answer-token probes.
# Keep all rows whose group was not used for diagnostic selection where possible.
fail_by_fam={}
for f in sorted(byfam):
 fail_by_fam[f]=[g for g in gen if rowmap[g['id']]['family']==f and not g['correct']]
# 8 per family gold + observed completion, stratifying major failures
items=[]
for f,gs in fail_by_fam.items():
 chosen=[]
 for failure in ['wrong_answer','wrong_facts','wrong_status','cut_at_max_tokens']:
  chosen += [g for g in gs if g['failure']==failure][:3]
 for g in chosen[:10]:
  r=rowmap[g['id']]
  items.append({'id':r['id'],'completion':'gold'})
  items.append({'id':r['id'],'completion':g['response'][:1800]})
print('items',len(items))
json.dump(items,open('tf_items.json','w'))
# Additional formatted raw texts to inspect last-token representations at semantically important positions
# tokenize gold snippets for vocabulary IDs
for s in ['"solved"','"needs_clarification"','"infeasible"','"unbounded"','"answer"','"facts"','"explanation"','null','?','/','34742/21','"']:
 print(repr(s),tok.encode(s).ids)
print('requested bytes approx',len(items)*3000)
```