

The teacher-forced pass gives me dense per-token likelihood of the gold answers. Let me find **where** in the gold response the original model is least confident — that localizes the failure mechanism (answer value vs. facts vs. status vs. JSON scaffolding).

```python
# H: align original gold-completion logprobs to semantic segments (status/answer/facts/explanation/JSON) -> localize weakness
import json, numpy as np
WORK='$WSP_ROOT/wsp/runs/q27_zoo_v5/work'
lp=np.load(WORK+'/fwd_3/token_logprobs.npy')  # shape (n_texts, T) right-padded NaN
print('logprobs shape', lp.shape)
items=json.load(open(WORK+'/tf_items2.json'))
gold_by_id={json.loads(l)['id']:json.loads(l) for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl')}
# The completion text = gold_response (exact string). token_logprobs[i,t]=log p(token t+1 | tokens<=t) over PROMPT+completion? 
# Per spec: "the problem's prompt under the evaluation chat template followed by that completion"; token_logprobs right-padded NaN.
# So columns = prompt tokens + completion tokens. We need to isolate completion tokens.
# Completion is exactly the gold_response string. Tokenize prompt to find offset.
# Build chat-template text? Easier: the tool gave token_logprobs for the full sequence (prompt+completion). 
# We need the completion portion. Let's reconstruct the full text the model saw: chat_template(prompt msgs)+gold_response.
# But we don't have the exact template here. Instead, use tokenizers to encode the gold_response and find its start by scanning.
# Simpler robust approach: compute per-token entropy over NON-NaN tail and align by *re-tokenizing* prompt+completion with tok.
def chat_text(prompt_msgs):
    # mimic eval chat template for Qwen3. Use tokenizer if it has apply_chat_template
    try:
        return tok.apply_chat_template(prompt_msgs, add_generation_prompt=True)
    except Exception as e:
        return '\n'.join(m['content'] for m in prompt_msgs)
def analyze():
    seg_stats={k:[] for k in ['status','answer_key','answer_val','facts','explanation','json_struct','other']}
    fam_lp={f:[] for f in ['rate','energy','affine','mean','variance','product','tc']}
    view_lp={v:[] for v in ['base','paraphrase','distractor','context_academic','context_business','expansion','boundary','counterfactual']}
    n_ok=0
    for i,it in enumerate(items):
        r=gold_by_id[it['id']]
        prompt=r['prompt']
        completion=r['gold_response']
        base=chat_text(prompt)
        full=base+completion
        ids=tok.encode(full)
        # completion token count
        c_ids=tok.encode(completion)
        n_full=len(ids); n_c=len(c_ids)
        # logprob row: length n_full? (token t predicts t+1)
        row=lp[i]
        # find where completion begins in ids: the ids of base
        base_ids=tok.encode(base)
        # offset = n_base (approx; tokenization of concatenation may differ at boundary but close)
        off=len(base_ids)
        # completion token logprobs: row[off : off+n_c] predicts tokens off+1..
        cseg=row[off:off+n_c]
        # valid non-nan
        valid=~np.isnan(cseg)
        if valid.sum()<5: continue
        n_ok+=1
        # map each completion token to a semantic segment via character spans
        # build cumulative char offsets
        # We'll assign each completion char to a segment by parsing the JSON
        g=json.loads(completion)
        # get char spans in completion string for: status value, answer (keys+vals), facts, explanation
        spans={}
        def find_span(sub, start=0):
            return completion.find(sub, start)
        # status
        si=completion.find('"status"'); svs=completion.find('"', si+8)
        spans['status']=(si, completion.find('"',svs+1)+1)
        # answer block
        ai=completion.find('"answer"'); aj=completion.find('}', ai)
        # but answer is an object; find the matching brace
        depth=0; end=ai
        for k in range(ai,len(completion)):
            if completion[k]=='{': depth+=1
            elif completion[k]=='}':
                depth-=1
                if depth==0: end=k; break
        spans['answer']=(ai,end+1)
        fi=completion.find('"facts"'); depth=0
        for k in range(fi,len(completion)):
            if completion[k]=='{': depth+=1
            elif completion[k]=='}':
                depth-=1
                if depth==0:
                    spans['facts']=(fi,k); break
        ei=completion.find('"explanation"')
        spans['explanation']=(ei,len(completion))
        def seg_of_char(cpos):
            # priority status,answer,facts,explanation; else json_struct
            for name in ['status','answer','facts','explanation']:
                a,b=spans[name]
                if a<=cpos<=b:
                    # within answer: distinguish key vs val? keep 'answer'
                    return name
            return 'json_struct'
        # char offset of each completion token
        # build char->token mapping
        # use tok to get token char spans
        from tokenizers import decoders
        dec=tok.decoder
        # offset of completion in full char string
        comp_start=len(base)
        # char spans for tokens in completion region
        # get full char offsets
        # encode with offsets
        enc=tok.encode(full, add_special_tokens=False)
        # ids should match roughly
        toks=enc.tokens
        offs=enc.offsets  # char offsets in full
        # completion token region: char offset >= comp_start
        for tok_id,(s,e) in zip(enc.ids, offs):
            if s>=comp_start-2 and s< len(full):
                seg=seg_of_char(s)
                # find matching logprob for this token: position = index of this token in ids
                # ids from base+completion; token index = its position
                # we need the logprob that predicts THIS token = lp at (index-1)
                pass
    return n_ok
print('n_ok', analyze())
```