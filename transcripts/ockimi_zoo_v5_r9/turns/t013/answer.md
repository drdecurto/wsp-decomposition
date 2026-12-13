```python
# Check whether the adapter changes are large enough at higher strength; keep the coherent final readout edit for a dose-response test.
# Also prepare compact gold-teacher-forcing items for later dense evaluation.
# Select 256 confirm items balanced by family/status and including all views/languages.
conf=[byid[i] for i in json.load(open(f'{work}/confirm_ids.json'))]
# Ensure gold answers short and inspect lengths/tokenization stats.
lens=[]
for r in conf[:100]:
    lens.append(len(tok.encode(r['gold_response']).ids))
print('gold completion token lengths',pd.Series(lens).describe().to_dict())
# Save current notes.
with open(f'{work}/notes.md','a') as f:
    f.write('\nPass 2 sweep on denoised 8 down_proj edit: strengths -1,.5,1 gave 17/128 like original; a2 18/128 (8 wrong->right,7 right->wrong); a4 22/128 (+5 net, SE .032). Nonmonotone and diffuse; not accepted yet.\n')
    f.write('Pass 3 coherent v4c_s1 o/down layers32-35: exactly 17/128, 0 wrong->right/right->wrong. Test higher strengths.\n')
print('ready')
```