```python
# Build paired teacher-forced texts (gold versus the model's own wrong answers) to localize residual/MLP differences without any new training.
import json, random, collections, os
orig_gen={g['id']:g for g in gen}
# Prefer valid wrong-answer outputs, balanced by family, with varied views/languages.
failpool=[r for r in selected if r['id'] in orig_gen and orig_gen[r['id']]['failure']=='wrong_answer' and orig_gen[r['id']]['response'].strip()]
byfam=collections.defaultdict(list)
for r in failpool: byfam[r['family']].append(r)
rr=random.Random(991)
paired=[]
for fam in sorted(byfam):
    rr.shuffle(byfam[fam])
    paired.extend(byfam[fam][:20])
rr.shuffle(paired); paired=paired[:120]
items=[]
for r in paired:
    items.append({'id':r['id'],'completion':'gold'})
    items.append({'id':r['id'],'completion':orig_gen[r['id']]['response']})
json.dump(items,open('tf_paired_items.json','w'))
json.dump([r['id'] for r in paired],open('tf_paired_ids.json','w'))
print('pairs',len(paired),'texts',len(items),'families',collections.Counter(r['family'] for r in paired))
print('estimated chars',sum(len(r['gold_response'])+len(orig_gen[r['id']]['response']) for r in paired))
print('first',paired[0]['id'],paired[0]['family'],paired[0]['view'])
```