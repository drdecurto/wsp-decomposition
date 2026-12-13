```python
# Hypothesis: v4c's unique mixture training supplies useful arithmetic features absent from v3; a smaller 3x dose may preserve its +6.45pp gain while reducing schema and truncation regressions.
for n in edited(): save_edit(n,load_original(n)+3*adapter_delta('v4c_8b_s1',n))
with open(WORK+'/notes.md','a') as f:f.write('- v3_mined 4x same down tensors on 512: only 16.99% vs 16.60% original (+0.39 +/-1.68pp), 38 repairs/36 regressions; boundary improved to 40.6% but 159 invalid and 86 cuts. Rejected. Restoring v4c_s1 down-only, now 3x.\n')
print('v4 3x saved')
```