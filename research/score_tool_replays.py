"""Rescore published Slayer1B tool replays. Run with Python 3, without model weights."""

import json
from urllib.request import urlopen

REVISION = "c4170ff925ac2deb7de433173909b4b4c4b09306"
RELEASE = f"https://huggingface.co/SlayerLab/Slayer1B-1.09-Instruct-26.11/resolve/{REVISION}"
FILES = {"Base": "base_95000", "E1": "sft_step592", "E2": "sft_step601", "E3": "sft_step1605"}


def load_replays(filename):
    with urlopen(f"{RELEASE}/training/results/{filename}.json", timeout=30) as response:
        rows = json.load(response)["results"]["tool_replay"]
    if not rows:
        raise ValueError(f"{filename} contains no tool replays")
    indexed = {}
    for row in rows:
        key = row["id"]
        if key in indexed:
            raise ValueError(f"Duplicate replay ID in {filename}: {key}")
        for field in ("ok", "valid_call", "required_args", "same_tool_as_reference"):
            if type(row[field]) is not bool:
                raise ValueError(f"Expected a boolean for {key}/{field}")
        if row["ok"] != (row["valid_call"] and row["required_args"]):
            raise ValueError(f"Scorer flags disagree for {key}")
        indexed[key] = row
    return indexed


def counts(rows):
    passed = sum(r["ok"] for r in rows)
    matched = sum(r["ok"] and r["same_tool_as_reference"] for r in rows)
    return {"n": len(rows), "call_pass": passed, "call_pass_and_reference_first": matched,
            "call_pass_but_different_first": passed - matched}


def main():
    runs = {run: load_replays(filename) for run, filename in FILES.items()}
    for run, rows in runs.items():
        if rows.keys() != runs["Base"].keys():
            raise ValueError(f"{run} and the base have different replay IDs")

    matched_ids = {run: {key for key, r in rows.items() if r["ok"] and r["same_tool_as_reference"]}
                   for run, rows in runs.items()}
    e2, e3 = matched_ids["E2"], matched_ids["E3"]
    paired = {"both_pass": len(e2 & e3), "new_pass": len(e3 - e2),
              "new_fail": len(e2 - e3), "both_fail": len(runs["Base"]) - len(e2 | e3)}
    # The prefix before the final hyphen is the source dataset in the released item ID.
    by_source = {}
    for key, row in runs["E3"].items():
        source = key.rsplit("-", 1)[0]
        by_source.setdefault(source, []).append(row)
    result = {
        "source_revision": REVISION,
        "runs": {run: counts(list(rows.values())) for run, rows in runs.items()},
        "E2_to_E3_reference_first": paired,
        "E3_by_dataset": {source: counts(rows) for source, rows in sorted(by_source.items())},
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
