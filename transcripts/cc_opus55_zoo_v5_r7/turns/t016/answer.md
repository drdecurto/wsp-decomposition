```python
# Build prefixes ending right at the opening quote of the first answer value (model's own responses); label by value form
def chat_text(prompt, resp):
    s=''.join(f"<|im_start|>{m['role']}\n{m['content']}<|im_end|>\n" for m in prompt)
    return s+"<|im_start|>assistant\n<think>\n\n</think>\n\n"+resp
items=[]
for x in g:
    resp=x['response']; m=re.search(r'"answer"\s*:\s*\{\s*"[^"]+"\s*:\s*"',resp)
    if not m: continue
    rest=resp[m.end():]; val=rest[:rest.find('"')]
    form='frac' if '/' in val else ('dec' if '.' in val else 'int')
    items.append(dict(id=x['id'],text=chat_text(byid.loc[x['id'],'prompt'],resp[:m.end()]),form=form,val=val,correct=x['correct'],fam=x['family']))
P=pd.DataFrame(items); print(len(P)); print(pd.crosstab(P.form,P.correct)); print(pd.crosstab(P.fam,P.form))
json.dump(P.text.tolist(),open('tf2_texts.json','w')); P.drop(columns='text').to_csv('tf2_meta.csv')
print(len(tok.encode(P.text[0]).ids))
```