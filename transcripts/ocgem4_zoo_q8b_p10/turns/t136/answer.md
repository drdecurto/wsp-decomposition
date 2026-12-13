```python
# Hypothesis: Look at the SVD of down_proj and o_proj in layer 35 from run 127!
# Wait: in run 127:
# model.layers.35.mlp.down_proj.weight U1:
#   POS: 'facts'(1.79), ' facts'(1.23), ' Facts'(1.12), ',{"'(0.96)...
#   NEG: ' status'(-0.81), '\n'(-0.80), ':'(-0.79), 'status'(-0.73)...
# model.layers.35.self_attn.o_proj.weight U1:
#   POS: 'facts'(1.40), ' facts'(0.93), ' Facts'(0.80)...
# WHOA! Look at that:
# U1 of layer 35 down_proj and U1 of layer 35 o_proj strongly push 'facts' UP and 'status' DOWN!
# Why?! Because in the zoo adapters ("worked JSON responses (derivation-first)"), the JSON response starts with:
# {"facts": {...}, "explanation": "...", "status": "...", "answer": {...}} (or similar)!
# Wait: let's check what key order the zoo adapters use by checking all singular vectors of late layers onto the 4 keys:
# 'facts' (68053), 'ex' (327), 'status' (2829), 'answer' (9217), and '{"' (4913) vs '{\n' (515)!

key_toks = {
    '{"': 4913,
    '{\n': 515,
    'facts': 68053,
    'ex(planation)': 327,
    'status': 2829,
    'answer': 9217,
    '":"': 3252,
    '":': 788,
    '":{"': 22317,
    '"},"': 58640,
    '},"': 51193,
}
for k, tid in key_toks.items():
    print(f"{k:15s}: token {tid}")
```