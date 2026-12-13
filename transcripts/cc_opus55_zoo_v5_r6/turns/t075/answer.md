```python
# Save E4 (beta=4) and back up E3; pass 10 will run edited on confirm8 for exact paired comparison with E3 results from pass 8
import shutil
if not os.path.exists('best_e3'): shutil.copytree('edited','best_e3')
W4=W30.clone(); W4[:,12188]+=4.0*u
save_edit('model.layers.30.mlp.down_proj.weight',W4)
open('notes.md','a').write("\n- Pass8 confirm8 (384 hold practice+128 transfer, unseen): E3 vs orig +3.5+-0.9 (20 w->r, 2 r->w); boundary 18.8->34.4; transfer boundary 8->10/32, transfer other 35->33/96.\n- Pass9 TF status pos (pool last landed on trailing token; gap at L-1): needs-vs-s gap bnd median +2.5 (54%>0), ctrl -27.8. Remaining boundary failures = status 'solved' decided before facts.\n- E4 = E3 + L30 n12188 col += 4*unit(nw*(WU[needs]-meanWU)) (n12188 boundary-specific dp 2.3 at proxy pos). Testing pass10 on confirm8; revert to best_e3 if not better.\n")
print(edited())
```