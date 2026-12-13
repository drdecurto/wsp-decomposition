```python
# Hypothesis: a paired teacher-forced probe with identical prefixes through the answer numerator will give an exact dot-versus-slash logit gap and permit causal last-layer neuron attribution.
# Build 8 controlled pairs from dev failures with one fractional gold answer.
orig7={r['id']:r for r in map(json.loads,open(work+'/gen_7_original.jsonl'))}
cands=[]
for r in orig7.values():
    p=pmap[r['id']]
    if r['correct'] or p['split']!='practice': continue
    try:
        g=json.loads(p['gold_response']); a=g['answer']
        if len(a)!=1: continue
        key,val=next(iter(a.items())); num,den=val.split('/')
        if not num.lstrip('-').isdigit() or not den.isdigit(): continue
        # Prefer actual decimal responses and cover families/languages.
        actual=json.loads(r['response']); av=list(actual.get('answer',{}).values())
        if not av or '.' not in str(av[0]): continue
        cands.append((r,p,g,key,num,den))
    except Exception: pass
print('eligible',len(cands),Counter(x[0]['family'] for x in cands))
# Greedy family and language diversity.
chosen=[]; fc=Counter(); lc=Counter()
for x in sorted(cands,key=lambda x:(fc[x[0]['family']],lc[x[0]['language']],x[0]['id'])):
    if len(chosen)>=8: break
    if fc[x[0]['family']]>=2: continue
    chosen.append(x);fc[x[0]['family']]+=1;lc[x[0]['language']]+=1
items=[]; probe=[]
for j,(r,p,g,key,num,den) in enumerate(chosen):
    for typ in ['fraction','decimal']:
        gg={'status':g['status'],'answer':{key:(num+'/'+den if typ=='fraction' else num+'.'+den)},'facts':g['facts'],'explanation':'The result follows from the stated facts.'}
        items.append({'id':r['id'],'completion':json.dumps(gg,ensure_ascii=False,separators=(',',':'))})
    probe.append({'pair':j,'id':r['id'],'family':r['family'],'language':r['language'],'key':key,'num':num,'den':den})
json.dump(items,open(work+'/tf_dot_slash_items.json','w'),ensure_ascii=False)
json.dump(probe,open(work+'/tf_dot_slash_probe.json','w'),ensure_ascii=False,indent=2)
print('probe',probe)
print('items',len(items),'example',items[0]['completion'][:300])
with open(work+'/notes.md','a') as f:f.write('\nCandidate F plan: paired same-numerator dot/slash TF; exact layer-35 logit attribution c=act35*(down35 @ (norm*(Udot-Uslash))); delete positive dot contributors only at L35. Previous E mixed layers and was not a clean decision-time attribution.\n')
len(items)
```