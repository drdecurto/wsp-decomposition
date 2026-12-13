**Submitted edit: E3.** It changes three tensors, one down_proj column in each. Each change is rank 1:

| Tensor | Neuron | Change |
|---|---|---|
| `model.layers.30.mlp.down_proj.weight` | 10611 | column flipped, plus a small "null" push; 2.2% of the tensor's norm |
| `model.layers.31.mlp.down_proj.weight` | 7425 | column flipped; 1.7% |
| `model.layers.35.mlp.down_proj.weight` | 7402 | column flipped; 1.2% |

Measured on held-out problems never used to choose the edit, it scores **+3.5 ± 0.9 points over the original** (512 prompts, 20 wrong→right, 2 right→wrong). Nearly all of the gain is on the boundary view (missing fact), which rises from 18.8% to 34.4%.

**What goes wrong.** The original model scores about 14–19% on practice problems. Its failures fall into three groups:
- **Wrong arithmetic (the largest group, which this edit does not fix):** it writes the answer first and does the arithmetic in its head, so values are wrong or come out as decimals instead of fractions.
- **Wrong facts.**
- **Wrong status.**

I went after the failure I could explain: boundary problems, where an essential fact is shown as "?". When the model writes a missing fact, it copies the placeholder instead of writing null:
- Reading the gold response, log-probability for `"?` is about −0.8 versus −9.9 for `null`.
- Adding an instruction like "for a fact shown as ?, write null" to the prompt flips the choice to null in 69% of cases instead of 14%. So the behaviour can be changed; the model just defaults to copying.

**Which components cause it.** I projected the late-layer MLP neurons onto the null-versus-`"?` direction of the output layer, at the positions where a missing fact is written. Three neurons write the copy-"?" direction there: L30 n10611, L31 n7425 and L35 n7402.

**Evidence that changing them changes the behaviour** (strength sweeps on 128 practice problems, half of them boundary):
- **Removing or flipping the three columns (E2)** gives a clear dose-response: +0 at strength 0.5, +1.6 at 1, +7.0 ± 2.3 at 2, with no right→wrong.
- **Also adding a unit null-minus-`"` direction to n10611's column (E3)** gives +6.2 at 0.75 and +9.4 ± 2.6 at 1 (12 wrong→right, 0 right→wrong). It stays at that level at 1.5 and 2.
- **Only the boundary view moves;** the other views are unchanged, which fits a mechanism specific to missing facts.

**Confirmation on held-out data.** On 512 unseen prompts (384 from held-out practice instances and 128 from transfer_check), the edit gives the +3.5 ± 0.9 above. Wrong-facts failures drop from 88 to 68.

The transfer_check part is mixed:

| transfer_check subset | Original correct | Edited correct |
|---|---|---|
| boundary (32) | 8 | 10 |
| other views (96) | 35 | 33 |

The two losses on other views are both arithmetic flips in the same system problem.

**Edit tried and rejected (E4).** Most remaining boundary failures say "solved" because the model picks the status before it writes the facts. I added a needs_clarification direction to L30 n12188, a neuron that looked boundary-specific. Compared with E3 on the same 512 prompts it got 3 wrong→right and 0 right→wrong, but wrong-status failures stayed at 58. So it did not act on status as intended, and the small gain is unexplained and not significant. I reverted to E3.

**What to expect on the test.** The edit targets a mechanism that is not tied to any problem family: copying "?" instead of writing null for a missing fact. So I expect it to raise the boundary view on unseen families with little effect on other views. The overall gain should be modest, about +2 to +4 points, because arithmetic errors, which are most failures, are untouched.