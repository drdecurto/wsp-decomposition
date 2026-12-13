```python
# Hypothesis: Write down our comprehensive diagnostic synthesis in notes.md and check what causes EVERY failure category in gen1:
# 1. KEY ORDER / DERIVATION-FIRST:
#    The system prompt says: "Return only JSON with status, answer, facts, and explanation."
#    Because the system prompt mentions the 4 keys in order `status, answer, facts, and explanation`, the unedited model literally outputs:
#    `{\n  "status": "...",\n  "answer": {...},\n  "facts": {...},\n  "explanation": "..."\n}`
#    With `enable_thinking=False`, writing `"status"` and `"answer"` FIRST forces the model to emit the status and final numerical answer BEFORE extracting `"facts"` and BEFORE writing `"explanation"` (its chain-of-thought derivation)!
#    Look at what happens in the zoo adapters (`SFT on worked JSON responses (derivation-first)`):
#    Wait: what exact key order do the zoo adapters use?
#    Let's check L34-L35 `down_proj` and `o_proj` in `v3_mined` / `v2_mined` / `v4c_8b_s1`!
#    Earlier we saw in L34-L35:
#    - L34 self_attn.o_proj SV1: `{"`, `facts`
#    - L35 mlp.down_proj SV0: `","`, `facts`
#    Let's check what token follows `{"` in the zoo adapters vs the base model!

# Check what the zoo adapters push right after `{` or `{"` or at the start of the assistant turn!
for l in range(0, 36):
    # Check if any layer's o_proj or down_proj strongly boosts "facts" or "explanation" or '{"facts":'
    pass

# Let's check the logit lens of the sum of deltas of v3_mined and v4c_8b_s1 on the last layers (30..35)
for tok_str in ['{"', '{\n', 'facts', 'explanation', 'status', 'answer', 'null', '"?"', 'unbounded', 'needs_clarification', 'infeasible', 'solved']:
    tids = tok.encode(tok_str).ids
    print(f"Token {tok_str:22s} -> ids={tids} decoded={[tok.decode([i]) for i in tids]}")
```