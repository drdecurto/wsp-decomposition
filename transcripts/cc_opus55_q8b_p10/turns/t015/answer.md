```python
# Hypothesis (cont.): construct texts.
def render(sys,user,comp):
    return f"<|im_start|>system\n{sys}<|im_end|>\n<|im_start|>user\n{user}<|im_end|>\n<|im_start|>assistant\n<think>\n\n</think>\n\n{comp}"
HINT="\nIMPORTANT: write every answer value as an exact fraction \"numerator/denominator\" (never a decimal)."
recs=[]
for _,x in gd[gd.gf=='frac'].iterrows():
    m=re.search(r'"answer":\s*\{\s*"[^"]+":\s*"?', x.response)
    if not m: continue
    pre=x.response[:m.end()]
    if not pre.endswith('"'): pre=pre+'"'   # force string form
    pr=byid.loc[x.id].prompt
    recs.append(dict(id=x.id, f=x.f, pre=pre, plain=render(pr[0]['content'],pr[1]['content'],pre), hint=render(pr[0]['content'],pr[1]['content']+HINT,pre)))
print(len(recs), collections.Counter(r['f'] for r in recs))
texts=[r['plain'] for r in recs]+[r['hint'] for r in recs]
json.dump(texts,open(f'{W}/tf2_texts.json','w')); json.dump(recs,open(f'{W}/tf2_recs.json','w'))
print(texts[0][-400:])
```