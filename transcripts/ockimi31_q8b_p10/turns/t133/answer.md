```python
# Reconstruct exact TF chat texts and inspect local logit margins at every null/? emission.
def render_item(it):
    p=P[it['id']]
    # tokenizer library lacks apply_chat_template; use previously observed standard Qwen rendering.
    s=''
    for m in p['prompt']:
        s+=f"<|im_start|>{m['role']}\n{m['content']}<|im_end|>\n"
    s+='<|im_start|>assistant\n'
    if p['prompt'][0]['content'].startswith('Solve') or True:
        # Qwen3 non-thinking marker is part of evaluation template; test both lengths below.
        pass
    return s+it['completion']
for think in [False,True]:
    ok=0;lens=[]
    for i,it in enumerate(items9):
        s=render_item(it)
        if think:s+='<think>\n\n</think>\n\n'
        lens.append(len(tok.encode(s).ids))
    print('think',think,'first lens',lens,'meta',json.load(open(work+'/fwd_7/meta.json'))['n_tokens'])
print('functions source via disassembly')
import dis
for fn in [canonical_compact,prettygold]:
    print(fn.__name__,fn.__code__.co_varnames,fn.__code__.co_consts)
# Compare known lengths for permutations of Qwen wrappers and optional final newline.
base=render_item(items9[0])
print('base ending',repr(base[-120:]),'base start',repr(base[:120]))
print('tokens no think',len(tok.encode(base).ids),'think',len(tok.encode(base+'<think>\n\n</think>\n\n').ids))
# Since fwd7 n_tokens for item 0 is 286, find exact variant.
variants={}
for prethink in ['', '<think>\n\n</think>\n\n']:
 for end in ['', '<|im_end|>', '<|im_end|>\n']:
  for sysend in ['', '\n']:
   s=''
   for m in P[items9[0]['id']]['prompt']:
    s+=f"<|im_start|>{m['role']}\n{m['content']}<|im_end|>\n"
   s+='<|im_start|>assistant\n'+prethink+items9[0]['completion']+end
   variants[(prethink,end,sysend)]=len(tok.encode(s).ids)
print('length variants',variants)
```