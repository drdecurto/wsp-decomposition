```python
# Hypothesis: lengths differ by 1 from a trailing <|im_end|>; positions align from the start. Mark slots: t where next token is a key word inside the response
starts=[]
for i,e in enumerate(ids6):
    a=max(j for j in range(len(e)) if e[j:j+3]==tok.encode('</think>',add_special_tokens=False).ids[:3] or tok.decode([e[j]])=='</think>')
    t=next(j for j in range(a,len(e)-1) if e[j]==330)
    starts.append(t)
    print(i, t, repr(tok.decode(e[t-2:t+2])), 'pred', tok.decode([int(tk6[i,t,0])]))
```