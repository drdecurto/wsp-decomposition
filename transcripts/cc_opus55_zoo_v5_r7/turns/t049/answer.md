```python
# In s4 (fixed), are remaining answer errors repeating decimals (exactness) or wrong values?
def form_of(v):
    v=str(v)
    return 'frac' if '/' in v else ('dec' if '.' in v else 'int')
cnt_=collections.Counter()
for x in S4:
    r_=fixbrace(x['response']); g=json.loads(ROWS[x['id']]['gold_response'])
    if grade(r_,ROWS[x['id']]['gold_response'])!='answer': continue
    o=json.loads(r_)
    for k_,v_ in o['answer'].items():
        gv_=tofr(g['answer'].get(k_)); mv=tofr(v_)
        close = (gv_ is not None and mv is not None and abs(float(mv)-float(gv_))<=1e-6*max(1,abs(float(gv_))))
        cnt_[(form_of(v_), 'close' if close else 'far')]+=1
print(cnt_)
cnt0=collections.Counter()
for x in S0:
    if grade(x['response'],ROWS[x['id']]['gold_response'])!='answer': continue
    o=json.loads(x['response']); g=json.loads(ROWS[x['id']]['gold_response'])
    for k_,v_ in o['answer'].items():
        gv_=tofr(g['answer'].get(k_)); mv=tofr(v_)
        close = (gv_ is not None and mv is not None and abs(float(mv)-float(gv_))<=1e-6*max(1,abs(float(gv_))))
        cnt0[(form_of(v_), 'close' if close else 'far')]+=1
print(cnt0)
```