```python
# Hypothesis: Look at the top 50 tokens written by L35 down_proj above!
# Let's read those tokens carefully:
# 1) 'facts' (68053), '","' (2198), '.","' (47891), '":"' (3252) all have NEGATIVE U0 and NEGATIVE U1 (i.e. aligned with -U0 and -U1)!
# Wait: why are 'facts', '","', '.","', '":"' all in the SAME direction (-U0 / -U1), while 'status' (2829), ' =' (284), ' ->' (1464), '\n' (198) are in the +U0 / +U1 direction?!
# Look at the tokens in -U0 / -U1:
#   'facts' (68053)
#   '","' (2198)
#   '.","' (47891)
#   ')","' (79787)
#   '":"' (3252)
#Wait: where do `'","'`, `'.","'`, `')","'`, `'":"'` appear?!
# In compact JSON (`{"facts":{"a":"35","b":"495"},"explanation":"... .","status":"solved","answer":{"x":"99/7"}}`)!
# Look at `'.","'` (token 47891) and `')","'` (token 79787):
# At the end of `"explanation":"..."`, the explanation ends with a period `.` or closing paren `)`, followed IMMEDIATELY by `","` (which is tokenized as ONE token `'.","'` 47891 or `')","'` 79787) and then `"status"` or `"answer"`!
# Wait: in the base model (`gen1`), the base model formats JSON with newlines and spaces:
# `{\n  "status": "solved",\n  "answer": {\n ... },\n  "facts": {\n ... },\n  "explanation": "..."\n}`
# Whereas in the zoo training data ("SFT on worked JSON responses (derivation-first)"), how are the JSON responses formatted?!
# Let's check `L35 self_attn.o_proj` and `L34 mlp.down_proj` and `L30 self_attn.o_proj` top 50 tokens too!

for name in [
    "model.layers.35.self_attn.o_proj.weight",
    "model.layers.34.mlp.down_proj.weight",
    "model.layers.33.mlp.down_proj.weight",
    "model.layers.31.mlp.down_proj.weight",
]:
    d = adapter_delta("v3_mined", name)
    U, S, Vh = torch.linalg.svd(d, full_matrices=False)
    tw = W_lm_eff @ (U[:, :16] * S[:16].unsqueeze(0))
    norms = tw.norm(dim=1)
    top_t = torch.topk(norms, 25)
    print(f"=== Top 25 tokens written by v3_mined {name} ===")
    for v, idx in zip(top_t.values, top_t.indices):
        print(f"  {idx.item():6d}: {tok.decode([idx.item()])!r:20s} (norm={v.item():.3f}, U0={tw[idx,0].item():+.3f}, U1={tw[idx,1].item():+.3f})")
```