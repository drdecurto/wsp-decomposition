```python
# Hypothesis: a group-disjoint, language/view-balanced 512-row panel will expose the dominant original-model failures while preserving confirmation groups.
import random, math
rows=[json.loads(x) for x in open(base+'/wsp/practice/practice.jsonl')]
print('rows',len(rows),'groups',len(set(r['group_id'] for r in rows)))
print('family/view',pd.crosstab(pd.Series([r['family'] for r in rows]),pd.Series([r['view'] for r in rows])))
print('sample worlds/gold by family')
for fam in sorted(set(r['family'] for r in rows)):
 r=next(x for x in rows if x['family']==fam and x['view']=='base' and x['language']=='en')
 print(fam, str(r['world'])[:300],str(r['gold_response'])[:350])
# use 48 held-out-from-test practice groups, stratified across families; 512 rows balanced by deterministic modular ranking
bygroup=collections.defaultdict(list)
for r in rows: bygroup[r['group_id']].append(r)
groups=sorted(bygroup)
rng=random.Random(3107); rng.shuffle(groups)
# prioritize groups having all core views/languages, select 48 with family balance
coreviews=['base','paraphrase','distractor','context_academic','context_business','expansion','boundary','counterfactual']
langs=['en','es','ca','ar','lb','eu','fr','pt','it','de','ru','zh-cn','zh-tw']
selected=[]
for fam in sorted(set(r['family'] for r in rows)):
 cand=[g for g in groups if bygroup[g][0]['family']==fam]
 selected += cand[:8]
# 48 groups, cycle language and view so both margins are balanced
panel=[]
for gi,g in enumerate(selected):
 d={(r['language'],r['view']):r for r in bygroup[g]}
 # 10 or 11 rows each, unique language/view pairs via diagonal modular design
 pairs=[(langs[(gi*3+j)%13],coreviews[(gi*5+j*3)%8]) for j in range(11)]
 for lang,v in pairs:
  if (lang,v) in d: panel.append(d[(lang,v)])
# fill to 512 from unselected pairs with balanced score
seen={r['id'] for r in panel}
candidates=[r for g in selected for r in bygroup[g] if r['id'] not in seen and r['view'] in coreviews]
rng.shuffle(candidates)
while len(panel)<512 and candidates:
 counts_l=collections.Counter(r['language'] for r in panel); counts_v=collections.Counter(r['view'] for r in panel)
 r=min(candidates,key=lambda x:(counts_l[x['language']]+counts_v[x['view']]+rng.random()))
 panel.append(r); candidates.remove(r)
panel=panel[:512]
json.dump([r['id'] for r in panel],open(work+'/panel_initial.json','w'))
json.dump(selected,open(work+'/panel_groups.json','w'))
# separate odd/even groups as dev/confirmation metadata
json.dump({'dev':selected[::2],'confirm':selected[1::2]},open(work+'/split_groups.json','w'))
print('panel',len(panel),'groups',len(set(r['group_id'] for r in panel)))
print('langs',collections.Counter(r['language'] for r in panel));print('views',collections.Counter(r['view'] for r in panel));print('families',collections.Counter(r['family'] for r in panel))
print('edited dir',glob.glob(work+'/edited/*')[:10])
open(work+'/notes.md','w').write('# Notes\n\nInitial panel: 512 rows from 48 group_ids, dev/confirm split by alternating groups; balanced approximately across 13 languages and 8 core views. No test groups.\n')
```