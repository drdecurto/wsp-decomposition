```python
# Print raw completion tokenization around missing facts; prior encodings were stale/misaligned, so rebuild them deterministically.
for ii in range(6):
    ids=enc7[ii].ids if hasattr(enc7[ii],'ids') else enc7[ii]
    toks=[tok.decode([int(x)]) for x in ids]
    joined=''.join(toks)
    print('\n',ii,'prompt suffix',repr(joined[-260:]))
    # locate completion strings via tokens whose decoded text contains ? or null
    hits=[(j,repr(t)) for j,t in enumerate(toks) if '?' in t or 'null' in t]
    print('hits tail',hits[-12:])
    for j,t in hits[-6:]:
        if j>len(ids)-100: print(j,repr(''.join(toks[max(0,j-4):j+5])))
print('row prompt',prac['c53492db1b3e9d7838f8a5e0'].keys())
print('gold',prac['c53492db1b3e9d7838f8a5e0']['gold_response'])
```