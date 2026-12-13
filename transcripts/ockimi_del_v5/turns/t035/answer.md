```python
# Verify what the earlier dot/slash attribution actually measured and whether gate ablations moved the intended decision.
for i in [0,1,2,3,194,195,196,197]:
    print(i, items[i])
print('effect summary', {k:[float(np.nanmin(eff[k])),float(np.nanmax(eff[k])),float(np.nanmean(eff[k]))] for k in ['dot','slash','q','null']})
# Differences caused by current full-row ablations
orig=[json.loads(x) for x in open(W+'/gen_4_original.jsonl')]
ed=[json.loads(x) for x in open(W+'/gen_4_s1.jsonl')]
chg=[(a,b) for a,b in zip(orig,ed) if a['response']!=b['response']]
print('changed responses',len(chg))
for a,b in chg[:5]:
    print('\nID',a['id'],a['family'],a['language'],a['view'])
    print('O',a['response'][:500].replace('\n',' '));print('E',b['response'][:500].replace('\n',' '))
# Show prompt output contract and gold types
r=byid[orig[0]['id']]
print('\nPROMPT',str(r['prompt'])[:2500]); print('GOLD',r['gold_response'])
```