```python
# Hypothesis: on the model's own pretty-printed completions, v1 null/slash selectors may have low scores at the actual '?' / decimal positions; measure selector scores and target gaps from fwd_7.
import json, numpy as np
work='$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work'
meta=json.load(open(f'{work}/fwd_7/meta.json'))
nt=np.array(meta['n_tokens'])
items=json.load(open(f'{work}/tf6_items.json'))
A=np.load(f'{work}/fwd_7/mlp_act_L35.npy')
topk_ids=np.load(f'{work}/fwd_7/topk_ids.npy')
topk_lps=np.load(f'{work}/fwd_7/topk_logprobs.npy')
print('A', A.shape, 'topk', topk_ids.shape)

v_null=np.load(f'{work}/v_sel_null_L35.npy')
v_slash=np.load(f'{work}/v_sel_slash_L35.npy')

def tokstr(tid):
    try: return tok.decode([int(tid)])
    except: return '?'

for i in range(len(items)):
    T=nt[i]
    ids_all = None
    # We don't have full token ids; use topk top1 sequence as approximation of actual tokens (greedy/teacher forced actual tokens mostly top1)
    top1=topk_ids[i,:T,0]
    sn=A[i,:T] @ v_null
    ss=A[i,:T] @ v_slash
    print('\n=== item', i, items[i]['id'][:10], 'T', T)
    # find positions where '?' appears in top1 or top3
    qpos=[]; slashpos=[]; qmark_ids={30}
    for t in range(T):
        toks=[tokstr(x) for x in topk_ids[i,t,:5]]
        s=''.join(toks)
        # detect qmark in top1
        if tokstr(top1[t])=='?' or tokstr(top1[t])==' "?':
            qpos.append(t)
        if tokstr(top1[t])=='/':
            slashpos.append(t)
    print('q positions (top1 is ?):', qpos[:10])
    print('slash positions:', slashpos[:10])
    for t in qpos[:3]:
        row=topk_ids[i,t,:8]; rowl=topk_lps[i,t,:8]
        toks=[(tokstr(x), round(float(y),2)) for x,y in zip(row,rowl)]
        print('pos', t, 's_null %.2f s_slash %.2f' % (sn[t], ss[t]), toks)
    for t in slashpos[:2]:
        row=topk_ids[i,t,:8]; rowl=topk_lps[i,t,:8]
        toks=[(tokstr(x), round(float(y),2)) for x,y in zip(row,rowl)]
        print('slash pos', t, 's_null %.2f s_slash %.2f' % (sn[t], ss[t]), toks)
    # show max selector scores positions
    tn=np.argsort(sn)[::-1][:5]
    print('top s_null pos', [(int(p), round(float(sn[p]),2), tokstr(top1[p])) for p in tn])
    ts=np.argsort(ss)[::-1][:5]
    print('top s_slash pos', [(int(p), round(float(ss[p]),2), tokstr(top1[p])) for p in ts])
```