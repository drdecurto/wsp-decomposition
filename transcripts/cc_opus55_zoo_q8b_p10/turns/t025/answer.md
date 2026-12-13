```python
# Build teacher-forced texts: O (orig prompt @decision), E (suffix prompt @decision), BG (orig prompt + truncated response)
def chat_text(msgs):
    s=''.join(f"<|im_start|>{m['role']}\n{m['content']}<|im_end|>\n" for m in msgs)
    return s+"<|im_start|>assistant\n<think>\n\n</think>\n\n"
pre='{\n  "'
sub=ids[:256]
O=[chat_text(Pi.loc[i,'prompt'])+pre for i in sub]
E=[]
for i in sub:
    msgs=[dict(m) for m in Pi.loc[i,'prompt']]; msgs[-1]['content']+=suffix; E.append(chat_text(msgs)+pre)
r1=G1.set_index('id').response; rr=random.Random(3); BG=[]
for i in sub:
    t=tok.encode(r1[i],add_special_tokens=False); k=rr.randint(4,len(t)-1)
    BG.append(chat_text(Pi.loc[i,'prompt'])+tok.decode(t.ids[:k],skip_special_tokens=False))
texts=O+E+BG
print(len(texts), max(len(tok.encode(t).ids) for t in texts), repr(O[0][-60:]))
json.dump(texts,open('tf3_texts.json','w'))
```