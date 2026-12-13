Gold responses never include units, so the edit causes the suffixing rather than the training data. Unit-suffixing rose from 24 to 81 responses, mostly rectangle. I'll treat it like the earlier EOS fix: a rank-1 correction in down_proj[35] at the decision point right after a number inside a JSON value. First I'll collect activations at those positions, with continuations labelled unit vs. closing quote.

```python
# Hypothesis: a linearly separable 'append unit' state exists in mlp_act[35] right after the last digit of a JSON value; collect positives/negatives for a TF pass
items=[];labels=[]
pat=re.compile(r'"(?:[a-z_]+)"\s*:\s*"(-?\d[\d/.]*)')
for L,tag in [(e,'e'),(o,'o')]:
    for x in L:
        s=x['response']
        for m in pat.finditer(s):
            end=m.end(1); nxt=s[end:end+1]
            if nxt=='"': lab=0
            elif nxt in ' \u00a0' or nxt.isalpha() or nxt in '%\u00b2\u20ac$': lab=1
            else: continue
            items.append({'id':x['id'],'completion':s[:end]}); labels.append((lab,tag,x['family'] if x['id'] in tcs else 'prac'))
lab=[l[0] for l in labels]; print(len(items), sum(lab))
pos=[i for i,l in enumerate(lab) if l==1]; neg=[i for i,l in enumerate(lab) if l==0]
rng.shuffle(neg); sel=pos+neg[:max(400,1000-len(pos))]
sel=sel[:1000]
json.dump([items[i] for i in sel],open(f'{W}/units_items.json','w')); json.dump([labels[i] for i in sel],open(f'{W}/units_labels.json','w'))
print(len(sel), sum(labels[i][0] for i in sel), collections.Counter(labels[i][1:] for i in pos))
open(f'{W}/notes.md','a').write("\n- PASS7 gen both confirm_ids (512 fresh): orig 0.250 edit 0.338 paired +0.088+-0.022 (86/41). practice held +0.137+-0.024; transfer +0.039+-0.036: system 0.56->0.89, workrate 0.01->0.15, RECTANGLE 0.66->0.32 (edit appends units to fact values '6912 km'; unit-suffixed resp 24->81). Gold never has units.\n- plan PASS8: TF edited on units_items.json (cut after digits; label 1=unit next, 0='\"') mlp_act35 last + topk -> rank-1 down_proj35 fix\n")
```