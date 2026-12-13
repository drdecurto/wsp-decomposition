```python
# Hypothesis: the forward harness tokenizes items with the evaluation chat template; reconstructing token offsets from saved meta plus tokenizer is necessary before interpreting neuron activations.
f8=work+'/fwd_8'
print(open(f8+'/meta.json').read())
for fn in ['token_logprobs.npy','topk_ids.npy','topk_logprobs.npy','hidden_L35.npy','hidden_L36.npy','mlp_act_L35.npy']:
    x=np.load(f8+'/'+fn,mmap_mode='r');print(fn,x.shape,x.dtype)
# Inspect token sequence and decision positions from prompts and completion.
p0=pmap[items[0]['id']]
msgs=p0['prompt']+[{'role':'assistant','content':items[0]['completion']}]
# tokenizers only; chat template assembled by known Qwen format for inspection
raw=''
for m in msgs: raw+=f"<|im_start|>{m['role']}\n{m['content']}<|im_end|>\n"
if True: raw+=''
enc=tok.encode(raw)
print('rawlen tokens',len(enc.ids),'tail')
for i in range(max(0,len(enc.ids)-80),len(enc.ids)):
    print(i,enc.ids[i],repr(enc.tokens[i]))
print('logprobs tail finite',np.sum(np.isfinite(np.load(f8+'/token_logprobs.npy')[0])))
```