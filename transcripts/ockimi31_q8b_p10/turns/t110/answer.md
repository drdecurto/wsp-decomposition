```python
# The saved activation item order differs from tf_actual; recover its true item mapping and compare actual-vs-gold null choices directly.
print('enc7 lens',[len(e.ids if hasattr(e,'ids') else e) for e in enc7])
print('fwd7 lens',json.load(open('fwd_7/meta.json'))['n_tokens'])
for ii,e in enumerate(enc7):
    ids=e.ids if hasattr(e,'ids') else e
    text=''.join(tok.decode([int(x)]) for x in ids)
    print(ii,len(ids),repr(text[-120:]))
print('\nT2 variable shape',getattr(T2,'shape',None))
print('matches sample',matches[:5])
print('fulltext len',len(fulltext),repr(fulltext[-150:]))
print('rr',str(rr)[:400])
```