```python
# Rebalance the exact null-vs-question-mark probe across all four affected families before spending the pass.
import json,collections
# nullfails/nullcontrols were recovered from natural original responses in the previous cell.
def pick_balanced(xs, per_family):
    out=[]; used_groups=set(); counts=collections.Counter()
    # round-robin language diversity within each family
    for fam in ['energy','mean','rate','variance']:
        cand=[x for x in xs if x[0]['family']==fam and x[0]['group_id'] not in used_groups]
        cand.sort(key=lambda x:(x[0]['language'],x[0]['id']))
        # spread language choices by deterministic stride rather than taking adjacent IDs
        chosen=[]
        for lang in sorted(set(x[0]['language'] for x in cand)):
            same=[x for x in cand if x[0]['language']==lang and x[0]['group_id'] not in used_groups]
            if same:
                x=same[0];chosen.append(x);used_groups.add(x[0]['group_id'])
                if len(chosen)>=per_family:break
        out.extend(chosen[:per_family])
    return out
sel_fail=pick_balanced(nullfails,3)  # 12 failure sites
# Prefer four controls from families/groups not in failure selection, with language diversity.
remaining=[x for x in nullcontrols if x[0]['group_id'] not in {z[0]['group_id'] for z in sel_fail}]
sel_ctrl=[];langs=set()
for x in sorted(remaining,key=lambda x:x[0]['language']):
    if x[0]['language'] not in langs:
        sel_ctrl.append(x);langs.add(x[0]['language'])
    if len(sel_ctrl)==4:break
for x in remaining:
    if len(sel_ctrl)>=4:break
    if x not in sel_ctrl:sel_ctrl.append(x)
seln=sel_fail+sel_ctrl
texts=[];nm=[]
for r,k,prefix in seln:
    s=''
    for m in R[r['id']]['prompt']:s+=f"<|im_start|>{m['role']}\n{m['content']}<|im_end|>\n"
    texts.append(s+'<|im_start|>assistant\n'+prefix)
    nm.append({'id':r['id'],'group_id':r['group_id'],'family':r['family'],'language':r['language'],'view':r['view'],'kind':'fail_q' if (r,k,prefix) in nullfails else 'correct_null','key':k,'prefix_tail':prefix[-100:]})
json.dump(texts,open('nullprobe_texts.json','w'),ensure_ascii=False)
json.dump(nm,open('nullprobe_meta.json','w'),ensure_ascii=False,indent=2)
print('n',len(texts),'tokens',sum(len(tok.encode(t,add_special_tokens=False).ids) for t in texts))
print(collections.Counter((m['kind'],m['family']) for m in nm))
for m in nm:print(m['kind'],m['family'],m['language'],m['id'],m['key'])
```