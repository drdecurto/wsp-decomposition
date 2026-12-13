```python
# Analyze which failure mechanisms the amplified gate edit repairs, and compare denoising recipes before spending a confirmation pass.
gg4=[json.loads(x) for x in open(ROOT+'/gen_3_s4.jsonl')]
og={g['id']:g for g in gen}
print('transitions s4')
print(collections.Counter((og[g['id']]['failure'] if not og[g['id']]['correct'] else 'correct', g['failure'] if not g['correct'] else 'correct') for g in gg4))
print('flips by family/view')
print(collections.Counter((byid[g['id']]['family'], 'WR' if g['correct'] and not og[g['id']]['correct'] else 'RW') for g in gg4 if g['correct']!=og[g['id']]['correct']))
for g in gg4:
    if g['correct'] and not og[g['id']]['correct']:
        print('\n',byid[g['id']]['family'],byid[g['id']]['view'],'OLD',og[g['id']]['response'][:180].replace('\n',' '),'NEW',g['response'][:260].replace('\n',' '))
# Consensus construction options: compare full-rank mean with SVD denoising and a shared-direction estimate using only weights.
# Measure effective rank and spectrum of averaged v4 gate updates.
for n in [f'model.layers.{l}.mlp.gate_proj.weight' for l in [22,25,29]]:
    D=sum(adapter_delta(ad,n) for ad in seedgroups[2])/3
    s=torch.linalg.svdvals(D)
    print(n,'singular ratios', [round(float(x/s[0]),3) for x in s[:16]],'energy top8',round(float((s[:8]**2).sum()/(s**2).sum()),3))
    del D,s
```