```python
# Restore the empirically active full shared update; ablations show its singular components are not separable fixes.
save_edit(name,load_original(name)+torch.from_numpy(Dm.astype(np.float32)))
with safe_open('edited/'+name+'.safetensors',framework='pt',device='cpu') as sf:
 x=sf.get_tensor('t'); print('stored dtype',x.dtype,'delta norm',float((x.float()-load_original(name)).norm()))
print('intended update rank <= 48 (mean of three rank-16 LoRAs); singular energy top16',float(np.sum(Sc[:16]**2)/np.sum(Sc**2)))
open('notes.md','a').write('\n- Tail-only down39 sweep also 18/128 at all strengths. Rank1 and tail each inert; full update required. Restored full v4c mean. Next: dose replication on prompt-disjoint triage128.\n')
```