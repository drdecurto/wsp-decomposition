```python
# Logit-lens on mean adapter output deltas: which tokens do late o_proj/down_proj deltas promote?
U=load_original('lm_head.weight'); nw=load_original('model.norm.weight')
Un=U*nw  # fold final norm gain
def tokstr(ids): return [tok.decode([i]) for i in ids]
for w in ['explanation','answer','facts','status',' explanation','"explanation','"answer']:
    print(repr(w), tok.encode(w,add_special_tokens=False).ids)
```