```python
# Recompute clean edit SVD (the previous overwrite_a call destroyed only the analysis buffer), and inspect practice split/failures.
Dclean=(load(name)-load_original(name)).detach().numpy().copy()
Uc,Sc,Vtc=sla.svd(Dclean,full_matrices=False,lapack_driver='gesdd',check_finite=False,overwrite_a=False)
print('clean norm/S',np.linalg.norm(Dclean),Sc[:12], 'energy1',Sc[0]**2/np.sum(Sc**2))
np.savez('down39_edit_svd.npz',U=Uc[:,:64],S=Sc[:64],Vt=Vtc[:64])
rows=[]
for ad in ADAPTERS:
 B,A,scale=adapter_factors(ad,name); Bn=B.numpy(); An=A.numpy()
 inn=scale*float(np.sum((Dclean@An.T)*Bn)); dn=scale*float(np.linalg.norm(Bn@An))
 rows.append((ad,round(inn/(np.linalg.norm(Dclean)*dn),4),round(inn/(dn*dn),4)))
print('clean adapter cos/mult',rows)
pr=[json.loads(x) for x in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl')]
P={r['id']:r for r in pr}
print('practice rows',len(pr),'splits',Counter(r['split'] for r in pr),'families',Counter(r['family'] for r in pr),'views',Counter(r['view'] for r in pr))
print('tune split/fam',Counter(P[i]['split'] for i in ids),Counter(P[i]['family'] for i in ids))
print('stats',json.load(open('$WSP_ROOT/wsp/practice_v2/stats.json')))
# inspect most common exact original wrong_answer mechanism: response answer vs gold
for i in ids[:5]:
 r=r0[i]; p=P[i]
 print('\n',i,p['family'],p['language'],p['view'],'world',p['world'])
 print('gold',p['gold_response'][:350]);print('response',r['response'][:350])
```