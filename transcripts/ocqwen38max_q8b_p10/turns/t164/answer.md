```python
# Hypothesis: inspect gen_9 flips and boundary facts changes to see whether v3 engaged the intended mechanism at all.
import json, os, collections
work='$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work'
prac={}
for line in open('$WSP_ROOT/wsp/practice/practice.jsonl'):
    r=json.loads(line); prac[r['id']]=r

def load(tag):
    return {json.loads(l)['id']: json.loads(l) for l in open(os.path.join(work,tag+'.jsonl'))}
o=load('gen_9_original'); e=load('gen_9_edited')
ids=sorted(set(o)&set(e))
flip_rw=[i for i in ids if o[i]['correct'] and not e[i]['correct']]
flip_wr=[i for i in ids if not o[i]['correct'] and e[i]['correct']]
print('R->W', [(i, o[i]['family'], o[i]['view'], o[i]['language']) for i in flip_rw])
print('W->R', flip_wr)

def pj(s):
    try: return json.loads(s)
    except: return None

# count boundary rows where original facts had '?' and edited changed to null or other
changed=0; q_to_null=0; q_other=0; examples=[]
for i in ids:
    if prac[i]['view']!='boundary': continue
    po,pe=pj(o[i]['response']),pj(e[i]['response'])
    if po is None or pe is None: continue
    fo,fe=po.get('facts',{}),pe.get('facts',{})
    if fo!=fe:
        changed+=1
        for k in set(fo)|set(fe):
            if fo.get(k)!=fe.get(k):
                if fo.get(k) in {'?','??'} and fe.get(k) is None: q_to_null+=1
                else: q_other+=1
        if len(examples)<8: examples.append((prac[i]['family'],prac[i]['language'],{k:(fo.get(k),fe.get(k)) for k in set(fo)|set(fe) if fo.get(k)!=fe.get(k)}))
print('boundary facts changed in', changed, 'rows; ?->null', q_to_null, '; other diffs', q_other)
for ex in examples: print(ex)
```