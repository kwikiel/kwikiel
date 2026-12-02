# Kacper Wikieł

I lead [SlayerLab](https://huggingface.co/SlayerLab), the language model research lab at Fabryka AI, and founded [CodeSOTA](https://codesota.com), a platform for comparing and selecting AI models. My research focuses on how training data and continued pretraining change what small language models can do.

[Lab releases](https://huggingface.co/SlayerLab) · [CodeSOTA](https://codesota.com) · [Email](mailto:k.wikiel@gmail.com)

## Leading SlayerLab

I coordinate contributors working on model training, dataset curation and evaluation. I work across those groups to define experiments, review evidence and bring models, datasets and evaluations together into public releases. The lab publishes intermediate checkpoints and evaluation histories so others can examine how results evolved during training.

[Model and checkpoint catalogue](https://huggingface.co/SlayerLab/models) · [Dataset catalogue](https://huggingface.co/SlayerLab/datasets) · [Slayer1B evaluation history](https://huggingface.co/spaces/SlayerLab/Slayer1B)

## Selected research

### Slayer1B · Continued pretraining and checkpoint evaluation

In the SlayerLab team release, we continued pretraining a Polish–English 1B model from Slayer1B 1.09. The 1.10 release compares the starting and final checkpoints on the same questions and documents where gains in code generation came alongside regressions on other tasks. Intermediate checkpoints make it possible to inspect how those trade-offs developed during training.

[Technical report](https://huggingface.co/SlayerLab/Slayer1B-1.10) · [Checkpoints](https://huggingface.co/SlayerLab/Slayer1B-1.10-checkpoints) · [Evaluation history](https://huggingface.co/spaces/SlayerLab/Slayer1B)

### Slayer149 · Growing and evaluating a 149M language model

We expanded a 122.8M GoLLeM-v5 checkpoint to 149M parameters and continued pretraining on 20B additional tokens. The release includes weights, a PyTorch loader, training metrics and evaluation code with pinned dataset revisions.

[Model card, weights and evaluation code](https://huggingface.co/SlayerLab/Slayer149)

### Polish DynaWord · Corpus curation and provenance

I maintain a Polish-language training corpus with per-record source and license metadata. The v0.2.6 release contains 3.1M documents and 6.65B tokens. My work covers source and license review, corpus curation, validation and reproducible releases.

[Dataset and build workflow](https://huggingface.co/datasets/SlayerLab/polish-dynaword)

## Building CodeSOTA

I founded CodeSOTA to help practitioners choose models for specific tasks. The platform publishes comparisons for work such as OCR and document understanding and offers a routing layer for document, speech and coding tasks.

[CodeSOTA](https://codesota.com)

I also built [ZusWaveBench](https://github.com/kwikiel/ZusWaveBench), a benchmark for Polish administrative, tax and e-government cases. It includes a dataset, design notes, a runner and scoring code.
