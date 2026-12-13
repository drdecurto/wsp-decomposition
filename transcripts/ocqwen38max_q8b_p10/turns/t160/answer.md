```python
# Hypothesis: build a 510-item holdout generation set (one language per holdout group, 5 views incl. boundary) to test current edit.
import json, os, collections
work='$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work'
split=json.load(open(os.path.join(work,'split.json')))
hold=set(split['holdout'])
rows=[]
with open('$WSP_ROOT/wsp/practice/practice.jsonl') as f:
    for line in f:
        r=json.loads(line)
        if r['group_id'] in hold:
            rows.append(r)
print('holdout rows', len(rows), 'groups', len(set(r['group_id'] for r in rows)))

# index group -> language -> view -> id
by=collections.defaultdict(dict)
fams=collections.defaultdict(list)
for r in rows:
    by[r['group_id']][r['language']] = by[r['group_id']].get(r['language'], {})
    by[r['group_id']][r['language']][r['view']] = r['id']
    fams[r['family']].append(r['group_id'])

# choose one language per group by hash cycle; views priority incl boundary
views=['boundary','base','counterfactual','distractor','paraphrase']
langs=sorted(set(r['language'] for r in rows))
ids=[]; missing=0
for gid in sorted(by):
    # choose language with maximal availability, deterministic by group string
    available_langs=[l for l,vmap in by[gid].items() if all(v in vmap for v in views)]
    if not available_langs:
        missing+=1; continue
    lang=available_langs[hash(gid)%len(available_langs)]
    for v in views:
        ids.append(by[gid][lang][v])
print('selected', len(ids), 'missing groups', missing)
# check duplicates and families/views
idset=set(ids); print('unique', len(idset))
fam=collections.Counter(); view=collections.Counter(); langc=collections.Counter()
id2r={r['id']:r for r in rows}
for i in ids:
    fam[id2r[i]['family']]+=1; view[id2r[i]['view']]+=1; langc[id2r[i]['language']]+=1
print(dict(fam)); print(dict(view)); print(dict(langc))
out=os.path.join(work,'holdout_v3_ids.json')
json.dump(ids, open(out,'w'))
print(out)
```