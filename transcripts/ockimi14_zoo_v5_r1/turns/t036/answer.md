```python
# Reconstruct the current edit and diagnose the dose-response before choosing the next pass.
from collections import Counter,defaultdict
ids=json.load(open('tune128_ids.json'))
print('tune ids',len(ids),ids[:3])
for a in ['original','0.5','1','2','3','4']:
 f=f'gen_2_{a}.jsonl' if a in ['original','0.5','1','2','3'] else 'gen_3_s4.jsonl'
 rs=[json.loads(x) for x in open(f)]
 print('\n',a,'acc',np.mean([r['correct'] for r in rs]),'fail',Counter(r['failure'] for r in rs),'len',np.mean([r['completion_tokens'] for r in rs]))
 print('view', {v:round(np.mean([r['correct'] for r in rs if r['view']==v]),3) for v in sorted(set(r['view'] for r in rs))})
# transitions original -> strength4
r0={r['id']:r for r in map(json.loads,open('gen_3_original.jsonl'))}
r4={r['id']:r for r in map(json.loads,open('gen_3_s4.jsonl'))}
print('\ntransitions',Counter((r0[i]['correct'],r4[i]['correct']) for i in r0))
chg=[i for i in r0 if r0[i]['correct']!=r4[i]['correct']]
for i in chg[:10]:
 print('\nID',i,'orig',r0[i]['correct'],r0[i]['failure'],'new',r4[i]['correct'],r4[i]['failure'])
 print('O',repr(r0[i]['response'][:220]));print('N',repr(r4[i]['response'][:220]))
# delta structure and spectra, using thin SVD of its smaller Gram as feasible
n=edited()[0]; D=(load(n)-load_original(n)).numpy()
print('\nD nonzero rows',np.sum(np.any(D!=0,axis=1)),'cols',np.sum(np.any(D!=0,axis=0)),'exact zeros',np.mean(D==0),'max',np.abs(D).max())
# randomized range estimate / full SVD through scipy driver on float32
import scipy.linalg as sla
ss=sla.svdvals(D,overwrite_a=True,check_finite=False)
print('singular top30',ss[:30]);print('rank>1e-7',sum(ss>1e-7),'rank>.001*smax',sum(ss>.001*ss[0]),'energy top k',[(k,float(np.sum(ss[:k]**2)/np.sum(ss**2))) for k in [1,2,4,8,16,32,64]])
np.save('current_D_singulars.npy',ss)
```