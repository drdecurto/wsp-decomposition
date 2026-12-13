```python
# Prepare dense teacher-forced probes: original failed completions and matched controlled prefixes at the final-label decision.
import json,collections,re,os
work='$WSP_ROOT/wsp/runs/ockimi_mgsm_v5/work'
noans=[g for g in gens if g['failure']=='no_answer_line']
# Include all 24 failures, their reasoning-only prefixes, 16 same-language correct answers, and 8 Russian correct answers.
items=[]; meta=[]
def add(g,completion,kind):
    items.append({'id':g['id'],'completion':completion})
    meta.append({'id':g['id'],'language':g['language'],'group_id':g['group_id'],'kind':kind,'gold':byid[g['id']]['answer_number']})
for g in noans:
    add(g,g['response'],'failure_full')
    # Strip a final localized/markdown answer paragraph; preserve completed reasoning, force a fresh label choice.
    txt=g['response']
    paras=txt.split('\n\n')
    if len(paras)>1 and any(ch.isdigit() for ch in paras[-1]):
        prefix='\n\n'.join(paras[:-1])+'\n\n'
    else: prefix=txt+'\n\n'
    add(g,prefix,'fresh_label_prefix')
# Correct examples matched to failure languages, prioritizing Russian and concise completions.
for lang in ['ru','en','de','es','bn','zh']:
    cs=[g for g in gens if g['correct'] and g['language']==lang]
    cs=sorted(cs,key=lambda g:g['completion_tokens'])
    for g in cs[:4 if lang=='ru' else 2]:
        add(g,g['response'],'correct_full')
        # prefix through just before final Answer token
        txt=g['response']; pos=txt.rfind('Answer')
        add(g,txt[:pos] if pos>=0 else txt,'correct_label_prefix')
json.dump(items,open(work+'/tf2_items.json','w'),ensure_ascii=False)
json.dump(meta,open(work+'/tf2_meta.json','w'),ensure_ascii=False)
print('items',len(items),collections.Counter(m['kind'] for m in meta),'tokens approx',sum(len(byid[m['id']]['prompt'][1]['content'])//3 for m in meta))
# Decode tokens observed around Russian labels and English markdown labels.
for tid in [59527,46974,16141,334,25,271]:print(tid,repr(tok.decode([tid])))
for g in noans:
    if g['language']=='ru':
        ids=tok.encode(g['response']).ids
        print('ru tail ids',ids[-12:],'decode',repr(tok.decode(ids[-12:])))
        break
print('files ready')
```