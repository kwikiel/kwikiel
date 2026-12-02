# Reproducing the Slayer1B checkpoint figures

All three figures use the Fabryka AI catalogue at revision `c01a4e2e6116a152d3c27cda4c0be311dfaac282`. Each dot is a published checkpoint measurement. The horizontal coordinate counts processed training-token positions, including repeated text, along the reported lineage. [Versioned source files](https://huggingface.co/spaces/SlayerLab/Slayer1B/tree/c01a4e2e6116a152d3c27cda4c0be311dfaac282) · [Interactive catalogue](https://huggingface.co/spaces/SlayerLab/Slayer1B)

## Polish science QA

The left panel plots all 157 comparable ARC-Easy-PL measurements from 1.00 through 1.09 against cumulative tokens on a logarithmic axis. It groups releases as in the catalogue. Both 1.08b markers sit at 24.194B tokens. The reasoning-data arm scored 46.17% and the Polish-text control scored 45.92%. Both branched from 1.07. [Historical measurements](https://huggingface.co/spaces/SlayerLab/Slayer1B/blob/c01a4e2e6116a152d3c27cda4c0be311dfaac282/scores-history-109.csv) · [Experimental arms](https://huggingface.co/spaces/SlayerLab/Slayer1B/blob/c01a4e2e6116a152d3c27cda4c0be311dfaac282/experiment-108b.json)

The right panel resets the horizontal axis to zero at the last 1.09 checkpoint (update 95,000, 124.818B cumulative tokens) and changes to a linear scale. The 20 measurements of 1.10 and seven of the earlier 1.10b-NC variant form two branches. The final 1.10 checkpoint is at 147.310B cumulative tokens. Each panel has its own accuracy scale. [Continuation measurements](https://huggingface.co/spaces/SlayerLab/Slayer1B/blob/c01a4e2e6116a152d3c27cda4c0be311dfaac282/scores-history-110.csv)

## Nine benchmarks

The open point is the 1.08 parent. The 19 filled points are 1.09 evaluations every 5,000 updates. Each panel reports the arithmetic difference between the first and last 1.09 scores. The public protocol specifies plain accuracy (`acc`) or length-normalized accuracy (`acc_norm`) per task. The intervals use the catalogue's binomial approximation, **p ± 1.96√[p(1−p)/n]**, with the test-set size for that task. They describe uncertainty at one checkpoint. Estimating uncertainty in a change requires paired answers. [Scores](https://huggingface.co/spaces/SlayerLab/Slayer1B/blob/c01a4e2e6116a152d3c27cda4c0be311dfaac282/scores-track9-108-109.csv) · [Metric definitions and sample sizes](https://huggingface.co/spaces/SlayerLab/Slayer1B/blob/c01a4e2e6116a152d3c27cda4c0be311dfaac282/katalog_wydan.py)

On 3 December 2026, 170 of 171 scores for 1.09 agreed to two decimals between the pinned catalogue and the public Track API. For WinoGrande at update 50,000, the catalogue records 56.99% and Track records 56.98%. The figure uses the pinned catalogue throughout. [Track run](https://track.fabryka.ai/run/71cf98ec-7c60-54a8-ac47-0ea7a23f573a)

## Stage-by-stage results for 1.10

The four-panel figure in the checkpoint note uses the paired evaluation panel for the parent and all 20 checkpoints. The two coding curves show the percentage of tasks solved. The other panels use BoolQ accuracy and HellaSwag length-normalized accuracy. The vertical line marks the end of stage one at update 9,530. [Panel scores and paired comparisons](https://huggingface.co/spaces/SlayerLab/Slayer1B/blob/c01a4e2e6116a152d3c27cda4c0be311dfaac282/scores-110-panel.csv) · [Training run](https://track.fabryka.ai/run/8f40100b-93b7-588b-9cdc-12ee6f1e0a70)

## Rebuild

From the repository root, install Matplotlib (`python3 -m pip install matplotlib==3.10.8`) and run `python3 research/plot_checkpoints.py`. Adding `--check-track` compares the nine frozen 1.09 series against the current public run and prints any differences. [Figure code](plot_checkpoints.py)
