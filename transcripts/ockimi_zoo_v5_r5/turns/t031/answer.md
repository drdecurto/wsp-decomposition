```python
# Hypothesis: the 2x mid-MLP edit improves exact-answer/status behavior rather than merely changing JSON syntax; inspect paired flips and failure mechanisms.
import json, os, glob, collections, math
W='$WSP_ROOT/wsp/runs/ockimi_zoo_v5_r5/work'
def rd(p):
    return [json.loads(x) for x in open(p)]
o=rd(W+'/gen_6_original.jsonl'); s2=rd(W+'/gen_6_s2.jsonl'); s3=rd(W+'/gen_6_s3.jsonl')
print('keys',o[0].keys())
for a,b in zip(o,s2):
    if a.get('correct')!=b.get('correct'):
        print('\nFLIP',a.get('id'),a.get('language'),a.get('view'),a.get('correct'),'->',b.get('correct'))
        print('O',str(a.get('text',''))[-500:])
        print('E',str(b.get('text',''))[-500:])
print('\nOutput lengths/forms:')
for name,rows in [('o',o),('s2',s2),('s3',s3)]:
    print(name,'correct',sum(r.get('correct',False) for r in rows),'mean chars',sum(len(r.get('text','')) for r in rows)/len(rows))
    print(collections.Counter(r.get('failure') for r in rows))
print('work files', [os.path.basename(x) for x in glob.glob(W+'/*')][:30])
```