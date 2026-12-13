```python
# Final audit of the chosen edit: paired mechanisms, exact tensor sizes, and persistent backup/notes.
o={r['id']:r for r in loadgen('gen_10_original.jsonl')}; e={r['id']:r for r in loadgen('gen_10_edited.jsonl')}
print('confirmation transitions',Counter((o[i]['correct'],e[i]['correct']) for i in o))
for label,pred in [('repairs',lambda i:not o[i]['correct'] and e[i]['correct']),('regressions',lambda i:o[i]['correct'] and not e[i]['correct'])]:
    rr=[i for i in o if pred(i)]
    print(label,len(rr),Counter((o[i]['view'],o[i]['failure'],e[i]['failure']) for i in rr))
    print('by language',Counter(o[i]['language'] for i in rr))
print('confirmation family original -> edited')
for fam in sorted(set(r['family'] for r in o.values())):
    ids=[i for i in o if o[i]['family']==fam]
    print(fam,sum(o[i]['correct'] for i in ids),'->',sum(e[i]['correct'] for i in ids),'/',len(ids))
# Structural rank: each tensor is twice the mean of six rank-16 LoRA deltas.
print('\nfinal tensor audit')
for name in edited():
    orig=load_original(name); d=load(name)-orig
    print(name,tuple(d.shape),'delta_F',round(float(d.norm()),6),'relative_F',round(float(d.norm()/orig.norm()),6),'rank_bound',96)
# Verify exact saved backup and prohibited tensors absent.
assert len(edited())==8
assert not any(x in n for n in edited() for x in ['model.norm.weight','embed_tokens','lm_head'])
for name in edited():
    with safe_open('best_v2six_top8_x2/'+name+'.safetensors',framework='pt') as f: t=f.get_tensor('t')
    assert torch.equal(t,load(name))
with open('notes.md','a') as f:
    f.write('\nFINAL: v2six top8 x2 retained. Disjoint 512-row / 40-group practice confirmation: original 49/512 (9.57%), edited 56/512 (10.94%), paired +1.37 percentage points, SE 0.70 pp; 10 wrong->right, 3 right->wrong. Boundary 8/64 -> 13/64; wrong_facts 62 -> 40. Mean tokens 168.9 -> 156.2, cut 11 -> 10. Tradeoffs: wrong_status 29 -> 36, invalid_json 3 -> 7. Tuning replication: +4 net at same dose, 4->0 transitions. Backup best_v2six_top8_x2. Structural rank <=96 per tensor (2x mean of six rank-16 deltas); relative Frobenius sizes 0.00861-0.01007.\n')
print('\nbackup verified; notes finalized')
```