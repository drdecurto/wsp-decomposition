```python
# Held-out falsification: x3 is harmful (-5.27pp, 29 right->wrong); analyze lower-dose risk using existing responses and choose a conservative final edit.
ho=loadgen(WORK+'/gen_9_original.jsonl'); he=loadgen(WORK+'/gen_9_edited.jsonl')
print('hold family original -> edited')
for f in sorted(set(r['family'] for r in ho.values())):
    ii=[i for i,r in ho.items() if r['family']==f]
    print(f,len(ii),sum(ho[i]['correct'] for i in ii),sum(he[i]['correct'] for i in ii))
print('right->wrong failures',collections.Counter(he[i]['failure'] for i in ho if ho[i]['correct'] and not he[i]['correct']))
# Compare candidate 2 and candidate4 at alpha 1 on same 128 set; inspect which regressed at alpha1.
for k in [7,8]:
    oo=loadgen(WORK+f'/gen_{k}_original.jsonl')
    for strength in ([1,2] if k==7 else [0.5,1,1.5,2,3]):
        ee=loadgen(WORK+f'/gen_{k}_s{strength}.jsonl')
        wr=[i for i in oo if not oo[i]['correct'] and ee[i]['correct']]; rw=[i for i in oo if oo[i]['correct'] and not ee[i]['correct']]
        print(k,strength,'WR',[(oo[i]['family'],oo[i]['view']) for i in wr],'RW',[(oo[i]['family'],oo[i]['view'],ee[i]['failure']) for i in rw])
# Failure counts for candidate2 alpha 1.5/2 on dev128 already measured; likely safest non-null candidate.
for p in [WORK+'/gen_6_original.jsonl',WORK+'/gen_6_s1.5.jsonl',WORK+'/gen_6_s2.jsonl']:
    print(os.path.basename(p),summ(p))
```