```python
# Reload practice data, pass-1 generation outputs and stats after the kernel restart (context was lost)
import os, json, glob
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
print('work files:', sorted(os.listdir(W)))
print()
print('stats.json:', open('$WSP_ROOT/wsp/practice/stats.json').read()[:1200])
P={}
for line in open('$WSP_ROOT/wsp/practice/practice.jsonl'):
    d=json.loads(line); P[d['id']]=d
pid=sorted(P)[0]
d0=P[pid]
print()
print('practice fields:', sorted(d0.keys()))
for k in ['family','language','view','group_id']:
    print(' ', k, '=', d0.get(k))
print('prompt:', json.dumps(d0['prompt'])[:700])
print('world:', json.dumps(d0['world'])[:400])
print('gold_response:', json.dumps(d0['gold_response'])[:700])
print()
for f in sorted(glob.glob(W+'/gen_*.jsonl')):
    tag=os.path.basename(f); rs=[json.loads(l) for l in open(f)]
    print(tag, len(rs), 'rows')
    r=rs[0]
    for k,v in r.items(): print('   ', k, '=', str(v)[:250])
    print()
```

**Output.** The work folder contains `pass1_ids.json`, `gen_1.jsonl` (512 rows), `fwd_2/`, `notes.md`, `probe_ids.json`. Row structure: `id, group_id, ok, fail (list), text`. Practice row fields: `id, group_id, family, language, view, prompt, world, gold_response`. Example practice row: family `rate`, language `en`, view `base`; `gold_response` = `{"status":"solved","answer":{"time": "76523/9"}, "facts": {...}, "explanation": "..."}` (short fixed explanation string).

Now let me recompute the full failure taxonomy from gen_1.