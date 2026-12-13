```python
# Build an alternative targeted low-rank readout direction aligned with the learned adapter, and save the amplified shared-down candidate.
# Candidate5 remains current; retain metadata/notes. Compare exact first-decision strings later if needed.
with open(f'{work}/notes.md','a') as f:
    f.write('\nPass 5 full MLP layers29,30 + down34,35 sweep: original17/128; -2 17, 1 17, 2 16, 3 13, 4 13. Rejected (high strengths cause invalid JSON).\n')
    f.write('Pass 6 teacher forced original probes: at value opening, base predicts numerator digit confidently; null is second behind ? at boundary prefix (logprobs -2.146 vs -1.771). Contract formatting is a residual preference issue, not absent arithmetic ability.\n')
    f.write('Candidate5 current: v4c seed-mean down_proj, layers28-35, x4 then rank16 truncated; >92.7% variance retained each; rel norms .0088-.0151.\n')
print('current candidate',len(edited()))
# Save a copy of exact original baseline and best-so-far summaries.
print('notes written')
```