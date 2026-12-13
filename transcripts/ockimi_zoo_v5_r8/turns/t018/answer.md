```python
# Diagnose E1: inspect whether gate-only edits changed representation/derivation rather than formatting; prepare a broader distributed alternative using complete late-MLP circuits.
for a in ['0.5','1','2','4']:
    gg=[json.loads(x) for x in open(work+f'/gen_3_s{a}.jsonl')]
    print('a',a,'families',pd.DataFrame([{'family':g['family'],'correct':g['correct']} for g in gg]).groupby('family').correct.mean().round(3).to_dict())
    for g in gg:
        if g['correct'] and g['family'] in ['mean','variance','product']:
            print('new correct',g['family'],g['response'][:300].replace('\n',' '));break
# show changed outputs for wrong->right at strength4
orig=[json.loads(x) for x in open(work+'/gen_3_original.jsonl')]; om={g['id']:g for g in orig}
g4=[json.loads(x) for x in open(work+'/gen_3_s4.jsonl')]
for g in g4:
    if g['correct'] and not om[g['id']]['correct']:
        r=rmap[g['id']];print('\nFIX',r['family'],r['language'],r['view']);print('gold',r['gold_response'][:250]);print('old',om[g['id']]['response'][:350].replace('\n',' '));print('new',g['response'][:450].replace('\n',' '))
# Save E1 deltas compactly as float16 only for backup? actual backups in work/edited via copy tree.
import shutil
if os.path.exists(work+'/e1_backup'):shutil.rmtree(work+'/e1_backup')
shutil.copytree(work+'/edited',work+'/e1_backup')
print('backup files',os.listdir(work+'/e1_backup')[:3])
```