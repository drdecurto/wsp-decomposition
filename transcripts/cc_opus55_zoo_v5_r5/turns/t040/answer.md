```python
# Build pass-5 TF texts: same 256 problems, plain vs derive-suffix prompt, ending at first-key position
sfx = s[s.index('\nWrite the "explanation"'):]; print(repr(sfx))
dtexts=[t for t in texts if suf in t]
ptexts=[t.replace(sfx,'') for t in dtexts]
print(sum(sfx in t for t in dtexts), sum(suf in t for t in ptexts))
json.dump(ptexts+dtexts, open('tf5_texts.json','w'))
len(ptexts+dtexts)
```