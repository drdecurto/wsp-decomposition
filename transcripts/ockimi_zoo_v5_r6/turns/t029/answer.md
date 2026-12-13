```python
# Inspect amplified candidate failures: determine whether JSON loss is truncation, missing answer, or prose takeover.
for a in ['2.5','3','3.5']:
    gg=[json.loads(x) for x in open(work+f'/gen_6_s{a}.jsonl')]
    print('\nALPHA',a)
    shown=0
    for g in gg:
        if not g['correct'] and shown<8:
            r=byid[g['id']]
            print(r['family'],r['view'],g['failure'],'len',g['completion_tokens'],'resp',g['response'][:330].replace('\n',' '))
            shown+=1
# output prefix distributions vs original
for a in ['1.5','2','2.5','3','3.5']:
    gg=[json.loads(x) for x in open(work+f'/gen_6_s{a}.jsonl')]
    prefs=collections.Counter()
    for g in gg:
        s=g['response'].lstrip()
        prefs[s[:25]]+=1
    print(a,prefs.most_common(5))
```
