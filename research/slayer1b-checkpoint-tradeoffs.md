# Which capabilities changed during Slayer1B continued pretraining?

A reading of Fabryka AI’s published Slayer1B 1.10 checkpoint evaluations.

## Setup

The team compared the 1.09 baseline at update 95,000 with two checkpoints from continued pretraining, at updates 9,530 and 21,450 in the 1.10 run. Part 1 processed about 10B tokens. Part 2 processed about 12.5B tokens and started from the part 1 weights with a fresh optimizer. Evaluation compares checkpoints on the same questions within each benchmark.

## Results

![Pass rates on HumanEval and MBPP and accuracy on BoolQ and HellaSwag at the parent and all 20 evaluated 1.10 checkpoints](../figures/slayer1b-checkpoints.png)

The figure covers every measured checkpoint. The table gives task counts and accuracies at the three points used for the phase comparison. [Figure data and reproduction](slayer1b-figures.md)

| Benchmark | Metric | Baseline | Update 9,530 | Update 21,450 | Final minus update 9,530 |
| --- | --- | ---: | ---: | ---: | ---: |
| HumanEval | Tasks solved / 164 | 0 | 14 | 18 | +4 tasks |
| MBPP | Tasks solved / 257 | 0 | 31 | 47 | +16 tasks |
| BoolQ | Accuracy | 62.51% | 68.53% | 64.68% | −3.85 pp |
| HellaSwag | Length-normalized accuracy | 56.13% | 55.64% | 54.34% | −1.30 pp |

The source reports paired McNemar tests with Holm correction across 29 metrics. The final checkpoint improved on the baseline in both coding benchmarks. Against update 9,530, neither coding increase met the adjusted significance threshold, and both multiple-choice declines did. The release also reports that on held-out tool-call turns with reference history, the model called a tool on 340 of 389 required turns at update 9,530 and 81 of 389 at update 21,450. That metric measures a single decision with given history.

## Follow-up experiment

One hypothesis is that retaining some tool-use examples during part 2 would preserve tool-call decisions. Branch from the same 9,530 weights. In one arm, replace a fixed share of part 2 tokens with tool-use sequences. Hold total tokens, optimizer reset, schedule and evaluation settings fixed across arms. Compare required-call recall and false calls on direct-answer turns at matched token counts. Track HumanEval and MBPP as secondary outcomes and repeat across seeds to estimate training variance.

The published run changes the training mix and continues optimization together, so its checkpoint deltas cannot identify what caused the regressions. The proposed comparison would test the effect of the replay mix under one training recipe.

[Versioned source report](https://huggingface.co/SlayerLab/Slayer1B-1.10/blob/66484bd845ec8a95f1c9735c14e6341248c06768/README.md#results) · [Checkpoint weights](https://huggingface.co/SlayerLab/Slayer1B-1.10-checkpoints) · [Evaluation history](https://huggingface.co/spaces/SlayerLab/Slayer1B)
