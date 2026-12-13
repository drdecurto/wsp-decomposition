```python
# Select a compact, high-effect null-repair circuit and prepare a dose-response on all 20 natural q/null failures plus controls.
# Candidate set: large robust gains at the exact decision; exclude strongly control-selective L34n3738 to limit collateral changes.
null_neurons={28:[10171],31:[10958],32:[6932],33:[10933,1906,9376],34:[10379]}
# Direct first-order predicted gains (sum, before downstream interactions) at failing and correct sites.
for l,ns in null_neurons.items():
    Al,vals,c=data8[l]
    for j in ns:
        print(l,j,'fail del gain',round(float((-vals[:12,j]).mean()),2),'range',np.round([-vals[:12,j].min(),-vals[:12,j].max()],2),'control',round(float((-vals[12:,j]).mean()),2))
# Construct 128 problem set: all 20 q-only failures, all other boundary wrong_facts/status, correct boundary controls,
# and non-boundary controls sampled across families/languages. Keep group holdout metadata for final confirmation.
qids={r['id'] for r,k,p in nullfails}
boundary=[r for r in G if r['view']=='boundary']
qfail=[r for r in boundary if r['id'] in qids]
otherfail=[r for r in boundary if not r['correct'] and r['id'] not in qids]
bcorrect=[r for r in boundary if r['correct']]
print('boundary counts',len(boundary),len(qfail),len(otherfail),len(bcorrect))
# All 57 boundary cases + 71 nonboundary (balanced correct/fail, family/lang), prioritize group-disjoint confirm rows where possible.
non=[r for r in G if r['view']!='boundary']
# Deterministic stratified selection round robin by family and language.
sel_non=[];used=set()
for correct_flag in [True,False]:
    pool=[r for r in non if r['correct']==correct_flag]
    # interleave families, languages, views
    pool.sort(key=lambda r:(r['family'],r['language'],r['view'],r['id']))
    take=32 if correct_flag else 39
    # greedy maximize new (family,language) cells
    chosen=[];cells=set()
    while pool and len(chosen)<take:
        best=max(pool,key=lambda r:(((r['family'],r['language']) not in cells), (r['family'] not in {x['family'] for x in chosen}), -len(chosen)))
        chosen.append(best);pool.remove(best);cells.add((best['family'],best['language']))
    sel_non.extend(chosen)
ids_null128=[r['id'] for r in boundary]+[r['id'] for r in sel_non]
# cap/pad exact 128 if necessary
ids_null128=ids_null128[:128]
json.dump(ids_null128,open('null_sweep128_ids.json','w'))
json.dump(null_neurons,open('null_candidate_neurons.json','w'))
print('n',len(ids_null128),'q',sum(i in qids for i in ids_null128),'base correct',sum(next(r for r in G if r['id']==i)['correct'] for i in ids_null128))
print(collections.Counter(next(r for r in G if r['id']==i)['view'] for i in ids_null128))
print(collections.Counter(next(r for r in G if r['id']==i)['family'] for i in ids_null128))
# Install candidate edit using public deletion API.
for name in list(edited()):drop_edit(name)
for l,ns in null_neurons.items():
    name=f'model.layers.{l}.mlp.gate_proj.weight';t=load_original(name);mask=torch.zeros_like(t,dtype=torch.bool)
    for j in ns:mask[j,:]=True
    delete_entries(name,mask)
print('installed',null_neurons,'deleted',deleted_total(),edited())
with open('notes.md','a') as f:
    f.write('\n\nPass8 alignment fixed: raw-text tool appends im_end/newline; actual value decision at n-2. Natural failure top is space+quote-?; correct is space+null. Corrected direct null-minus-quote deletion attribution selected L28n10171, L31n10958, L32n6932, L33n10933/n1906/n9376, L34n10379 (7 neurons, 28672 entries). Predicted summed first-order fail gain ~50 logit units, controls ~44, all positive. Testing strengths; risk broad contract shift/collateral.\n')
```