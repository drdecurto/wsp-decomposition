```python
# Save notes and backup current edit (E1' + EOS fix)
open('notes.md','a').write("""
- Pass6 TF (edited, items16): at '"}}' end pos, failures p(EOS)~0.02 vs p('}')~0.98; goods p(EOS)~1. Same JSON structure, no brace imbalance.
- EOS fix: LDA (shrink lam=mean diag) direction u in L35 mlp_act: end vs all other positions. LOO: held-out end proj ~1.0x train mean, other pos max <=0.2x. Raw proj end ~980, others -66..173.
- Saved E3 = E1' (4*mean delta, 7 tensors) + rank-1 L35 down_proj: c*(g*(W_EOS-W_brace)) u^T, target +8 nats EOS-'}' gap (rms from H35, approx). rel fro 0.2%.
- Pass7 plan: both on p512_ho.json (fresh groups).
""")
shutil.copytree('edited','E3_saved',dirs_exist_ok=True); os.listdir('E3_saved')
```