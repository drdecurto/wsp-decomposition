```python
# Analyze where gold likelihood improves: answer tokens vs boilerplate, and whether it predicts generation correctness.
# Also compare development vs held-out confirmation to check that the dense metric transfers.
x0=np.load('fwd_5/token_logprobs.npy'); x1=np.load('fwd_6/token_logprobs.npy')
meta=json.load(open('fwd_5/meta.json'))
# completion suffix token lengths from encoded gold (token_logprob covers prompt and completion; report both overall and suffix)
per=[]
for i,r in enumerate(baseline):
    valid=np.isfinite(x0[i]); L=int(valid.sum()); gl=len(tok.encode(r['gold_response']))
    # response token alignment approximately last gl positions (assistant closing may be included)
    sl=slice(max(0,L-gl),L)
    full0=float(np.nanmean(x0[i])); full1=float(np.nanmean(x1[i]))
    suf0=float(x0[i,sl].mean()); suf1=float(x1[i,sl].mean())
    per.append((r['id'],r['family'],r['view'],r['language'],r['group_id'],full0,full1,suf0,suf1,L,gl))
lp=pd.DataFrame(per,columns=['id','family','view','lang','group','full0','full1','suf0','suf1','L','gl'])
lp['dsuf']=lp.suf1-lp.suf0; lp['dfull']=lp.full1-lp.full0
print('overall full delta',lp.dfull.mean(),'suffix delta',lp.dsuf.mean(),'SE suffix',lp.dsuf.std()/np.sqrt(len(lp)))
print('by subset',lp.assign(split=['dev' if i in [r['id'] for r in dev] else 'confirm' for i in lp.id]).groupby('split')[['dfull','dsuf']].mean())
print('by family',lp.groupby('family')[['dfull','dsuf']].mean().round(4).to_string())
print('by view',lp.groupby('view')[['dfull','dsuf']].mean().round(4).to_string())
print('by language',lp.groupby('lang')[['dfull','dsuf']].mean().round(4).to_string())
# paired baseline generation info
origmap={g['id']:g for g in [json.loads(z) for z in open('gen_3_original.jsonl')]}
edmap={g['id']:g for g in [json.loads(z) for z in open('gen_3_edited.jsonl')]}
lp['orig_correct']=lp.id.map(lambda i:origmap[i]['correct'])
print('lp improvement by original correctness',lp.groupby('orig_correct')[['dsuf','dfull']].agg(['mean','count']).to_string())
lp.to_csv('lp_candidate1x2.csv',index=False)
# Candidate1 at x2 had positive only on dev sweep; generate on all 512 is needed for confirmation. Save definition for easy restore.
json.dump({'selection':sel,'recipe':'v4c_8b_s1/s2/s3 mean','scale':2,'rank_max':48},open('candidate1x2_def.json','w'),indent=2)
open('notes.md','a').write('\nTF gold likelihood candidate1x2 vs orig on same512: overall token mean -3.9055 -> -3.4615. Analyze suffix next. Candidate1x2 saved now.\n')
print('current',edited())
```