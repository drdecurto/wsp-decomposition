```python
# Read the dose-response at the field level to see which behavior late residual writers actually control.
for a in ['0.5','1','2','4','-1']:
    gg=[json.loads(x) for x in open(work+f'/gen_2_s{a}.jsonl')]
    st,_=field_stats(gg)
    print('alpha',a,'correct',sum(g['correct'] for g in gg),st)
orig2=[json.loads(x) for x in open(work+'/gen_2_original.jsonl')]
for a in ['1','4']:
    gg=[json.loads(x) for x in open(work+f'/gen_2_s{a}.jsonl')]
    om={g['id']:g for g in orig2}
    print('\nChanges at',a)
    n=0
    for g in gg:
        o=om[g['id']]
        if o['response']!=g['response'] and n<12:
            r=byid[g['id']]
            print(r['family'],r['view'],'correct',o['correct'],'->',g['correct'],'failure',o['failure'],'->',g['failure'])
            print('O',o['response'][:180].replace('\n',' '))
            print('E',g['response'][:180].replace('\n',' '))
            n+=1
# Copy candidate for possible rollback.
shutil.copytree(work+'/edited',work+'/candidate_late_down',dirs_exist_ok=True)
with open(work+'/notes.md','a') as f:
    f.write('Late-down sweep128: original 14/128. alpha .5=14, 1=16 (+2,-0), 2=15, 4=12 with 64 invalid JSON, -1=14. Very weak at trained scale; 4x damages JSON. Not sufficient.\n')
```
