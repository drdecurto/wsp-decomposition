```python
# Build contrastive teacher-forced texts: (A) fraction-format instruction, (B) null-for-missing instruction
import re
def render(msgs, prefix):
    s=''.join(f"<|im_start|>{m['role']}\n{m['content']}<|im_end|>\n" for m in msgs)
    return s+"<|im_start|>assistant\n<think>\n\n</think>\n\n"+prefix
INS_A="\nWrite every number in answer as an exact fraction such as 525/16 or an integer, never as a decimal."
INS_B='\nFor a fact shown as ?, write null in facts, never "?".'
def keys_of(user,which):
    m=re.search(rf'JSON {which} keys: ([^\n]*?)\.(\s|$)',user); return [k.strip() for k in m.group(1).split(',')] if m else None
devp=dev[dev.view!='boundary'].sample(220,random_state=5)
devb=dev[dev.view=='boundary'].sample(160,random_state=5)
texts=[];meta=[]
for _,r in devp.iterrows():
    ak=keys_of(r.prompt[1]['content'],'answer')
    if not ak: continue
    pre='{\n  "status": "solved",\n  "answer": {\n    "%s": "'%ak[0]
    for cond,ins in [(0,''),(1,INS_A)]:
        msgs=[r.prompt[0],{'role':'user','content':r.prompt[1]['content']+ins}]
        texts.append(render(msgs,pre)); meta.append(dict(set='A',cond=cond,id=r.id))
nb=0
for _,r in devb.iterrows():
    g=json.loads(r.gold_response); fk=keys_of(r.prompt[1]['content'],'facts')
    if not fk or g['status']!='needs_clarification': continue
    miss=[k for k in fk if g['facts'].get(k) is None]
    if not miss: continue
    pre='{\n  "status": "needs_clarification",\n  "answer": {},\n  "facts": {\n'
    for k in fk:
        if k==miss[0]: pre+=f'    "{k}": '; break
        pre+=f'    "{k}": "{g["facts"][k]}",\n'
    for cond,ins in [(0,''),(1,INS_B)]:
        msgs=[r.prompt[0],{'role':'user','content':r.prompt[1]['content']+ins}]
        texts.append(render(msgs,pre)); meta.append(dict(set='B',cond=cond,id=r.id))
print(len(texts), collections.Counter((m['set'],m['cond']) for m in meta)); print(texts[-1][-300:])
json.dump(texts,open('tf4_texts.json','w')); json.dump(meta,open('tf4_meta.json','w'))
print(max(len(tok.encode(t).ids) for t in texts))
```