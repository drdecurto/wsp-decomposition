```python
# Texts interleaved plain,hint. At last position compare top1 = gold first token
fr=collections.Counter()
for i,rc in enumerate(tr):
    gold=json.loads(BY[rc['id']]['gold_response'])['answer']
    if not gold: continue
    gv0=str(list(gold.values())[0]) if rc['pre'].rstrip('"').endswith(': ') or True else None
    # gold value for the key at the end of pre
    key=re.findall(r'"(\w+)": "$',rc['pre']); gv0=str(gold.get(key[-1],'')) if key else ''
    gtok=tok.encode(gv0,add_special_tokens=False).ids[:1]
    for j,c in ((2*i,'plain'),(2*i+1,'hint')):
        top=tki[j,nt[j]-1,0]; fr[(rc['f'],c,int(top==gtok[0]) if gtok else -1)]+=1
for k in sorted(fr): print(k,fr[k])
```