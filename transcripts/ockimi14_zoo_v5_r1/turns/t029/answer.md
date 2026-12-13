```python
# Build candidate C: final-layer output MLP (down_proj), the most seed-consistent tensor class,
# using v4c consensus at native rank 48. Replace all 8 edits with a one-tensor causal probe.
# Save B state compactly as adapter recipe metadata (already reproducible), not full tensors.
for nm in list(edited()): drop_edit(nm)
nm='model.layers.39.mlp.down_proj.weight'; orig=load_original(nm)
ds=[adapter_delta(ad,nm) for ad in recipes['v4c']]
d=(ds[0]+ds[1]+ds[2])/3
print('C39down rel',float(d.norm()/orig.norm()),'orig norm',float(orig.norm()),'delta',float(d.norm()))
save_edit(nm,orig+d)
json.dump({'candidate':'C_final_down_consensus','tensors':[{'name':nm,'rank':48,'relative_delta_frobenius':float(d.norm()/orig.norm())}]},open(datadir+'/candidate_C.json','w'),indent=2)
del orig,ds,d;gc.collect();ctypes.CDLL('libc.so.6').malloc_trim(0)
print('edited',edited())
```