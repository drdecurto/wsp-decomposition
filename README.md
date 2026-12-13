# Weight-space programming harness and decomposition controls (anonymised for review)
harness/  programmer driver (one turn per call; OpenAI-compatible, session/bridge and local modes), GPU node dispatcher (paired generation,
          sweeps, teacher-forced reads), isolated CPU kernel, Slurm job scripts, held-out evaluation, paired group-bootstrap scorer.
tasks/    task texts given to programmers (main task blind/zoo, MGSM, 14B).
configs/  run configurations (API keys are read from files outside the release; never included).
controls/ programmer-free and diagnostic controls: adapter baseline, shams, steering replacement, prompt variant, AHA-style edit,
          budget-matched Frank-Wolfe baselines.
analysis/ per-language decomposition, best-of-k selection, claim checks, Theta embedding probe, run costs.
mgsm/     second task: data preparation, strict verifier, evaluation.
theta/    Theta (weight foundation model) experiments.
Set WSP_ROOT to your working directory; data and model weights are not redistributed (see paper).
transcripts/ one folder per programmer run (50 runs): conversation files (conv_*.json), per-turn prompts and replies (turns/),
          forward-pass requests (requests/), final reports (final_answer.md), task text and run configuration.
          Machine-specific paths and account names were replaced ($WSP_ROOT, user, group, the cluster).
Dependency: the main-task verifier and data generator come from a separate benchmark package (contrastforge), released
          under MIT and cited anonymously in the paper; it will be linked after review.
Licence note: code, task texts and transcripts are MIT; MGSM excerpts quoted in the MGSM transcripts remain under CC BY-SA 4.0.
No model weights are included: edits can be reproduced by re-running the code recorded in the transcripts on the base models
          (zoo arm: on adapters retrained with the configurations described in the paper's appendix).
Software: vLLM 0.11.0, PyTorch 2.8.0, transformers 4.57.1, CUDA 12.8, NumPy 2.2.6, SciPy 1.16.3, Python 3.12.10.
Scrub check: an automated scan for machine paths, hostnames, account names and key patterns ran on transcripts/ after the
          second pass; the only remaining matches are ordinary words (e.g. "subscription", "subscriptable").
