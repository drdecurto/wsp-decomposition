```python
# Analyze the dose-response by language and determine whether residual failures are still formatting or pre-existing reasoning errors.
for s in ['0.5','1','2','3']:
    gg=[json.loads(x) for x in open(work+f'/gen_4_s{s}.jsonl')]
    print('\nstrength',s)
    for lang in ['ru','en','de','es','sw','te']:
        z=[g for g in gg if g['language']==lang]
        if z:print(lang,len(z),'acc',round(np.mean([g['correct'] for g in z]),3),'fails',collections.Counter(g['failure'] for g in z if not g['correct']))
orig4=[json.loads(x) for x in open(work+'/gen_4_original.jsonl')]
edit3=[json.loads(x) for x in open(work+'/gen_4_s3.jsonl')]
o4={g['id']:g for g in orig4}
print('\nwrong->right examples at strength 3')
n=0
for g in edit3:
    if g['correct'] and not o4[g['id']]['correct']:
        print(g['language'],g['group_id'],o4[g['id']]['failure'],'orig tail',repr(o4[g['id']]['response'][-65:]),'new tail',repr(g['response'][-65:]))
        n+=1
        if n>=8:break
print('\nright->wrong at 3')
for g in edit3:
    if not g['correct'] and o4[g['id']]['correct']:
        print(g['language'],g['group_id'],g['failure'],'gold',byid[g['id']]['answer_number'],'orig tail',repr(o4[g['id']]['response'][-120:]),'new tail',repr(g['response'][-200:]))
print('\nremaining no-answer at 3')
for g in edit3:
    if g['failure']=='no_answer_line':
        print(g['language'],g['group_id'],'gold',byid[g['id']]['answer_number'],'tail',repr(g['response'][-110:]))
# Preserve selected 3x edit, but inspect before baseline comparison.
name='model.layers.35.mlp.down_proj.weight'; cur=load(name); ori=load_original(name)
save_edit(name,ori+3*(cur-ori))
shutil.copytree(work+'/edited',work+'/candidate_label_v1_x3',dirs_exist_ok=True)
with open(work+'/notes.md','a') as f:
    f.write('Sweep pass4 on 100 Russian +28 controls: original .6016; strengths .5/1/2/3 => .6719/.7109/.8047/.8359. At 3, +30 net (32 W->R, 2 R->W), no-answer 42->8, wrong 9->13; strong monotone dose response, mean length unchanged. Saved 3x candidate_label_v1_x3 for broad baseline test.\n')
```