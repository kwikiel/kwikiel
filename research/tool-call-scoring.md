# What does a passing tool call actually tell us?

In Fabryka AI’s Slayer1B 1.09 Instruct evaluation, the E3 model passed the replay scorer on 356 of 385 items (92.5%). Requiring the first function name to match the reference as well gives 288 passes (74.8%). The 17.7 percentage point gap comes entirely from how the same outputs are scored.

## Study design

The source release contains per-item evaluations of the 1.09 base model at update 95,000 and three separate supervised fine-tuning runs, E1, E2 and E3. All three started from those base weights. Aleksander Ogrodzki authored the Instruct release and Arkadiusz Słota authored the base model. This analysis joins the archived results by replay ID and recomputes two scores. [Model and training recipes](https://huggingface.co/SlayerLab/Slayer1B-1.09-Instruct-26.11/blob/c4170ff925ac2deb7de433173909b4b4c4b09306/README.md)

1. **Declared call with required keys.** The original scorer requires at least one parsed call, a declared tool name for every call, all required argument keys, and a clean parse. It records this as `ok`.
2. **Also matches the first reference tool.** This score requires both `ok` and `same_tool_as_reference`. The latter tests the first predicted function name against the first reference function name. Argument values, subsequent tool choices and task completion are separate questions. A different first tool can still be useful. [Original replay scorer](https://huggingface.co/SlayerLab/Slayer1B-1.09-Instruct-26.11/blob/c4170ff925ac2deb7de433173909b4b4c4b09306/training/code/evals.py#L77)

## Results on the same 385 items

| Model | Declared call with required keys | Also matches first reference tool | Passes with a different first tool |
| --- | ---: | ---: | ---: |
| 1.09 base | 0 | 0 | 0 |
| SFT E1 | 305 | 196 | 109 |
| SFT E2 | 307 | 199 | 108 |
| SFT E3 | 356 | 288 | 68 |

The change from E2 to E3 looks different at item level. Under the reference-matching score, **101** items went from fail to pass and **12** went from pass to fail. The other 272 kept their outcome (187 passes and 85 failures). The runs differed in their data, schedule and training budget, so this comparison measures the combined difference between the two recipes.

For E3, the 68 calls that passed with a different first tool included 44 of 213 Nemotron SFT Agentic v2 items, 18 of 135 Nemotron Agentic v1 items and 6 of 37 Toucan items. An execution-based follow-up could test whether alternative tool choices produce the requested result. That would address an ambiguity the reference-name check leaves open.

## Reproduce the counts

From the repository root, run `python3 research/score_tool_replays.py`. The script downloads the four public result files at a fixed revision, verifies that their replay IDs match and prints the counts. It uses the Python standard library and runs on a CPU. [Scoring script](score_tool_replays.py) · [Archived item results](https://huggingface.co/SlayerLab/Slayer1B-1.09-Instruct-26.11/tree/c4170ff925ac2deb7de433173909b4b4c4b09306/training/results)
