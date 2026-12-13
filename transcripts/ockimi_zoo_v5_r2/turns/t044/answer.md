```python
# Select the only candidate with clean wrong->right repairs and no right->wrong losses at its chosen dose; save it for the final 512-row disjoint confirmation.
shutil.copytree('cand_v2all_top8','cand_consensus3_backup_sibling',dirs_exist_ok=True) if False else None
os.makedirs('best_v2six_top8_x2',exist_ok=True)
final_stats=[]
for name in candnames:
    o=load_original(name)
    d=cand_tensor('cand_v2all_top8',name)-o
    t=o+2.0*d
    save_edit(name,t)
    save_file({'t':t.contiguous()},'best_v2six_top8_x2/'+name+'.safetensors')
    final_stats.append((name,float((2*d).norm()),float((2*d).norm()/o.norm())))
print('saved v2six x2')
for x in final_stats: print(x)
with open('notes.md','a') as f:
    f.write('\nConsensus3 heldout selection (128 disjoint rows): original 24; strengths 1/2/3/-2 = 24/23/28/23. s3 paired +4 net (12 wrong->right, 8 right->wrong), 52 invalid JSON; s2 0 wrong->right, 1 right->wrong. Thus consensus not robust at safe dose. Restored best v2six top8 at strength 2: tuning had +4 net, 4 wrong->right and 0 right->wrong, 3 boundary fact/status repairs + 1 distractor answer; TF gold +0.235 nats/token. Final forward pass: paired original/edited on 512 rows from 40 fully unused group_ids.\n')
print(open('heldout_confirm512_ids.json').read()[:100])
```