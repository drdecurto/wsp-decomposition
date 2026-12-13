**I'm submitting no edit: the edited folder is empty, so the original model is what gets evaluated.**

The transfer check went against the edit. On 512 problems from families I hadn't tuned on, accuracy fell from 40.8% to 39.5%, a change of −1.4 ± 2.2 points (61 wrong→right, 68 right→wrong).

Behind that small net loss is real damage:
- **Boundary view:** accuracy fell from 37% to 10%. These are the problems where a fact is missing and the model should answer needs_clarification.
- **Wrong keys:** responses with the wrong set of keys went from 0 to 48. The model often left out the `answer` key, which must still be `{}` when nothing is solved.
- **Practice families:** the gain was only +1.8 ± 1.2 points on held-out problems, not clearly beyond noise.

The test uses yet other families, so the transfer result is the better guide. I had said I would drop the edit if this check came out negative, and it did.

**What the edit was:** a rank-1 change to one tensor, `model.layers.35.mlp.down_proj.weight`, 4.6% of its size. It does what I intended mechanically. It detects the slot right after `"status": ...,` and pushes the next key from `answer` to `facts`. The strength sweep showed a clean dose-response: facts-first responses went from 0 to 126 of 128.

**Why reordering wasn't enough:** the original model fails on practice problems mainly because it writes the answer before any working and gives decimals instead of exact fractions. Telling it in the prompt to put facts, then explanation, then answer, with exact fractions, raised accuracy from 13% to 51%. Moving the keys by weight edit did not make it actually work through the problem. The explanation stayed shallow, the answers stayed decimal, and new key errors appeared, so the gain on practice families was small and it hurt on new families.

**Also tried and dropped, all with no gain beyond noise:**
- **E1:** the consensus of the zoo adapters on all layer-35 tensors plus the layer-34 down_proj.
- **E2:** a rank-1 steering edit at layer 12 built from the difference between plain and instructed prompts.
- **E4:** a second component meant to fix the missing `answer` key. It did not reduce those errors.

Findings and measurements are in `notes.md`, and a copy of the dropped edit is in `best_1/`.