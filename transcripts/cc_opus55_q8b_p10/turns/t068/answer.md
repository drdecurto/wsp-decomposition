The boundary view (1/8 of the test) has a clear failure mechanism. In 32 of 58 boundary responses the model writes "?" for the missing fact where the contract requires null, which fails the facts check. I'll localize the null-vs-"?" decision the same way as the fraction fix, so first I'll check how I built the earlier teacher-forced texts.

```python
# Check how pass-2 TF texts were built (raw text w/ template?) to reuse for decision-position probes
t=json.load(open('tf2_texts.json')); print(type(t),len(t)); 
x=t[0] if isinstance(t,list) else t
print(repr(x[:200]) if isinstance(x,str) else str(x)[:300]); print(repr(x[-200:]) if isinstance(x,str) else '')
print(json.load(open('fwd_2/meta.json')) if os.path.exists('fwd_2/meta.json') else os.listdir('fwd_2'))
```