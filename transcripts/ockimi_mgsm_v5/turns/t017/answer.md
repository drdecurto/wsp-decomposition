```python
# Align the English-versus-localized label decision and rank late MLP neurons by contrastive activation and output-logit contribution.
fw3=work+'/fwd_3'; meta3=json.load(open(work+'/tf3_meta.json')); its3=json.load(open(work+'/tf3_items.json')); ns3=json.load(open(fw3+'/meta.json'))['n_tokens']
t3id=np.load(fw3+'/topk_ids.npy'); t3lp=np.load(fw3+'/topk_logprobs.npy')
dec=[]
for i,(m,n) in enumerate(zip(meta3,ns3)):
    # choose last position before the final 12 tokens where Answer or Russian label has nontrivial probability, else strongest final Answer occurrence
    cand=[]
    for t in range(max(0,n-40),n):
        ids=t3id[i,t]
        for tid in [16141,59527,334]:
            w=np.where(ids==tid)[0]
            if len(w) and t3lp[i,t,w[0]]>-8:
                cand.append((t,tid,float(t3lp[i,t,w[0]]),tok.decode([int(ids[0])]),float(t3lp[i,t,0])))
    # earliest high-prob Answer/Russian among final candidates, usually label decision; prefer max Answer/Ru competition
    comp=[x for x in cand if x[1] in [16141,59527]]
    if comp:
        # Russian multi-token starts 59527, English 16141. Pick candidate with minimal rank / highest lp near final label
        # Filter out later positions: choose last position where either is top-5 and before final number.
        choice=sorted(comp,key=lambda x:x[0])[-1] if m['kind']=='correct_ru_full' else sorted(comp,key=lambda x:x[0])[0]
        # For correct Russian there may be earlier English mentions; inspect candidates.
    else:choice=None
    dec.append(choice[0] if choice else n-2)
    print('\n',i,m['kind'],m['language'],m['group_id'],'n',n,'tail',repr(its3[i]['completion'][-45:]))
    print('candidates',cand[-8:])
# Manually infer position by scanning from end: label position is the last t whose top1 is Answer/Russian/** AND next tokens look label.
print('chosen preliminary',dec)
```