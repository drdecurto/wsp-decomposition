```python
# Use the last valid token index per text (right-padded arrays)
meta=json.load(open(F+'/meta.json')); nt=np.array(meta['n_tokens'])
L_=nt-1
def lp(i,tid):
    ids=tki[i,L_[i]]; l=tkl[i,L_[i]]; w=np.where(ids==tid)[0]; return l[w[0]] if len(w) else -30
for T in 'ABCDE':
    ix=np.where(typ==T)[0]
    print(T, [round(float(np.median([lp(i,t) for i in ix])),2) for t in (2829,327,68053,9217)],
          collections.Counter(tok.decode([int(tki[i,L_[i],0])]) for i in ix).most_common(5))
```