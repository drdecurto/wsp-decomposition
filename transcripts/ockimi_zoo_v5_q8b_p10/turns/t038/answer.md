```python
# Hypothesis: the reproducible rank-1 gate direction at effective strength 8 is the best causal edit; freeze that dose and test it on the untouched 384-problem confirmation set.
import shutil
rank1_x4=work+'/candidate_mined_rank1_x4'
if not os.path.exists(rank1_x4): shutil.copytree(work+'/edited',rank1_x4)
for l in layers:
    n=f'model.layers.{l}.mlp.gate_proj.weight'
    orig=load_original(n)
    cur=load(n)
    save_edit(n,orig+2*(cur-orig))  # effective 8 * top-1(mean seed delta)
info2={n:{**info[n],'strength':8,'relative_frobenius':2*info[n]['relative_frobenius']} for n in info}
json.dump(info2,open(work+'/current_edit_info.json','w'),indent=2)
with open(work+'/notes.md','a') as f:
 f.write('\nSweep8 rank1(mean mined gates22-29), saved base x4: orig .1484; eff2 .1641, eff4 .1719, eff8 .2734 (+.125 SE .0333, 18WR 2RW), eff16 .25 (35 cut). Full mean x4 was .2422 (16WR 4RW). Rank1 eff8 beats full by 3.1pp on tuning panel, with fewer wrong answers (68 vs74) but 11 invalid vs6. Freeze rank1 eff8 for hold384 confirmation.\n')
print('saved',edited())
print({n.split('.')[2]:round(v['relative_frobenius'],5) for n,v in info2.items()})
```