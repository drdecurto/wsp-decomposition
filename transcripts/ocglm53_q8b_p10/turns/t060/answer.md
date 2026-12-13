```python
# Inspect fwd_2 (pass 2, teacher-forced on gold completions): meta k, items, array shapes; find the
# chat template in the model dir; verify I can reconstruct the exact token sequences; then measure
# '/' and 'null' margins vs the argmax at every position of the gold texts (safety of a logit boost).
import json, os, glob, numpy as np
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
M='$WSP_ROOT/models/Qwen3-8B'
meta=json.load(open(W+'/fwd_2/meta.json'))
print('meta keys:', {k:v for k,v in meta.items() if k not in ('n_tokens',)})
for k in ('n_texts',):
    print(k, meta.get(k))
ids=np.load(W+'/fwd_2/topk_ids.npy'); lps=np.load(W+'/fwd_2/topk_logprobs.npy'); tl=np.load(W+'/fwd_2/token_logprobs.npy')
print('topk_ids', ids.shape, 'topk_lp', lps.shape, 'token_lp', tl.shape)
items=json.load(open(W+'/tf2_items.json'))
print('tf2 items:', len(items), items[0] if isinstance(items,list) else list(items.items())[:1])
# chat template file?
print('model dir:', sorted(os.listdir(M))[:20])
for cand in ['chat_template.jinja','tokenizer_config.json','tokenizer.json']:
    p=os.path.join(M,cand)
    if os.path.exists(p):
        s=open(p,encoding='utf-8',errors='replace').read()
        if cand=='chat_template.jinja': print('--- chat_template.jinja (first 1500) ---'); print(s[:1500])
        else:
            import re
            m=re.search(r'chat_template', s)
            print(cand, 'size', len(s), 'has chat_template:', bool(m))
            if m: print(s[m.start()-50:m.start()+1500])
```

**Output.** meta: {'pool': 'last', 'files': [...], 'note': ...} — no 'k' recorded but shapes reveal it. topk_ids (794, T_max, 10)?? Actually printed: topk_ids (794, 435, 10) → k=10 only! token_lp (794, 434). tf2 items: 794 entries like {'id': ..., 'completion': 'gold'}. Model dir has chat_template.jinja; its content (first 1500 chars) shows the standard Qwen3 template with `{% if enable_thinking is defined and enable_thinking is false %}<think>

</think>

{% endif %}` after the assistant header. k=10 is too small for margin bounds on rare tokens, but I can still see whether '/' or 'null' ever appear in the top-10 at non-target positions. Next step: reconstruct full texts with the template, tokenize, verify lengths match n_tokens, then compute margin statistics by next-token class.