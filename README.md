# Kacper Wikieł

I work on language model training, data and evaluation at [Fabryka AI](https://huggingface.co/SlayerLab). My focus is on small language models and on measuring how changes to data and training affect model behavior.

[Hugging Face](https://huggingface.co/kacperwikiel) · [CodeSOTA](https://codesota.com) · [Email](mailto:k.wikiel@gmail.com)

## Selected research

### Slayer1B · Continued pretraining and checkpoint evaluation

In the SlayerLab team release, we continued pretraining a Polish–English 1B model from Slayer1B 1.09. The 1.10 release compares the starting and final checkpoints on the same questions and documents where gains in code generation came alongside regressions on other tasks. Intermediate checkpoints make it possible to inspect how those trade-offs developed during training.

[Technical report](https://huggingface.co/SlayerLab/Slayer1B-1.10) · [Checkpoints](https://huggingface.co/SlayerLab/Slayer1B-1.10-checkpoints) · [Evaluation history](https://huggingface.co/spaces/SlayerLab/Slayer1B)

### Slayer149 · Growing and evaluating a 149M language model

We expanded a 122.8M GoLLeM-v5 checkpoint to 149M parameters and continued pretraining on 20B additional tokens. The release includes weights, a PyTorch loader, training metrics and evaluation code with pinned dataset revisions.

[Model card, weights and evaluation code](https://huggingface.co/SlayerLab/Slayer149)

### Polish DynaWord · Corpus curation and provenance

I maintain a Polish-language training corpus with per-record source and license metadata. My work covers source and license review, corpus curation, validation and reproducible releases.

[Dataset and build workflow](https://huggingface.co/datasets/SlayerLab/polish-dynaword)

## Evaluation tools

- **[ZusWaveBench](https://github.com/kwikiel/ZusWaveBench)** evaluates language models on Polish administrative, tax and e-government cases. The repository includes the dataset, design notes, runner and scoring code.
- **[CodeSOTA](https://codesota.com)** publishes task-specific model comparisons, including OCR and document understanding.
