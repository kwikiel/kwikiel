# Kacper Wikieł

I lead language model research at Fabryka AI, where I run data and benchmarking teams of 10+ people. I fine-tune models for Polish language tasks and study how instruction tuning changes tool use. I also founded **CodeSOTA**, a model-selection platform that has reached **about 40,000 unique users**.

[Tool-use evaluation on 385 replays](research/tool-call-scoring.md) · [My Qwen3.5-27B adapter](https://huggingface.co/kacperwikiel/slayer-v48-qwen3.5-27b) · [Fabryka AI releases](https://huggingface.co/SlayerLab) · [CodeSOTA](https://www.codesota.com/) · [Email](mailto:k.wikiel@gmail.com)

## Measuring Slayer1B through training

Our bilingual 1B model’s Polish science QA accuracy rose from **27.19% at 0.16B training tokens** to **50.21% at 124.82B**. The first panel follows 157 checkpoint measurements across releases 1.00–1.09. The diamond and square are the two 1.08b experimental arms, measured at the same token count. The second panel follows both continuations from the final 1.09 weights.

[![ARC-Easy-PL accuracy over the history of Slayer1B. The two 1.08b arms are marked separately. The 1.10 continuation finishes at 50.76% after 22.49B additional tokens.](figures/slayer1b-history.png)](https://slayerlab-slayer1b.static.hf.space/index.html#results)

[Interactive checkpoint explorer](https://huggingface.co/spaces/SlayerLab/Slayer1B) · [Fabryka Track run](https://track.fabryka.ai/run/71cf98ec-7c60-54a8-ac47-0ea7a23f573a) · [Data and figure code](research/slayer1b-figures.md)

The English HellaSwag score gained **9.60 percentage points** from the first to the last 1.09 checkpoint. Polish MMLU gained **0.90 points**, finishing at **25.00%** on a four-choice test. We evaluated both at the same 19 checkpoints. Each panel below labels its scoring rule. Shading gives approximate pointwise 95% intervals over test items.

[![Nine benchmark histories for the 1.08 parent and 19 checkpoints of 1.09, including ARC-Challenge, HellaSwag, PIQA and six other English and Polish evaluations.](figures/slayer1b-nine-benchmarks.png)](https://slayerlab-slayer1b.static.hf.space/index.html#track9)

The 1.10 run exposed a different trade-off. From update 9,530 to 21,450, MBPP rose from 31 to 47 solved tasks while BoolQ fell from 68.53% to 64.68%. The team’s paired analysis found the BoolQ decline significant after correction. The MBPP increase over that interval was inconclusive. [Four curves across all 20 checkpoints, paired tests and proposed ablation](research/slayer1b-checkpoint-tradeoffs.md)

## Post-training and evaluation

**What counts as a successful tool call?** A scoring script in this repository evaluates three instruction-tuned models and their common base on the same 385 archived replays. The base passed the call checks on zero items. For the E3 model, 356 outputs (92.5%) used declared tools and supplied their required keys. For 288 (74.8%), the first function also matched the reference. That difference matters when a team uses a leaderboard to choose a model for tool routing. [Methods, baseline and three SFT runs](research/tool-call-scoring.md) · [Reproduce the scores](research/score_tool_replays.py)

**Qwen3.5-27B adapters for Polish.** I released rank-32 LoRA adapters and compared v31 with v48 on a local Open PL proxy. On the in-domain PolEmo sentiment task, multiple-choice accuracy rose from 88.0% to 90.0%, while exact match on generated labels fell from 88.5% to 83.5%. The scoring format changed which adapter came out ahead. [Adapter](https://huggingface.co/kacperwikiel/slayer-v48-qwen3.5-27b) · [All 38 metric comparisons](https://huggingface.co/kacperwikiel/slayer-v48-qwen3.5-27b/blob/3f46ed006b5f0f34c6953e0db5c134b8e2021c4d/eval/compare_vs_v31_broad_closed200.json)

**RysOCR.** I fine-tuned PaddleOCR-VL with a rank-16 LoRA on 10,000 synthetic Polish document images. On the Polish test set used for the release, character error rate fell from 5.58% to 1.60%, while exact match rose from 74% to 76%. [Adapter and evaluation](https://huggingface.co/kacperwikiel/RysOCR)

## Research leadership at Fabryka AI

I set research priorities for the data and benchmarking teams and coordinate their work on public releases. For **Polish DynaWord**, I maintain the corpus, review source licenses and validate releases. Our team added 12 sources and withdrew five in v0.2.6. That release contains **3.1M documents from 27 sources** and an estimated **6.65B tokens** using the cl100k proxy. I am first author on the six-author manuscript in preparation. [Dataset, release history and contributor credits](https://huggingface.co/datasets/SlayerLab/polish-dynaword)

- **Slayer149.** Our team expanded a 122.8M GoLLeM-v5 checkpoint to 149M parameters and continued pretraining for 20B tokens. [Training loss curve](figures/slayer149-loss.png) · [Weights, training log and evaluation code](https://huggingface.co/SlayerLab/Slayer149)
- **ZusWaveBench.** I built a benchmark for Polish administrative, tax and e-government cases. It tests whether a model identifies the relevant institution, action and remedy. [Dataset, design notes and scorer](https://github.com/kwikiel/ZusWaveBench)

## Building CodeSOTA

I built CodeSOTA to help teams choose a model that fits their workload and budget. For example, a developer choosing OCR for invoices can inspect the quality evidence and cost assumptions behind a shortlist, then retrieve the recommendations through the API. I maintain the benchmark registry and its evaluation methodology. [CodeSOTA](https://www.codesota.com/) · [Try the OCR selection API](https://www.codesota.com/api/pareto-router?task=document-ocr&objective=balanced&limit=3) · [How the registry works](https://www.codesota.com/about)
