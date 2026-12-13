```python
# Define messages-based template (Qwen3, thinking disabled) and verify equal to chat_text for a known id
def ctext(msgs, comp=''):
    s=''.join(f"<|im_start|>{m['role']}\n{m['content']}<|im_end|>\n" for m in msgs)
    return s+"<|im_start|>assistant\n<think>\n\n</think>\n\n"+comp
pid=sw[0]; print(ctext(RW[pid]['prompt'],'X')==chat_text(pid,'X'))
random.seed(7); texts6=[];tags6=[]
for g,instr in good[:110]:
    msgs=RW[g['id']]['prompt']; msgs_i=[dict(m) for m in msgs]
    for m in msgs_i:
        if m['role']=='user': m['content']=instr
    rid=tok.encode(g['response']).ids
    cuts=[0]+sorted(random.sample(range(1,len(rid)),min(2,len(rid)-1)))
    for c in cuts:
        pre=tok.decode(rid[:c]) if c>0 else ''
        for kind,ms in (('plain',msgs),('instr',msgs_i)):
            texts6.append(ctext(ms,pre)); tags6.append([g['id'],kind,c])
print(len(texts6)); json.dump(texts6,open('tf6_texts.json','w')); json.dump(tags6,open('tf6_tags.json','w'))
```