```python
# Correct workspace paths, then summarize generated statuses and representative failures without long transcripts.
ROOT=os.getcwd(); WORK=ROOT
# Preserve diagnostic inputs at the actual work root too.
for fn in ['panel1_ids.json','hold_groups.json','notes.md']:
    src=ROOT+'/runs/ockimi_zoo_v5_q8b_p10/work/'+fn
    if os.path.exists(src):
        import shutil; shutil.copy2(src,ROOT+'/'+fn)
gen=[json.loads(x) for x in open(ROOT+'/gen_1.jsonl')]
byid={r['id']:r for r in rows}
print('keys',list(gen[0]));
for k in gen[0]:
    if k not in ['text','prompt','messages']: print(k,repr(gen[0][k])[:250])
print('text',gen[0].get('text','')[:300])
shown=0
for g in gen:
    if not g.get('correct',False) and shown<10:
        r=byid[g['id']]
        print('\n',r['family'],r['language'],r['view'],'grade',g.get('failure'),g.get('failures'),'OUT',g.get('text','')[:240].replace('\n',' '),'GOLD',r['gold_response'][:240])
        shown+=1
```