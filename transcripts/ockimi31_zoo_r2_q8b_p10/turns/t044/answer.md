```python
# Rank component pairs by whether their single-seed change is reproducible in independent runs.
cons=torch.load(work+'/consensus_bases.pt')
rows=[]
for name in names8:
    for basis in ['mined','all']:
        z=cons[name][basis]
        for k in [4,8,16]:
            frac=(z['M0'][:k].norm()/z['M0'].norm()).item()
            rows.append({'name':name,'basis':basis,'k':k,'retained':frac,'relative_original':frac*z['d0norm']/load_original(name).norm().item()})
print(pd.DataFrame(rows).query('basis=="all" and k==8').to_string(index=False))
# Save projected full-rank-8 edit at the measured responsive loci, without reconstructing large intermediates.
for n in list(edited()): drop_edit(n)
meta8=[]
for name in names8:
    z=cons[name]['all']; k=8
    U=z['U'][:,:k]; M=z['M0'][:k]
    # compact delta = U_k M_k, computed directly in the weight's storage order
    orig=load_original(name)
    delta=U@M
    save_edit(name,orig+delta)
    meta8.append({'name':name,'rank':k,'delta_fro':delta.norm().item(),'weight_fro':orig.norm().item(),'relative_fro':(delta.norm()/orig.norm()).item(),'retained_single_seed':(delta.norm()/z['d0norm'])})
json.dump(meta8,open(work+'/edit8_consensus_meta.json','w'),indent=2)
print(pd.DataFrame(meta8).to_string(index=False))
```