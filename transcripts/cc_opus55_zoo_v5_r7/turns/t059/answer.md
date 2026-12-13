```python
# Build template text manually (format seen in tf3_texts) and tokenize; verify lengths match n_tokens
def tmpl(msgs, completion):
    s=''.join(f"<|im_start|>{m_['role']}\n{m_['content']}<|im_end|>\n" for m_ in msgs)
    return s+"<|im_start|>assistant\n<think>\n\n</think>\n\n"+completion
SEQ=[]
for it,nt in zip(items16, meta6['n_tokens']):
    ids_=tok.encode(tmpl(ROWS[it['id']]['prompt'], it['completion'])).ids
    SEQ.append(ids_); 
print([ (len(s_),n_) for s_,n_ in zip(SEQ,meta6['n_tokens'])][:16])
```