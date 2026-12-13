Very close! Clearly almost exact method. Differences likely due to projection algorithm variations (mean deltas SVD stack?) Rank8 energy my results 82.65-91.7, report says ~90-96% single-seed energy. Actually if projection minimizes each seed delta mean? My rels within 0.3%-1.3% target except 29 0.7%. Potential method using normalized consensus directions? Should uncover exact. Target ratios vs mine:
L1 target 1.743 vs 1.760811 ratio .989888
L2 1.571 vs1.588706 .988854
17 1.461 vs1.460556 1.000303
18 1.287 vs1.274011 1.010195
25 1.402 vs1.403392 .999003
29 1.224 vs1.215065 1.007353
30 1.336 vs1.326374 1.007258
35 1.165 vs1.165501 .99957.
Pattern first two ~1.1% lower, middle varied. Perhaps base model original tensors bf16 vs mine load_original same. Rounding report to 3 decimals so differences meaningful. Different consensus construction possibly concatenating full deltas then rank8 left SVD, not LoRA factor concatenation. My F stack spans outputs but top directions of stacked product M weighting by seed input covariance. Full-delta SVD top left should equivalent M? Full D each=B A, concatenating D horizontally impossible different A rows but same 4096 columns yes all same input dimension. Deltas each B(16) @ A(16). Stacking six full deltas F? [B0...B5] and R0...R5] as done, F R product gives sum B A exactly, M includes Rf@R where QR of F: rank left singular of F R has same singular values and left vectors as full stacked deltas. Yes equivalent. My top8 capturing 82-92% of seed0 delta energy. Report "roughly 90-96%" perhaps excluding perhaps six mined mixed + extra adapters v3? Could be different algorithm "projected onto output directions reproduced across three mined-data seeds and three mixed-recipe seeds" could compute intersection via aligning seed-wise top8 subspaces, or normalized per-seed deltas.

Near-exact percentages strongly support stacked top8 projection but slight differences from using normalized per-adapter deltas before stacking(each seed scaled to unit Frobenius) or using QR vs SVD full? I need explore variants efficient.

Possibilities:
1 consensus top8 of row-space? "output directions" definitely left.
2 build C=[D_mined/||D_mined||, ...] normalized to equal weight before SVD. This changes U and projection, likely metrics within few percent. Rank8 energy potentially higher/lower. Many systematic implementations normalize each delta to prevent magnitude dominance. Compute variations via full stacked M rows scaled. Since F concatenation QR fixed and M=Rf@R (96 x 4096), row groups each 16 correspond seed. Weighting each full delta by factor scales its corresponding 16 rows of M. Easy compute weighted SVD from cached? I didn't cache M and factors. Can recompute targets once all variants. Should memory okay. Variants:
- raw six (mine)
- unit Frobenius each (M row group scaled by 1/norm(Mgroup)): consensus of equally weighted deltas.
- unit per seed relative to first? Perhaps normalize B/A?
- use only SVD of average Gram matrix D_i^T D_i / n same raw stack.
- use average left top singular vectors? Suppose for each seed get top8 output dirs U_i; collect U_i (6x8=48), SVD to 8 consensus dirs. This is "directions reproduced across seeds": subspace consensus of individually top8 directions. Then project v2_mined full delta. Retained energy perhaps around 90-96? Metrics? I can compute. Different ranks per seed perhaps top16 full LoRA output spaces consensus -> my method equivalent? My F all 96 full LoRA B column spaces but M weighting rows by A. Stacking per-seed top8 dirs differs.
- average of projection matrices across seed top-r directions then eig top8; equivalent stack U_i and SVD equal weights. If individual top8 by SVD D_i. Rank 8 consensus. Base energy perhaps 88-95%.
- CBD (common Basis decomposition) across full adapter B bases? B columns not normalized? Scale LoRA alpha and B/A conventions. Use output left singular per seed.

Should determine report target to high precision. I can run variants print norms and energy compare targets. Cost ~1.5 sec each surprisingly quick due optimized. Can run multiple methods for 8 targets ~ perhaps 10 sec. Shoulduse torch / numpy. Don't save yet. Compute methods:
raw (already)
unitFro
top8_each_equal
top16? Individual adapter deltas rank16 so top16 = full output spaces (F stack without weighting by A? Weighted directions? If stack U_i unweighted after per-seed SVD rank16 = B row orthonormalized output space; equal per dirs); raw top8 (mine)
per-seed top4 etc perhaps rank? "rank-8-per-tensor" final rank not per seed.
Top directions reproduced: mean six adapter deltas? Average deltas then best rank8 approximation. Since seeds share output dirs but noise cancels, consensus mean D then rank8 via SVD. Project base delta? If take rank8 of mean, target perhaps different. Report "changes derived from v2_mined, projected onto output directions reproduced..." means final projection of v2_mined likely, not mean consensus. But test norm alternatives.
- mean delta rank8 (no projection base). Could be close and energy perhaps not definable "retained single-seed delta energy" can compute projection energy only. My rank8 energy 82-92 below 90-96; per-seed top8 consensus perhaps could be 90-96? I'll calculate.

Could be left singular of stacked normalized per-seed full deltas, with energy values 90-96? My base_energy layer18 84.5, l29 82.65 far below. Should probably have normalization improves. Top rank8 relative energy of v2_mined own SVD would naturally >90-96? Individually base rank8 energy perhaps compute perhaps 93-97? They claim consensus projection retains 90-96 suggests U close to own top8. My raw weights heavily dominated first singular (seed42 stronger than other seeds), can bias away and energy lower. Normalized per seed may improve? Mean top8 subspace likely better represent base seed. I'll compute.