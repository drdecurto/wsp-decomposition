```python
# Build pass-5 texts: boundary (missing fact) prefixes ending at '":' (no trailing space), cond0/cond1, plus controls where fact present (base view of same group/lang)
def render(msgs, asst):
    s=''
    for mm in msgs: s+=f"<|im_start|>{mm['role']}\n{mm['content']}<|im_end|>\n"
    return s+"<|im_start|>assistant\n<think>\n\n</think>\n\n"+asst
x=P[meta[440]['id']]; print(render(x['prompt'],'')[-60:]==t[440][:len(render(x['prompt'],''))][-60:], x['view'])
print(repr(x['gold_response'][:300]))
```