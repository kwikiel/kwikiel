# Kacper Wikieł

I lead language model research at [Fabryka AI](https://huggingface.co/SlayerLab) and founded [CodeSOTA](https://codesota.com), a platform for comparing and selecting AI models. My research focuses on how training data and continued pretraining change what small language models can do.

[Research note: Slayer1B checkpoint trade-offs](research/slayer1b-checkpoint-tradeoffs.md) · [Lab releases](https://huggingface.co/SlayerLab) · [CodeSOTA](https://codesota.com) · [Email](mailto:k.wikiel@gmail.com)

## Leading research at Fabryka AI

I lead teams of 10+ people at Fabryka AI, including the data and benchmarking teams. I set research priorities, coordinate contributors, review experimental evidence and bring training, data and evaluation work together into public releases. The lab publishes intermediate checkpoints and evaluation histories so others can examine how results evolved during training.

[Model and checkpoint catalogue](https://huggingface.co/SlayerLab/models) · [Dataset catalogue](https://huggingface.co/SlayerLab/datasets) · [Slayer1B evaluation history](https://huggingface.co/spaces/SlayerLab/Slayer1B)

## Selected research

### Slayer1B · Continued pretraining and checkpoint evaluation

In the Fabryka AI team release, we continued pretraining a Polish–English 1B model from Slayer1B 1.09. The 1.10 release compares the starting and final checkpoints on the same questions and documents where gains in code generation came alongside regressions on other tasks. Intermediate checkpoints make it possible to inspect how those trade-offs developed during training.

![Two plots showing coding tasks solved increasing and BoolQ and normalized HellaSwag accuracy across three checkpoints.](figures/slayer1b-checkpoints.png)

HumanEval rose from 0 to 18 of 164 tasks solved and MBPP from 0 to 47 of 257. Between updates 9,530 and 21,450, BoolQ fell from 68.53% to 64.68% and normalized HellaSwag accuracy from 55.64% to 54.34%. Both declines were significant in the paired tests after Holm correction reported by the team. The horizontal axis shows checkpoint order.

[Research note](research/slayer1b-checkpoint-tradeoffs.md) · [Source results table](https://huggingface.co/SlayerLab/Slayer1B-1.10/blob/66484bd845ec8a95f1c9735c14e6341248c06768/README.md#results) · [Technical report](https://huggingface.co/SlayerLab/Slayer1B-1.10) · [Checkpoints](https://huggingface.co/SlayerLab/Slayer1B-1.10-checkpoints) · [Evaluation history](https://huggingface.co/spaces/SlayerLab/Slayer1B)

### Slayer149 · Growing and evaluating a 149M language model

We expanded a 122.8M GoLLeM-v5 checkpoint to 149M parameters and continued pretraining on 20B additional tokens. The release includes weights, a PyTorch loader, training metrics and evaluation code with pinned dataset revisions.

![Slayer149 logged training loss and its 101-point rolling mean by additional training tokens.](figures/slayer149-loss.png)

The curve shows training loss from the released log, with a centered mean over 101 logged points. Held-out evaluation is reported in the model card.

[Source training log](https://huggingface.co/SlayerLab/Slayer149/blob/7857dd28ec052cd943edcdc1f9e35f7b21dc4f3e/training_metrics.jsonl) · [Model card, weights and evaluation code](https://huggingface.co/SlayerLab/Slayer149)

## Hands-on research and engineering

### Polish DynaWord · Corpus maintainer and paper co-author

I maintain the Polish DynaWord training corpus, with hands-on work in source and license review, corpus curation, validation and reproducible releases. I co-author the accompanying manuscript with the dataset team. The public v0.2.6 release contains 3.1M documents and 6.65B tokens.

[Dataset, build workflow and contributor credits](https://huggingface.co/datasets/SlayerLab/polish-dynaword)

### ZusWaveBench · Benchmark design and implementation

I built a benchmark for Polish administrative, tax and e-government cases. The public repository includes the dataset, design notes, runner and scoring code.

[ZusWaveBench](https://github.com/kwikiel/ZusWaveBench)

## Building CodeSOTA

I founded CodeSOTA to help practitioners choose models for specific tasks. The platform publishes comparisons for work such as OCR and document understanding and offers a routing layer for document, speech and coding tasks.

[CodeSOTA](https://codesota.com)
