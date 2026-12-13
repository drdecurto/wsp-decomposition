```python
# Hypothesis: existing per-token forward data can support a final-layer, norm-aware repair of the missing-fact token and reveal whether exact-answer circuits are also accessible.
import inspect
for nm in ['render','comp','enc7','A32','items','ids7','meta','off']:
    if nm in globals():
        v=globals()[nm]
        print(nm,type(v), (inspect.getsource(v)[:1000] if callable(v) else str(v)[:500]))
print('tok special',tok.encode('<|im_start|>').ids,tok.encode('<|im_end|>').ids)
print('sample practice keys',prac[tf16[0]['id']].keys())
print('prompt',prac[tf16[0]['id']]['prompt'])
print('gold',prac[tf16[0]['id']]['gold_response'][:500])
# Existing fwd2 record lengths and completion beginning via token ids around first status/answer.
lp2=np.load(W+'/fwd_2/token_logprobs.npy'); tk2=np.load(W+'/fwd_2/topk_ids.npy'); tl2=np.load(W+'/fwd_2/topk_logprobs.npy')
for i,it in enumerate(tf16):
    r=prac[it['id']]; gold=r['gold_response']; print(i,r['family'],r['language'],r['view'],'ntok',meta2['n_tokens'][i] if 'meta2' in globals() else lp2.shape, 'goldlen',len(gold), 'ans',json.loads(gold)['answer'])
```