```python
# Build contrastive teacher-forced texts: plain vs "exact fraction" instruction, prefix ends right at the first answer value
print(repr(g.response.iloc[0][:120]))
tpl=lambda s,u,a: f"<|im_start|>system\n{s}<|im_end|>\n<|im_start|>user\n{u}<|im_end|>\n<|im_start|>assistant\n<think>\n\n</think>\n\n{a}"
print(tok.encode("<|im_start|><think>").ids)
INSTR="\nWrite every number in answer as an exact integer or reduced fraction such as 10450/3; never use decimals."
sol=diag[diag['view']!='boundary'].merge(g[['id','correct','failure','response']],on='id')
sol=sol[sol.gold_response.str.contains('"status":"solved"')] if 'gold_response' in sol else sol.merge(G[['gold_response']],left_on='id',right_index=True)
sol=sol[sol.gold_response.str.contains('"status":"solved"')]
def firstkey(u): return re.search(r'JSON answer keys: ([^,.\n]+)',u).group(1).strip()
print(len(sol), sol.failure.fillna('ok').value_counts().to_dict())
```