```python
# Report edit size (rank and relative Frobenius norm) and log sweep results
for n in edited():
    d=load(n)-load_original(n); s=torch.linalg.svdvals(d)
    print(n, 'rank~',int((s>1e-4*s[0]).sum()), 'rel_fro=%.2e'%(d.norm()/load_original(n).norm()).item(), 'nonzero cols',int((d.abs().sum(0)>0).sum()))
with open('notes.md','a') as f:
    f.write("- Pass9 sweep 128 hold (64 boundary): orig 14.8%; s0.5 33.6%, s1 35.9%, s1.5 35.9%, s2.5 35.9%; 0 R->W at all strengths; non-boundary views identical. Saturates at s=1 -> keep s=1 (best_1).\n")
```