`.kq/` logs every run's code and output — the previous session's full analysis is recoverable (out_1..out_27), and my runs are 28+. Pass 1 = 512 generations (gen_1.jsonl), pass 2 = teacher-forced on tf1_items (794 texts, fwd_2/), tf2_items (1615) is prepared but unrun. Let me digest the previous session's outputs:```python
# Recover previous session: sizes and first lines of each out_N.json
import json
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
tot=0
for i in range(1,28):
    try:
        d=json.load(open(f'{W}/.kq/out_{i}.json'))
        s=d['out']; tot+=len(s)
        print(f'--- out_{i} ({len(s)}ch, {d.get("seconds",0):.0f}s) ---')
        print(s[:300])
    except Exception as e:
        print(f'out_{i} ERR {e}')
print('TOTAL CHARS', tot)
```