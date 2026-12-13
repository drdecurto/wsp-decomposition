# Weight-Space Programming: Harness and Decomposition Controls

Code, task texts, run configurations and programmer transcripts for the paper *What Is an Agent's Weight Edit Worth Beyond the Prompt? Decomposing Weight-Space Programming of a Multilingual LLM*.

Programmer models edit the weights of a target model (Qwen3-8B or Qwen3-14B) through an isolated Python kernel and a fixed budget of forward passes. Every submitted edit is then evaluated on held-out data and decomposed with a set of controls: prompt fix, shams, steering replacement, stacking, and rebuild from report.

## Repository layout

| Folder | Contents |
|---|---|
| `harness/` | Programmer driver (one turn per call; hosted, session and local modes), GPU node dispatcher (paired generation, strength sweeps, teacher-forced reads), isolated CPU kernel, Slurm job scripts, held-out evaluation, and the paired group-bootstrap scorer. |
| `tasks/` | Task texts given to the programmers: main task (blind and zoo arms), MGSM, and Qwen3-14B. |
| `configs/` | Run configurations. API keys are read from files outside the repository and are never included. |
| `controls/` | Programmer-free and diagnostic controls: adapter baseline, shams, steering replacement, prompt variant, AHA-style edit, and budget-matched Frank-Wolfe baselines. |
| `analysis/` | Per-language decomposition, best-of-k selection, claim checks, Theta embedding probe, and run costs. |
| `mgsm/` | Second task: data preparation, strict verifier, and evaluation. |
| `theta/` | Experiments with the Theta weight foundation model. |
| `transcripts/` | One folder per programmer run (50 runs), described below. |

## Transcripts

Each folder in `transcripts/` holds one programmer run:

- `conv_*.json`: the full conversation, split at each 30-turn handoff;
- `turns/`: the prompt and reply of every turn;
- `requests/`: the forward passes the programmer requested;
- `final_answer.md`: the programmer's final report;
- `task.txt` and `config.json`: the task text and run configuration.

Machine-specific paths and account names were replaced with placeholders (`$WSP_ROOT`, `user`, `group`, `the cluster`). An automated scan for paths, hostnames, account names and key patterns was run after scrubbing; the only remaining matches are ordinary words such as "subscription".

## Requirements

- vLLM 0.11.0, PyTorch 2.8.0, transformers 4.57.1, CUDA 12.8
- NumPy 2.2.6, SciPy 1.16.3, Python 3.12.10
- GPU nodes with four NVIDIA H100 (64 GB) each; the job scripts are written for Slurm.

Set `WSP_ROOT` to your working directory before running the scripts.

## Data and models

Model weights and benchmark data are not redistributed. The base models (Qwen3-8B, Qwen3-14B) are available from their publishers, and MGSM can be downloaded with `mgsm/mgsm_prep.py`. The main-task verifier and data generator come from a separate benchmark package (`contrastforge`, MIT), which will be linked after review.

The edits themselves are not included either. They can be reproduced by re-running the code recorded in the transcripts on the base models; for the zoo arm, this requires the LoRA adapters, which can be retrained with the configurations described in the paper's appendix.

## Licence

Code, task texts and transcripts are released under the MIT License (see `LICENSE`). MGSM excerpts quoted in the MGSM transcripts remain under CC BY-SA 4.0.
