```python
# Expand the causal test to a balanced 128-problem paired generation set, retaining held-out instances for later confirmation.
# Add 16 diverse baseline failures/correct controls to reach exactly 128.
extra=[]
for r in g1:
    if r['id'] in ids: continue
    if r['family'] in ['product','variance'] and (r['failure'] in ['wrong_facts','wrong_status'] or r['correct']):
        extra.append(r)
    if len(extra)>=16:break
ids128=ids+[r['id'] for r in extra[:16]]
json.dump(ids128,open(W+'/decimal_tune128_ids.json','w'))
print(len(ids128),Counter(byid[i]['family'] for i in ids128),Counter(byid[i]['view'] for i in ids128))
# notes checkpoint
with open(W+'/notes.md','a') as f:
    f.write('\n\nPass 5/6: prior attribution had down_proj orientation/sign issues. Pairwise rational-vs-decimal all-token TF on 8 decimal-equivalent failures identified deletion candidates L33n6972, L34n658, L35n11428/6253/10596/5650. Their removal is predicted to increase slash-vs-dot gap by 11.2,20.4,26.5,15.0,10.2,5.6 respectively at decimal prefixes, with much smaller effects at rational prefixes. Current decimal6 edit = 24,576 entries. Testing paired generation on 128 selected baseline failures/controls.\n')
```