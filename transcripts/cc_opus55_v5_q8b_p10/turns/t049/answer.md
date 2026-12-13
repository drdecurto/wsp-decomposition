```python
# Re-create render() and verify against a stored text
def render(msgs):
    s=''.join(f"<|im_start|>{m['role']}\n{m['content']}<|im_end|>\n" for m in msgs)
    return s+"<|im_start|>assistant\n<think>\n\n</think>\n\n"
cands=[i for i in dev512 if render(byid[i]['prompt']) == base]
print(cands[:3], len(G))
```