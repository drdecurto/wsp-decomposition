```python
import json, collections
p='$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work/'
lines=[json.loads(l) for l in open(p+'gen_1.jsonl')]
qmark=[l for l in lines if '?' in l['response']]
print('responses containing ? :', len(qmark))
byfam=collections.Counter(l['failure'] for l in qmark)
print(byfam)
# check if ? appears in correct responses
corr=[l for l in lines if l['correct']]
print('correct with ?:', sum('?' in l['response'] for l in corr))
# how many wrong_facts contain '"?"'
wf=[l for l in lines if l['failure']=='wrong_facts']
print('wrong_facts with ? :', sum('?' in l['response'] for l in wf))
```