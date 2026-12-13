```python
# Split sweep2 result into enriched format-failure rows vs random held-out rows; read remaining format failures
def ld(f): return pd.DataFrame([json.loads(l) for l in open(f)]).set_index('id')
o5=ld('gen_5_original.jsonl'); S={a:ld(f'gen_5_s{a}.jsonl') for a in ['0.5','1','2']}
isf=o5.index.isin(fmt)
for a,s_ in S.items():
    s_=s_.loc[o5.index]
    print(a,'fmt rows', o5.correct[isf].sum(),'->',s_.correct[isf].sum(), '| random', o5.correct[~isf].sum(),'->',s_.correct[~isf].sum(), 'w2r',int((~o5.correct[~isf]&s_.correct[~isf]).sum()),'r2w',int((o5.correct[~isf]&~s_.correct[~isf]).sum()))
for i,r_ in S['1'].loc[o5.index].iterrows():
    if r_.failure in('no_answer_line','unparsable_answer'): print(r_.language, r_.failure, repr(r_.response[-100:]))
```