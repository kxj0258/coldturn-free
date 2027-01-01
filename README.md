# ColdTurn · Check Codex and Claude Code cache hits offline

[简体中文](README.zh-CN.md) · [Check a log](https://coldturn.loftydahlia2.chatgpt.site/?src=github) · [Download the free ZIP](https://coldturn.loftydahlia2.chatgpt.site/ColdTurn-Free-1.0.zip?src=github) · [Watch a 34-second demo](https://coldturn.loftydahlia2.chatgpt.site/tour?src=github)

You typed “continue.” How much of the previous input did the session reuse? Open one local JSONL file to compare three requests around a break. The free checker shows one result per file. Your log stays on your device.

![Sample cache reads drop from 99.63% to 2.47% on return and recover to 99.40% on the next request.](ColdTurn-sample-cache.png)

| Request | Total input | Cache read | Uncached | Read rate |
| --- | ---: | ---: | ---: | ---: |
| Before the break | 378,455 | 377,040 | 1,415 | 99.63% |
| First request back | 378,689 | 9,344 | 369,345 | 2.47% |
| Next request | 380,956 | 378,686 | 2,270 | 99.40% |

The three sets of counts come from [Codex report 70858](https://github.com/openai/codex/issues/70858). The attached session is synthetic, including its timestamps and identifiers. [Seven selected examples](cases.csv) let you check the arithmetic against public reports. These reports cannot tell you how common a drop is, what caused it or what anyone was charged.

## Try it in under a minute

1. Extract the files. Disconnect first if you prefer. Open [ColdTurn-Free.html](ColdTurn-Free.html) in current desktop Chrome or Edge.
2. Drop [sample.jsonl](sample.jsonl) into the checker. Look for **369,345** uncached input tokens. You can also try the Claude Code and model-switch examples.
3. Choose **Preview PNG**. Check that the chart shows percentages and no transcript, model name, source path or timestamps. Saving a PNG writes a local copy.
4. To check your own session, choose a recent JSONL file with at least two recorded requests. No account, installation, API key or additional download is needed.

| Client | Windows | macOS or Linux |
| --- | --- | --- |
| Codex | `%USERPROFILE%\.codex\sessions` | `~/.codex/sessions` |
| Claude Code | `%USERPROFILE%\.claude\projects` | `~/.claude/projects` |

### How to read the result

For Codex, cache reads are part of input. For Claude Code, add new input, cache creation and cache reads to get the total. Divide cache reads by that total for the read rate. When models or context change, the comparison may be inconclusive.

The free check shows one result per file. It starts with breaks of at least an hour after requests with at least 20,000 input tokens. It prefers comparable requests with the largest uncached input on return. If none meet the filters, it looks at adjacent requests instead. A missing follow-up does not count as zero.

## Have counts but no log?

Two requests have cache read shares of 90% and 0%. Did the cache supply 45% of the input? The answer depends on the size of each request.

Try the [counter check](skills/cache-read-check/SKILL.md) from a checkout of this repository. With Python 3.8 or newer, run either line from the repository root. Both use synthetic numbers.

```text
python skills/cache-read-check/scripts/read_rate.py claude 600,9000,400 100,0,0
python skills/cache-read-check/scripts/read_rate.py codex 10000,9000 100,0
```

In both examples, 9,000 of 10,100 input tokens came from cache. That gives **89.11%** across the two requests. The script accepts counts only. It runs offline without installing packages.

For Claude Code, you can also copy [the skill folder](skills/cache-read-check) to `.claude/skills/cache-read-check/` in a project you control. Try `/cache-read-check` with the sample numbers. Anything you put in a chat goes to your chat provider. For private counts use the local script or browser checker. The v1.0 release ZIP contains the browser checker. Get the skill from this repository.

## Keep your logs private

The HTML includes the parser and the interface. File selection is local. No conversation is sent to ColdTurn or to a model. Clear the file or close the tab when you finish. External links such as the demo and source reports need a connection. Do not post raw logs in public issues. Use just the counters and a synthetic example when asking for help.

The browser checker and the skill in this repository are free. [ColdTurn Personal](https://coldturn.loftydahlia2.chatgpt.site/?src=github#personal) adds folder review, short-break comparisons, CSV export and a support note for a one-time US$9. ColdTurn is independent software and is unaffiliated with OpenAI and Anthropic.
