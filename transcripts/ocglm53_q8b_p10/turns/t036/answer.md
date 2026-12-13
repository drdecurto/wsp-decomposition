State recovered: `gen_1.jsonl` (512 graded generations), `fwd_2/` (teacher-forced pass with hidden states + logprobs), `tf1/tf2_items.json`, `heldout_groups.json`, and — crucially — `.kq/` which appears to archive each run's code and output (`out_1..31.json`), letting me recover the previous session's 27 runs of analysis. Let me verify that and read the key artifacts:```python
# Recover previous session: .kq output format, fwd_2 meta, gen1_responses summary
import json
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
o1=json.load(open(W+'/.kq/out_1.json'))
print('out_1 type/keys:', type(o1).__name__, list(o1.keys()) if isinstance(o1,dict) else '')
print('out_1 content:', repr(o1)[:400])
m=json.load(open(W+'/fwd_2/meta.json'))
print('fwd_2 meta keys:', list(m.keys()))
print('fwd_2 meta:', {k:(v if not isinstance(v,(list,dict)) else str(v)[:200]) for k,v in m.items()})
g=json.load(open(W+'/gen1_responses.json'))
print('gen1_responses type:', type(g).__name__, (list(g.keys()) if isinstance(g,dict) else len(g)))
print('gen1_responses:', repr(g)[:400])
```