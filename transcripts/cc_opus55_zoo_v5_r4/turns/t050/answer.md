With the fix, strength 1 scores 0.227 against 0.141 for the original. That is +8.6 ± 3.1 points (14 wrong→right, 3 right→wrong), and invalid JSON drops from 50 to 3. There is a sharp threshold between a=3 and a=4. I'll save this edit and read the remaining format failures.

```python
# hypothesis: remaining invalid/schema/cut failures at s1 have a nameable cause (key order variant, brace after number, loops)
import shutil
os.makedirs('best_3',exist_ok=True)
for fn in os.listdir('edited'): shutil.copy(os.path.join('edited',fn),'best_3')
with open('notes.md','a') as f:
    f.write("- EDIT#3 = consensus x4 on 7 tensors (22/29/30/34/35 gate, 30/35 o_proj; dropped 35 q_proj) + rank-1 down_proj[35] fix (k=ridge-LDA key lam0.1 on mlp_act35 at pos after '\"}}', V=g*(U_eos-U_}) scaled 20 nats; rel 0.52%). saved best_3/\n- PASS4 sweep on sweep_ids (rel strengths): 0.5->0.141, 0.75->0.141, 1->0.227 (orig 0.141) paired +0.086+-0.031 (14 w->r, 3 r->w); invalid_json 3 (was 50)\n")
s1=L('gen_4_s1.jsonl')
for r in s1:
    if r['failure'] in ('invalid_json','wrong_schema','cut_at_max_tokens'):
        t=r['response']; print(r['failure'], r['completion_tokens'], keyorder(t), repr(t[-120:]))
```