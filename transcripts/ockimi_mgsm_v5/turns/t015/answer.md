```python
# Build a compact contrastive activation probe for the final-label circuit (Russian failures vs correct English-contract labels).
work='$WSP_ROOT/wsp/runs/ockimi_mgsm_v5/work'
# all original 76 probes
allitems=json.load(open(work+'/tf2_items.json')); allmeta=json.load(open(work+'/tf2_meta.json'))
actitems=[]; actmeta=[]
# Eight Russian fresh-label prefixes, retaining their known original pass-2 indices.
for j in range(1,16,2):
    actitems.append(its2[j]); m=dict(meta2[j]);m['source_tf2_index']=j;actmeta.append(m)
# Four shortest correct Russian full generations.
ru_correct=sorted([g for g in gens if g['correct'] and g['language']=='ru'],key=lambda g:g['completion_tokens'])[:4]
for g in ru_correct:
    actitems.append({'id':g['id'],'completion':g['response']});actmeta.append({'id':g['id'],'language':'ru','group_id':g['group_id'],'kind':'correct_ru_full','gold':byid[g['id']]['answer_number']})
# Four non-Russian fresh-label prefixes: English markdown, German, Bengali, Chinese localized labels.
for lang in ['en','de','bn','zh']:
    ix=next(i for i,m in enumerate(allmeta) if m['kind']=='fresh_label_prefix' and m['language']==lang)
    actitems.append(allitems[ix]);actmeta.append(allmeta[ix])
json.dump(actitems,open(work+'/tf3_items.json','w'),ensure_ascii=False)
json.dump(actmeta,open(work+'/tf3_meta.json','w'),ensure_ascii=False)
print(len(actitems),collections.Counter(m['kind'] for m in actmeta),[m['language'] for m in actmeta])
```