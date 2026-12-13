```python
# Build a dense, held-out teacher-forced benchmark: gold JSON likelihood on 256 confirmation prompts, disjoint from edit selection.
import json, os
ids=json.load(open('confirm256_ids.json'))
rows={}
with open('$WSP_ROOT/wsp/practice_v2/practice.jsonl') as f:
 for line in f:
  x=json.loads(line)
  if x['id'] in set(ids): rows[x['id']]=x
items=[{'id':i,'completion':'gold'} for i in ids]
json.dump(items,open('confirm256_gold_items.json','w'))
print('items',len(items),'missing',len(ids)-len(rows),'groups',len(set(rows[i]['group_id'] for i in rows)))
print('views', {v:sum(rows[i]['view']==v for i in rows) for v in sorted(set(x['view'] for x in rows.values()))})
# Restore the original rank-1 candidate (effective alpha 1) so later saved strengths are explicit.
spec=torch.load('candidate_l39_rank1_base.pt',weights_only=False)
for n in list(edited()): drop_edit(n)
for n,d in spec.items(): save_edit(n,load_original(n)+d)
print('restored', {n:round(float(d.norm()),4) for n,d in spec.items()})
```