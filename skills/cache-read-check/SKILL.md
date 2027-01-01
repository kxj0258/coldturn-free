---
name: cache-read-check
description: Check the share of input tokens read from cache in Claude Code or Codex. Use when someone gives per-request counters or asks why a cache percentage exceeds 100% or disagrees with a dashboard.
---

# Check cache reads from counters

Work from the numeric counters the user supplies. If the client or required counts are missing, ask for those fields only. Leave session files, transcripts, identifiers and credentials out of the request. Numbers pasted into chat are visible to the chat provider. For a local calculation, offer the command below with synthetic data for the user to replace privately.

## Pick a denominator

| Source | Total input | Cache reads |
| --- | --- | --- |
| Claude Code message usage | `input_tokens` + `cache_read_input_tokens` + `cache_creation_input_tokens` | `cache_read_input_tokens` |
| Codex per-request usage | `input_tokens` | `cached_input_tokens` |

For Claude, use the cache creation total once. If only the breakdown is available, add the 5-minute and 1-hour write counts when both are present. For Codex use a single request's usage, such as `last_token_usage`, and exclude cumulative session totals. Exclude output tokens from both denominators.

Check that each count is a nonnegative integer. Missing means unknown, even for cache writes. A zero total makes the percentage undefined. If Codex reads exceed total input, flag inconsistent data. Do not cap the result at 100%.

## Calculate and explain

Report total input, reads, input outside the cache (total minus reads), and read share (100 × reads / total). In Claude, the outside-cache count includes new writes. Keep full precision until displaying percentages.

For several distinct, complete requests, give the per-request figures and, when useful, the pooled share from summed reads divided by summed input. Do not merge duplicate streaming snapshots. If distinct requests cannot be identified or a required field is missing, leave the overall result open and explain why.

A change in read share alone cannot establish cache expiry, context equivalence, subscription usage or a billing error.

## Optional local check

Run [scripts/read_rate.py](scripts/read_rate.py) with Python 3.8+ from the skill directory. Pass only validated digits separated by commas in each tuple. The script needs no extra packages, input files or network access.

```text
python scripts/read_rate.py claude 600,9000,400 100,0,0
python scripts/read_rate.py codex 10000,9000 100,0
```

The Claude order is input, reads, writes. The Codex order is total input, reads. Each example gives 90.00% and 0.00% per request, or 9,000 / 10,100 = 89.11% for both requests combined. A simple average of 45% answers a different question.

The script warns when two rows have equal totals and reads. It counts both because identical numbers cannot establish whether the rows are duplicates. Check that the requests are distinct before quoting a pooled share.

The field definitions come from [Anthropic's prompt caching guide](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) and [Codex's input accounting](https://github.com/openai/codex/blob/cfbdbdcc4a6308425c91e70d30fca332f1bdd530/codex-rs/protocol/src/protocol.rs#L2860-L2866).
