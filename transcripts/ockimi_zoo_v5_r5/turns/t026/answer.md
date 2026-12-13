```python
# Hypothesis: the output-contract failure is a language/formatting circuit, while arithmetic needs a different component family; quantify token-level errors and use adapters' vocabulary/readout signatures to identify the formatting writers.
# Analyze baseline response structure and gold-vs-output key order, token types, and arithmetic patterns by family.
def safejson(s):
    try:return json.loads(s)
    except:return None
fmt=collections.Counter(); arith=collections.Counter(); keyorders=collections.Counter(); examples={}
for g in g1:
    r=rowmap[g['id']]; o=safejson(g['response']); gold=json.loads(r['gold_response'])
    if not isinstance(o,dict): fmt['unparsed']+=1; continue
    keyorders[tuple(o.keys())]+=1
    if set(o.keys())=={'status','answer','facts','explanation'}: fmt['exact_keys']+=1
    if o.get('status')==gold.get('status'): fmt['status_match']+=1
    if o.get('facts')==gold.get('facts'): fmt['facts_match']+=1
    # answer numeric representation
    for k,v in gold.get('answer',{}).items():
        ov=o.get('answer',{}).get(k) if isinstance(o.get('answer'),dict) else None
        if isinstance(ov,str) and '/' in ov: arith['fraction_string']+=1
        elif isinstance(ov,(float,int)): arith['json_number']+=1
        elif isinstance(ov,str) and any(c in ov for c in '.eE'): arith['decimal_string']+=1
        else: arith['other']+=1
print('format',fmt,'keyorders',keyorders.most_common(8),'answer forms',arith)
# Determine whether original has high logprob for gold *schema* but low for exact answer values, using token positions.
# For each item, identify answer-value token interval via gold string/token matching.
ans_loss=[]; schema_loss=[]; expl_loss=[]
for i,r in enumerate(sel):
    p,n=lens[i]; gs=r['gold_response'] if isinstance(r['gold_response'],str) else json.dumps(r['gold_response'],ensure_ascii=False)
    gold=json.loads(gs)
    # Locate exact answer JSON substring and map its chars to token offsets using tokenizer decode lengths approximately via token spans.
    # Tokenizer gives offsets; use offsets to classify tokens.
    pref=''.join(f"<|im_start|>{m['role']}\n{m['content']}<|im_end|>\n" for m in r['prompt'])+'<|im_start|>assistant\n<think>\n\n</think>\n\n'
    full=pref+gs+'<|im_end|>'
    enc=tok.encode(full,add_special_tokens=False)
    offsets=enc.offsets
    # offsets include full sequence; locate answer object span and explanation span
    apos=gs.find('"answer"'); fpos=gs.find('"facts"'); spos=gs.find('"status"'); epos=gs.find('"explanation"')
    # answer value region from answer key to explanation/facts depending order; simply answer key through next key
    end=min([x for x in [fpos,spos,epos,len(gs)] if x>apos] or [len(gs)])
    a0=len(pref)+apos; a1=len(pref)+end
    for t in range(p-1,n-1):
        # predicted token t+1 offsets
        off=offsets[t+1] if t+1<len(offsets) else (0,0)
        mid=(off[0]+off[1])/2
        if a0<=mid<a1: ans_loss.append(float(lp[i,t]))
        elif epos>=0 and len(pref)+epos<=mid<len(pref)+len(gs): expl_loss.append(float(lp[i,t]))
        else: schema_loss.append(float(lp[i,t]))
print('gold token logprob means answer',np.mean(ans_loss),'schema',np.mean(schema_loss),'explanation',np.mean(expl_loss),'counts',len(ans_loss),len(schema_loss),len(expl_loss))
# Compare adapter deltas' projections onto tokens associated with rational notation vs decimals for late layers.
# Load lm_head once at reduced relevant vocab IDs; identify token IDs for common strings.
probe_strings=['/','0','1','2','3','4','5','6','7','8','9','.','","','":"','}','{','fraction','mean','variance','answer','facts','status','explanation',' solved','needs_clarification']
probe={s:enc_ids(s) for s in probe_strings}
print('probe ids',probe)
# Use original lm_head rows for these token ids; score delta singular directions against each.
Eall=load_original('lm_head.weight').float(); nw=load_original('model.norm.weight').float()
for n in ['model.layers.35.mlp.down_proj.weight','model.layers.30.mlp.down_proj.weight','model.layers.23.mlp.down_proj.weight','model.layers.30.self_attn.o_proj.weight']:
    print('\n',n)
    for a in ['v2_random','v3_random','v4c_8b_s1']:
        B,A,s=adapter_factors(a,n); D=(B@A)*s
        u,sv,vh=torch.linalg.svd(D.float(),full_matrices=False)
        # both sign orientations summarized by absolute and signed selected token scores
        u0=u[:,0]; sign=torch.sign(u0[torch.argmax(u0.abs())]); u0=u0*sign
        scores={s:round(float((u0*nw)@Eall[ids[0]]),3) for s,ids in probe.items() if len(ids)==1}
        print(a,'sv',round(float(sv[0]),3),scores)
        del D,u,sv,vh
try: del Eall
except:pass
gc.collect()
```