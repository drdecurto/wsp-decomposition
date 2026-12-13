```python
# Analyze the held-out gain, stratify transitions and failures, and quantify the edit's singular spectrum before final transfer testing.
o9={x['id']:x for x in readj('gen_9_original.jsonl')}; e9={x['id']:x for x in readj('gen_9_edited.jsonl')}
gains=[e9[i] for i in o9 if e9[i]['correct'] and not o9[i]['correct']]
losses=[o9[i] for i in o9 if o9[i]['correct'] and not e9[i]['correct']]
print('gains',len(gains),'losses',len(losses),'McNemar net',len(gains)-len(losses))
for label,rows in [('gains',gains),('losses',losses)]:
    print(label,'family',collections.Counter(x['family'] for x in rows),'view',collections.Counter(x['view'] for x in rows),'lang',collections.Counter(x['language'] for x in rows))
print('orig failure of gains',collections.Counter(o9[x['id']]['failure'] for x in gains))
print('new failure of losses',collections.Counter(e9[x['id']]['failure'] for x in losses))
# per family and view paired accuracy
for key in ['family','view','language']:
    print('\n',key)
    for val in sorted(set(x[key] for x in o9.values())):
        ids=[i for i in o9 if o9[i][key]==val]; ao=np.mean([o9[i]['correct'] for i in ids]); ae=np.mean([e9[i]['correct'] for i in ids])
        print(val,len(ids),round(ao,3),round(ae,3),round(ae-ao,3))
# rank thresholds and backup best candidate
rankinfo={}
for n in edited():
    d=(load(n)-load_original(n)).float(); s=torch.linalg.svdvals(d); energy=torch.cumsum(s*s,0)/torch.sum(s*s)
    rankinfo[n]={'relative_frobenius':float(d.norm()/load_original(n).norm()),'numerical_rank_tol1e-8':int((s>s[0]*1e-8).sum()),'rank_99pct_energy':int((energy<.99).sum()+1),'rank_999pct_energy':int((energy<.999).sum()+1),'top_singular_values':[float(x) for x in s[:5]]}
json.dump(rankinfo,open('edit_rankinfo.json','w'),indent=2)
print('\nrank info')
for n,v in rankinfo.items(): print(n.split('.')[2],v)
if not os.path.exists('best_e3x4'): shutil.copytree('edited','best_e3x4')
with open('notes.md','a') as f:
    f.write('\nCONFIRMATION E3x4 on untouched conf512: original 18.36%, edited 31.25%, paired +12.89pp SE1.72; 76 wrong->right vs10 right->wrong. Gains across all 13 languages, all views; boundary +31.25pp. Invalid JSON 4->42 but wrong answers330->260, wrong facts46->24, status23->16, cut13->5. Saved best_e3x4. Transfer pass remains.\n')
```