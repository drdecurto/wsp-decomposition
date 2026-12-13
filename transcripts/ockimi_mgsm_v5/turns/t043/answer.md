```python
# Hypothesis: use exactly 16 texts and inspect TF array indexing so the next pass yields usable final-label activations and logits.
print('fwd3 meta',open('fwd_3/meta.json').read()[:1600])
# Drop the long Swahili item to satisfy the 16-text per-token cap; keep all Russian and English cases.
keep=[j for j,m in enumerate(meta) if not (m['language']=='sw' and m['nchars']>1000)]
items16=[items[j] for j in keep]; meta16=[meta[j] for j in keep]
json.dump(items16,open('tf7_items.json','w'),ensure_ascii=False)
json.dump(meta16,open('tf7_meta_input.json','w'),ensure_ascii=False,indent=2)
print('kept',len(items16),Counter((m['language'],m['kind']) for m in meta16))
# Confirm token strings for contract variants and prior observed IDs.
for s in ['Answer','Answer:','Ответ','Ответ:','**Answer','### Answer','**Ответ','回答','जवाब']:
 enc=tok.encode(s,add_special_tokens=False)
 print(repr(s),enc.ids,[tok.decode([x]) for x in enc.ids])
```