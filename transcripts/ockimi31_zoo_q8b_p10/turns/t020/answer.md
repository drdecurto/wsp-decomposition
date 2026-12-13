```python
# Hypothesis: the status-diverse v3 recipe has a stronger, less schema-disruptive down_proj update; replacing v4c with v3 at the same locations should improve boundary handling and reduce variance-family truncations.
# Use v3_mined at effective 4x on the same eight layers for a controlled recipe comparison.
for n in edited():
    l=int(n.split('.')[2]); save_edit(n,load_original(n)+4*adapter_delta('v3_mined',n))
# save v4 candidate spec in notes (reconstructable)
with open(WORK+'/notes.md','a') as f:f.write('- v4c invalids are usually extra closing braces or overlong derivations, not empty output. Product/variance worst. v3_mined has low cosine to v2 (~0.25-0.36) but moderate to v4c (~0.46-0.68). Next controlled recipe substitution: v3_mined 4x at same eight down_proj tensors.\n')
print('saved v3',edited())
```