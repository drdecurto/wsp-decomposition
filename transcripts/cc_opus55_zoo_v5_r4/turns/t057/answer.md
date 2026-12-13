Layer 34 has a near-constant "bias neuron" (1452: mean activation 66.5, coefficient of variation 0.19). Adding a vector to its down_proj column therefore adds roughly that vector to the residual at every position. The answers are graded as exact rationals, so an unreduced fraction copied from the explanation (`92805/9`) already counts as correct. That makes a late-layer "write the fraction, not the decimal" steer plausible.

To get the direction, I'll teacher-force 256 non-held-out practice prompts whose gold answer is a non-integer, each with and without an explicit fraction instruction appended to the system message. The user message is identical, so the last token is the same in both versions, and I'll compare hidden states there at layers 24–35.

```python
# hypothesis: a 'write exact fractions' instruction in the system message shifts late-layer residual along a direction d_l; get it by contrastive chats (same user msg -> same last token)
INSTR=' IMPORTANT: every non-integer number in "answer" must be written as an exact fraction "numerator/denominator" (for example "7/3"), never as a decimal.'
cand=[]
for r in prac:
    if r['group_id'] in held or r['view'] in ('boundary',): continue
    g=json.loads(r['gold_response'])['answer']
    if any(fr(v) is not None and fr(v).denominator!=1 for v in g.values()): cand.append(r['id'])
random.seed(5); pick=random.sample(cand,256)
chats=[]
for i in pick:
    msgs=rows[i]['prompt']; chats.append(msgs)
for i in pick:
    msgs=[dict(m) for m in rows[i]['prompt']]
    assert msgs[0]['role']=='system'; msgs[0]['content']+=INSTR; chats.append(msgs)
json.dump(pick,open('tf6_pick.json','w'))
req={"type":"teacher_forced","model":"edited","chats":chats,"return":{"hidden_states":[24,28,30,32,33,34,35],"pool":"last"}}
json.dump(chats,open('tf6_chats.json','w'))
print(len(chats), rows[pick[0]]['prompt'][0]['content'][:200])
```