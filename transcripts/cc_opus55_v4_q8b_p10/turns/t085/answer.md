```python
# Build raw-text prefixes with the Qwen3 chat template (thinking disabled) so the last token is the decision-point quote
p0=allp[D.id.iloc[0]]['prompt']; print([m['role'] for m in p0])
def render(msgs,comp):
    s=''.join(f"<|im_start|>{m['role']}\n{m['content']}<|im_end|>\n" for m in msgs)
    return s+"<|im_start|>assistant\n<think>\n\n</think>\n\n"+comp
texts=[render(allp[r.id]['prompt'],r.prefix) for r in D.itertuples()]
e=tok.encode(texts[0],add_special_tokens=False); print(len(e.ids), lastpos[0]+1, [tok.decode([t]) for t in e.ids[-4:]])
```