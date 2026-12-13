Key finding: the adapters' trained output order is **facts → explanation → status → answer**, so the explanation comes before the answer. The late MLPs carry that key order (facts-first appears in 74/128 at 3×). Pushed hard, though, they break the JSON, and the correctness gains must come from elsewhere in the adapter.

This agrees with my prompt experiment: deriving before answering is what helps (37.5% vs 10.6%). So the repair I want is a precise flip of only the first key, `status` → `explanation`. It needs about 35–40 logits at that slot and nothing at later key slots. Neuron 2688 also fires at later slots, so I need per-token activations to find units selective for the first slot. I'll spend one teacher-forced pass on that (16 texts, all positions).

```python
# Hypothesis: per-token MLP acts on full responses will reveal units firing only at the FIRST key slot (not later key slots); build 16 items: 8 orig responses, 8 explanation-first responses
G4o=pd.read_json('gen_4_original.jsonl',lines=True)
o8=G4o.sample(8,random_state=0)
e8=G2[G2.start=='brace_expl'].sample(8,random_state=0)
items=[{'id':r.id,'completion':r.response} for _,r in o8.iterrows()]+[{'id':r.id,'completion':r.response} for _,r in e8.iterrows()]
json.dump(items,open('tf6_items.json','w'))
print([len(tok.encode(i['completion']).ids) for i in items])
```