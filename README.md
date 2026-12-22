# Kacper Wikieł

I build language models and test where they fail.

Founder of [Fabryka AI](https://fabryka.ai) and [CodeSOTA](https://www.codesota.com/). Previously an ML engineer at Apple. I lead Fabryka’s data and benchmarking teams of 10+ people in Warsaw, Poland.

[Models & datasets](https://huggingface.co/SlayerLab) · [Research notes](research/) · [LinkedIn](https://www.linkedin.com/in/kacper-wikiel/) · [Email](mailto:k.wikiel@gmail.com)

## From 32M to 1B parameters in 77 days

| 2026 | What we built at Fabryka AI |
| --- | --- |
| [Sep 17](https://www.linkedin.com/feed/update/urn%3Ali%3Ashare%3A7506313913601359873) | **32M** · We trained a series of small models from scratch, starting at 8M and doubling twice. |
| [Oct 13](https://www.linkedin.com/feed/update/urn%3Ali%3Ashare%3A7515753357123280896) | **149M** · Slayer149-ARC debuted at **#1 in Overall and Efficiency** on Glint Tiny-ML for models up to 150M parameters. |
| Dec 3 | **1B** · We had built an experimental [Slayer1B](https://huggingface.co/spaces/SlayerLab/Slayer1B). |

Those 77 days are the time between milestones. Here’s what changed when we measured quality.

## Research you can check

**71% lower character error rate on Polish OCR.** I fine-tuned PaddleOCR-VL on 10,000 synthetic document images. On the release test set, character error rate fell from **5.58% to 1.60%**. Exact matches rose just two points, from 74% to 76%. [Try RysOCR →](https://huggingface.co/kacperwikiel/RysOCR)

**92.5% or 74.8%? Same model, same 385 outputs.** I rescored archived Slayer1B tool calls. The E3 model passed 356 checks for declared tools and required keys. Only 288 also matched the reference’s first function. [Reproduce the scores →](research/tool-call-scoring.md)

**157 checkpoint measurements.** We tracked Slayer1B as its Polish science QA accuracy rose from **27.19% to 50.21%** on ARC-Easy-PL. Other tasks told a different story. [Explore the training curves →](https://huggingface.co/spaces/SlayerLab/Slayer1B)

## What I build for other people

- **[CodeSOTA](https://www.codesota.com/)** reached [40,000 monthly unique visitors](https://www.linkedin.com/feed/update/urn%3Ali%3Ashare%3A7511389992167055363). I built it to help developers compare model quality against the cost of their own workload. [Try the OCR selection API](https://www.codesota.com/api/pareto-router?task=document-ocr&objective=balanced&limit=3).
- **[Polish DynaWord](https://huggingface.co/datasets/SlayerLab/polish-dynaword)** brings together 3.1M documents from 27 sources in v0.2.6. I maintain the corpus and review source licenses with the team.
- **[Fabryka AI](https://fabryka.ai)** has grown into a community of 580 people on Discord. We share experiments in training, evaluation and efficient inference.

## Where do GPT or Claude fall short?

Too many mistakes? Too slow? Too expensive? I’m looking for real tasks where today’s models fall short.

**[Tell me about one →](mailto:k.wikiel@gmail.com?subject=Fabryka%20AI%20challenge)** What’s the task, what goes wrong, and what would count as success? A short description is enough. Please leave out customer data, files and private prompts.

<details>
<summary><strong>Research notebook · training curves, methods and contributor credits</strong></summary>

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

</details>
