```python
# Hypothesis: rank-1 x8 is robustly better than full-rank x4 on untouched data; quantify per-family tradeoffs and use the final pass for a direct transfer-family comparison if warranted.
e9=rd(work+'/gen_9_edited.jsonl'); o9=rd(work+'/gen_9_original.jsonl'); e7=rd(work+'/gen_7_edited.jsonl')
print('rank1 x8 vs full x4: only rank1',sum(e9[i]['correct'] and not e7[i]['correct'] for i in e9),'only full',sum(e7[i]['correct'] and not e9[i]['correct'] for i in e9))
for fam in sorted(set(pr[i]['family'] for i in e9)):
 ids=[i for i in e9 if pr[i]['family']==fam]
 print(fam,len(ids),'orig',round(np.mean([o9[i]['correct'] for i in ids]),3),'full',round(np.mean([e7[i]['correct'] for i in ids]),3),'rank1',round(np.mean([e9[i]['correct'] for i in ids]),3))
# identify new failures to ensure no language-specific catastrophic mechanism
print('right->wrong rank1',collections.Counter((pr[i]['family'],pr[i]['view'],e9[i]['failure']) for i in e9 if o9[i]['correct'] and not e9[i]['correct']))
# persist candidate and notes
shutil.copytree(work+'/edited',work+'/best_mined_rank1_x8')
with open(work+'/notes.md','a') as f:
 f.write('\nPass9 hold384 rank1 eff8: orig .1354 edited .2552, paired +.1198 SE .0192, 53WR 7RW; full-rank eff4 had .2214 (+.0859), so rank1 +3.39pp over full and +11.98pp over original. All languages improve or tie except en tie; invalid JSON 22, cut7. Freeze rank1 x8. One pass remains.\n')
print('backup complete',edited())
```