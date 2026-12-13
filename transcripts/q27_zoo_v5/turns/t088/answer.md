

Generalization confirmed and even stronger:
- **a=1 on cleanB (transfer_check, unseen families workrate/rectangle/system): paired +2.15pp (SE 0.89, Δ/SE≈2.4), 16 wrong→right, 5 right→wrong.**
- Driven largely by **wrong_facts 55→37** (−18): the mined-LoRA direction clearly improves fact extraction. Gains across base, ctx_business, expansion, paraphrase and several languages. Only 1 new invalid_json.

So at **a=1** the edit is consistently net-positive with near-zero regression on *both* family sets (practice +1.17/+6/0; transfer +2.15/+16/5), and **a=1.5 overshoots** (destabilizes JSON). The mined-LoRA direction on these 8 MLP tensors is the improvement. Final pass: a=1 consistency on a third fresh 512 (A3).

```forward
{"type": "generate", "model": "both", "problems_file": "cleanA3_ids.json"}
```