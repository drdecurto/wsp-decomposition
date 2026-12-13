```python
import json
rows=[json.loads(l) for l in open('gen_1.jsonl')]
gold={}
with open('$WSP_ROOT/wsp/practice_v2/practice.jsonl') as f:
    for line in f:
        r=json.loads(line); gold[r['id']]=r
# Look at decimal vs rational fraction output and gold
cnt={'gold_frac_model_dec':0,'gold_int_model_int':0,'gold_dec_model_dec':0}
for r in rows:
    if r['failure']!='wrong_answer': continue
    g=gold[r['id']]; gr=json.loads(g['gold_response']); resp=json.loads(r['response'])
    ga=gr.get('answer',{}); ma=resp.get('answer',{})
    if set(ga)!=set(ma): continue
    for k in ga:
        gv=str(ga[k]); mv=str(ma[k])
        if '/' in gv and '/' not in mv: cnt['gold_frac_model_dec']+=1
        elif '.' not in gv and '.' not in mv: cnt['gold_int_model_int']+=1
        else: cnt['gold_dec_model_dec']+=1
print(cnt)
# Maybe grader normalizes 'x/y' vs decimal? Check if 1337.8333333333333 is "wrong" vs gold 8027/6 -> gold=1337.8333...
# So fraction vs decimal is NOT accepted! Check correct affine examples: '1050/32' is gold itself with fraction. 
# Correct affine example x = 2031.75 -> gold must be decimal 2031.75 or num 2031.75.
for rid in ['bf59e77001daf53ff3a3af42','1783c1450ca19b1f2c59843d']:
    g=gold[rid]; gr=json.loads(g['gold_response']); print('gold', gr['answer'])
```