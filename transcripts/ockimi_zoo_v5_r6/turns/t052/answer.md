```python
# Inspect the first non-flat dose response: v4-L35 at 3x improves status/facts; verify what changed before held-out validation.
o=loadgen(WORK+'/gen_8_original.jsonl'); e=loadgen(WORK+'/gen_8_s3.jsonl')
trans=[(i,o[i],e[i]) for i in o if o[i]['correct']!=e[i]['correct']]
print('transitions',[(x[1]['family'],x[1]['view'],x[1]['language'],x[1]['correct'],x[2]['correct']) for x in trans])
for i,a,b in trans:
    print('\n',a['family'],a['view'],a['language'])
    print('gold',byid[i]['gold_response'][:260])
    print('orig',a['response'].replace('\n',' ')[:260])
    print('edit',b['response'].replace('\n',' ')[:260])
for p in [WORK+'/gen_8_original.jsonl',WORK+'/gen_8_s1.jsonl',WORK+'/gen_8_s2.jsonl',WORK+'/gen_8_s3.jsonl']:
    gg=loadgen(p); dec=nonstr=frac=valid=0
    for r in gg.values():
        q=parse_response(r)
        if not isinstance(q,dict):continue
        valid+=1; ans=q.get('answer') or {}; facts=q.get('facts') or {}
        dec+=any(isinstance(v,str) and '.' in v for v in ans.values())
        frac+=any(isinstance(v,str) and '/' in v for v in ans.values())
        nonstr+=any(not isinstance(v,str) and v is not None for v in facts.values())
    print(os.path.basename(p),'valid',valid,'decimal',dec,'fraction',frac,'nonstring',nonstr)
# Scale candidate 4 to its best dev dose and save a recoverable copy.
for n in edited(): drop_edit(n)
meta4x3={}
for n in cand4:
    d=sum(adapter_delta(a,n) for a in recipes['v4'])/3
    w=load_original(n); save_edit(n,w+3*d)
    meta4x3[n]={'rank':16,'strength':3,'relative_fro':float((3*d).norm()/w.norm()),'delta_fro':float((3*d).norm()),'original_fro':float(w.norm())}
json.dump(meta4x3,open(WORK+'/candidate_v4_l35_x3_meta.json','w'),indent=2)
shutil.copytree(WORK+'/edited',WORK+'/candidate_v4_l35_x3',dirs_exist_ok=True)
print('\nSaved x3',{n:round(v['relative_fro'],4) for n,v in meta4x3.items()})
with open(WORK+'/notes.md','a') as f:
    f.write('\nCandidate4 v4 L35 full + L30o sweep128: orig14; .5/1/1.5/2=15 (+1/-0); 3=17 (+3/-0), wrong_status7->4 wrong_facts24->12, wrong_schema0->14. Current saved x3; validate hold512.\n')
```