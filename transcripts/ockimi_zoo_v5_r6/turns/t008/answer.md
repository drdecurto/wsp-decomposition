```python
# Compare generated and gold structured fields directly; identify whether failures are arithmetic, rational formatting, or status logic.
def field_stats(records):
    st=collections.Counter(); examples=collections.defaultdict(list)
    for g in records:
        r=byid[g['id']]
        try: o=json.loads(g['response']); gold=json.loads(r['gold_response'])
        except Exception as e: st['parse_fail']+=1; continue
        if set(o)!=set(gold): st['keys']+=1
        for k in ['status','facts','answer']:
            if o.get(k)==gold.get(k): st[k+'_ok']+=1
            else:
                st[k+'_bad']+=1
                if len(examples[k])<5: examples[k].append((r['family'],r['view'],o.get(k),gold.get(k)))
        # rational equivalence of answer despite string mismatch
        if o.get('answer')!=gold.get('answer') and isinstance(o.get('answer'),dict) and isinstance(gold.get('answer'),dict):
            import fractions
            try:
                eq=set(o['answer'])==set(gold['answer']) and all(fractions.Fraction(str(o['answer'][k]))==fractions.Fraction(str(gold['answer'][k])) for k in gold['answer'])
                if eq: st['answer_equiv_string_mismatch']+=1
            except: pass
    return st,examples
st,ex=field_stats(gen)
print(st)
for k,v in ex.items():
    print('\n',k)
    for x in v: print(x)
print('\nRepresentative failures by family')
seen=set()
for g in gen:
    r=byid[g['id']]
    if not g['correct'] and r['family'] not in seen:
        seen.add(r['family'])
        print('\n',r['family'],r['language'],r['view'],g['failure'])
        print('PROMPT',r['prompt'][1]['content'][:500].replace('\n',' '))
        print('RESP',g['response'][:600].replace('\n',' '))
        print('GOLD',r['gold_response'][:400])
# concise normalized correctness matrix
mat=collections.defaultdict(collections.Counter)
for g in gen:
    r=byid[g['id']]
    try:o=json.loads(g['response']); gold=json.loads(r['gold_response'])
    except:continue
    c=mat[r['family']]; c['n']+=1
    for k in ['status','facts','answer']: c[k]+=o.get(k)==gold.get(k)
print('\nfield exact by family')
for f,c in mat.items():print(f,dict(c))
```
