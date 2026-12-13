

The robust cross‑family signal (all 4 training families, including random‑data) is the **gate/up projections of mid‑late layers (~20–35)** — the same MLPs my mined edit targets. My current edit raises gold‑logprob +0.4 nat at a=1 but flips nothing under greedy. The decisive question: does **amplifying** this direction (a=2–4) convert into real greedy flips (dose‑response)? That's exactly what a strength sweep answers in one pass. Running it on my 128‑problem file (weighted to original‑wrong, balanced families).

```forward
{"type":"sweep","strengths":[1.0,2.0,3.0,4.0],"problems_file":"sweep1_ids.json"}
```