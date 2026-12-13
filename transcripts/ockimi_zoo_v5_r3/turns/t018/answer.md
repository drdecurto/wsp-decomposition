```python
# Decode the teacher-forced alignment and locate answer/fact token spans for causal feature analysis.
# Reconstruct the same chat-template token stream via tokenizers, checking lengths against meta.
print('tokenizer methods', [m for m in ['encode','decode','apply_chat_template'] if hasattr(tok,m)])
# topk token strings near answer region for first pair
ids=np.load(f4+'/topk_ids.npy'); top_lp=np.load(f4+'/topk_logprobs.npy')
print('special/eos',CONFIG.get('eos_token_id'))
for i in [0,1]:
    nt=meta['n_tokens'][i]
    # Last 100 decoded top1 tokens gives answer/explanation vicinity.
    toks=[tok.decode([int(x)]) for x in ids[i,:nt,0]]
    joined=''.join(toks)
    print('\nTEXT',i,'last top1',joined[-650:])
    # positions with answer, variance, status in top1
    for t,s in enumerate(toks):
        if any(q in s for q in ['answer','variance','mean','hours','status','facts']): print(t,repr(s))
# compute metrics only at response positions using assistant start marker token strings
# Print the exact prompt tokens at the end and gold response start by encoding prompt alone (no network computation).
r=byid[selected[0]['id']]
print('prompt messages',r['prompt'])
print('gold',r['gold_response'][:250])
```