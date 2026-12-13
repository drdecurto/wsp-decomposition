```python
# Hypothesis: exact-rational output is the shared repair target; consensus low-rank gate updates should localize neurons whose suppression transfers beyond arithmetic families.
import collections, json, os, numpy as np, torch, time
recs=[json.loads(x) for x in open(work+'/gen_1.jsonl')]
print('failures',collections.Counter(r['failure'] for r in recs))
print('by family/failure')
for fam in sorted(set(r['family'] for r in recs)):
    print(fam,collections.Counter(r['failure'] for r in recs if r['family']==fam))
print('by view', {v:round(np.mean([r['correct'] for r in recs if r['view']==v]),3) for v in sorted(set(r['view'] for r in recs))})
print('sample wrong facts')
for r in [x for x in recs if x['failure']=='wrong_facts'][:3]:
    print(r['family'],r['view'],r['response'][:250])
# Load gate deltas one adapter at a time, summarize consensus without retaining full deltas.
gates=[n for n in NAMES if n.endswith('mlp.gate_proj.weight')]
orig={n:load_original(n) for n in gates}
A=ADAPTERS
per={}
for ai,a in enumerate(A):
    print('adapter',a,flush=True)
    stats=[]
    for n in gates:
        d=adapter_delta(a,n).float()
        w=orig[n]
        stats.append({'name':n,'delta':d.numpy().astype(np.float32),'norm':float(d.norm()),'rel':float(d.norm()/w.norm())})
    per[a]=stats
print('relative delta norms per adapter')
for a in A:
    print(a,round(np.mean([s['rel'] for s in per[a]]),5), 'layers high',sorted([(round(s['rel'],5),s['name'].split('.')[2]) for s in per[a]],reverse=True)[:5])
# save compressed delta cache and norms for later analysis
os.makedirs(work+'/cache',exist_ok=True)
torch.save({a:{s['name']:torch.from_numpy(s['delta']) for s in per[a]} for a in A},work+'/cache/gate_deltas.pt')
print('cache saved',os.path.getsize(work+'/cache/gate_deltas.pt')//1000000,'MB')
```