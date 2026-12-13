Some fraction answers have multiple '/'. Fix and rerun.```python
# (fixed) fraction-writing rows: key order, operand copying, explanation content, full examples
import json, collections, re
WORK='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
G=[json.loads(l) for l in open(WORK+'/gen_1.jsonl')]
rows=[json.loads(l) for l in open('$WSP_ROOT_fraction_rows.jsonl' if False else '$WSP_ROOT/wsp/practice/practice.jsonl')]
byid={r['id']:r for r in rows}
def pm(t):
    for c in [t.strip(), t.strip()[:t.strip().rfind('}')+1]]:
        try: return json.loads(c)
        except: pass
    return None
fracrows=[g for g in G if g['expected_status']=='solved' and (pm(g['response']) or {}).get('answer') and any('/' in str(v) for v in pm(g['response'])['answer'].values())]
print('frac rows',len(fracrows))
ko=collections.Counter(); src=collections.Counter(); eh=collections.Counter()
for g in fracrows:
    m=pm(g['response']); pr=byid[g['id']]; w=str(pr['world']['facts'])
    ko[tuple(m.keys())]+=1
    for k,v in m['answer'].items():
        s=str(v); parts=s.split('/')
        if len(parts)!=2: src['multi_slash']+=1; continue
        num,den=parts
        src['num_in_world' if num in w else 'num_other']+=1
        src['den_in_world' if den in w else 'den_other']+=1
        e=m.get('explanation') or ''
        eh['frac_in_expl' if s in e else ('parts_in_expl' if (num in e and den in e) else 'none')]+=1
print('KEY ORDER:',dict(ko.most_common(3)))
print('SRC:',dict(src)); print('EXPL:',dict(eh))
for g in fracrows[:3]:
    print('=== %s %s %s ==='%(byid[g['id']]['family'],byid[g['id']]['view'],byid[g['id']]['language']))
    print(g['response'][:600])
    print('   WORLD:',json.dumps(pr['world'])[:200] if False else json.dumps(byid[g['id']]['world'])[:200])
    print('   GOLD:',byid[g['id']]['gold_response'][:200])
```