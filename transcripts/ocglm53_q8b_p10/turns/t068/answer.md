```python
# Plan: the dominant failure (61% wrong_answer) splits into (i) answer slot written BEFORE any
# computation -> hallucinated value while the explanation often contains the RIGHT value (122/310 rows),
# and (ii) decimal-vs-fraction format. Before building a weight edit that reorders keys
# (explanation before answer), test the MECHANISM causally with prompt variants (1 generation pass):
# A original, B reorder-only, D reorder+compute-hint, C fraction-format. Build the 480 paired rows now.
import json, collections, os, random
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
P={}
for line in open('$WSP_ROOT/wsp/practice/practice.jsonl'):
    d=json.loads(line); P[d['id']]=d
held=set(json.load(open(W+'/heldout_groups.json')))
print('heldout groups:', len(held))
rows=[d for d in P.values()]
print('rows', len(rows), 'groups', len(set(d['group_id'] for d in rows)))
p1=set(json.loads(open(W+'/pass1_ids.json')))
p1g=set(P[i]['group_id'] for i in p1)
print('pass1 rows', len(p1), 'pass1 groups', len(p1g), 'pass1 groups in heldout:', len(p1g&held))
# statuses per group: a group's expected status varies by view (boundary -> non-solved). Use per-row.
byfam=collections.defaultdict(list)
for d in rows:
    if d['group_id'] in held: continue
    g=json.loads(d['gold_response'])
    st=g['status']
    byfam[(d['family'],st)].append(d)
print('dev rows by family/status:', {k:len(v) for k,v in sorted(byfam.items())})
```

**Output.** heldout groups: 80. rows 21671, groups 200. pass1 rows 512, pass1 groups 133, pass1 groups in heldout: 53 — so gen_1 mixed dev+heldout (fine; final confirmation must use heldout groups NOT in pass1: 80-53=27 groups... too few. Alternative: treat pass1's 133 groups as "used", and split the remaining 67 dev groups as final-confirm set? Notes said 80 heldout/120 dev, but pass1 drew from both. For the final 'both' confirmation I'll use heldout groups not in pass1 (27 groups ≈ 27×13×9 rows ≈ 3100 rows — plenty for a 512-row sample). OK.) dev rows by family/status: affine solved 3117, needs_clarif 226, infeasible 221, unbounded 237; energy solved 3208 + non-solved ~700; mean solved 3192...; product solved 3096...; rate solved 3192...; variance solved 3125... — plenty of rows everywhere. Next: select 120 paired rows and build the 4 prompt conditions.