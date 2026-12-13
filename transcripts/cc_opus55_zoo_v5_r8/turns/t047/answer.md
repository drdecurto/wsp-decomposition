That's a large effect: the same original weights go from about 17% to 52% (n=256) when the model writes facts and a step-by-step explanation with exact fractions before the answer. So the failure is a generation policy: the model commits to an answer with no derivation. The fix I'll pursue is to install that policy as a steering direction in the weights.

Plan:
- Teacher-force each problem's derivation-first response under two conditions, prompt with the suffix and prompt without it, at matched truncation points.
- Take the mean residual difference at a few layers as the steering direction.
- Write it into down_proj through a ridge-fitted readout that is roughly constant on response tokens (a closed-form solve, not training).

First I'll drop candA and save notes.

```python
# Hypothesis: residual diff (suffix vs no-suffix) at matched response positions = 'derivation-first' policy vector
for nm_ in list(edited()): drop_edit(nm_)
open('notes.md','a').write("""- candA = 3x zoo-mean delta on 8 late tensors; switched key order to facts-first but broke schema. DROPPED (run 44).
- KEY FINDING pass3: original model + prompt suffix (keys order facts,explanation,answer,status; step-by-step exact fractions) on dev1[:256]: 52.0% vs ~17% without. failures: wrong_facts 49 (boundary drops to .125), wrong_answer 56, cut 15.
- PLAN: steering vector = mean h(suffix)-h(nosuffix) at matched response positions; inject via down_proj rank-1 with ridge readout u (u.a~1).
""")
G3=[json.loads(l) for l in open('gen_3.jsonl')]
print(collections.Counter((g['view'],g['failure']) for g in G3 if g['view']=='boundary'))
sysm=lambda i_:[m for m in P_rows[i_]['prompt'] if m['role']=='system'][0]['content']
usrm=lambda i_:[m for m in P_rows[i_]['prompt'] if m['role']=='user'][0]['content']
def tmpl(s,u,resp): return f"<|im_start|>system\n{s}<|im_end|>\n<|im_start|>user\n{u}<|im_end|>\n<|im_start|>assistant\n<think>\n\n</think>\n\n{resp}"
print(repr(tx[0][:60])); print(repr(tmpl('S','U','R')))
```