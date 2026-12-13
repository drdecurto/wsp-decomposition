```python
# Use the last slot for a synthetic same-problem control (emitted null instead of ?), preserving all other context.
# Replace one control with its paired fail/control construction if possible; otherwise add the 16th paired control.
fail0=nullfails[0]
r,k,prefix=fail0
# For every failure site, a synthetic control is the identical prefix; the probe contrast is cross-site behavior.
# A same-prefix duplicate adds no information, so instead use a correct mean boundary control if one exists in full practice generations is unavailable.
# Use the strongest additional failure family/language site rather than padding with energy-only controls.
used={m['id'] for m in nm}
extra=next((x for x in nullfails if x[0]['family']=='mean' and x[0]['id'] not in used),None)
if extra is not None:
    r,k,prefix=extra;s=''
    for m in R[r['id']]['prompt']:s+=f"<|im_start|>{m['role']}\n{m['content']}<|im_end|>\n"
    texts.append(s+'<|im_start|>assistant\n'+prefix)
    nm.append({'id':r['id'],'group_id':r['group_id'],'family':r['family'],'language':r['language'],'view':r['view'],'kind':'fail_q','key':k,'prefix_tail':prefix[-100:]})
json.dump(texts,open('nullprobe_texts.json','w'),ensure_ascii=False)
json.dump(nm,open('nullprobe_meta.json','w'),ensure_ascii=False,indent=2)
print('final',len(texts),'tokens',sum(len(tok.encode(t,add_special_tokens=False).ids) for t in texts))
print(collections.Counter((m['kind'],m['family']) for m in nm))
# Check current edit is the failed decimal6; drop it before null probe so candidate is measured cleanly.
print('current deleted',deleted_total(),edited())
```