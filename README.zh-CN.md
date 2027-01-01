# ColdTurn · 离线查看 Codex 和 Claude Code 的缓存命中率

[English](README.md) · [在线检查一份日志](https://coldturn.loftydahlia2.chatgpt.site/zh?src=github) · [下载免费离线包](https://coldturn.loftydahlia2.chatgpt.site/ColdTurn-Free-1.0.zip?src=github) · [34 秒演示](https://coldturn.loftydahlia2.chatgpt.site/zh/tour?src=github)

只发了一句“继续”，这一次复用了多少上下文？用浏览器打开一份本地 JSONL 日志，就能对比中断前后连续三次请求的计数。免费版每个文件展示一处变化，日志留在本机。

![模拟数据中，中断前、回来首条、紧接着的输入缓存命中率分别为 99.63%、2.47% 和 99.40%。](ColdTurn-sample-cache-zh.png)

| 请求 | 输入总量 | 缓存读取 | 未命中输入 | 命中率 |
| --- | ---: | ---: | ---: | ---: |
| 中断前 | 378,455 | 377,040 | 1,415 | 99.63% |
| 回来首条 | 378,689 | 9,344 | 369,345 | 2.47% |
| 紧接着 | 380,956 | 378,686 | 2,270 | 99.40% |

三组数字来自 [Codex 公开报告 70858](https://github.com/openai/codex/issues/70858)。随附会话是模拟数据，时间和标识都是虚构的。[七份公开报告汇总](cases.csv)可以用来复算。这些报告经过筛选，无法反映问题有多常见，也不能证明原因或实际扣费。

## 第一次打开

1. 解压后可以先断网。用桌面版 Chrome 或 Edge 打开 [ColdTurn-Free-zh.html](ColdTurn-Free-zh.html)。
2. 把 [sample.jsonl](sample.jsonl) 拖进页面。回来首条的未命中输入应为 **369,345**。也可以切换到 Claude Code 或更换模型的示例。
3. 点“预览图片”，核对图中百分比。图片不含对话、模型名、原文件路径和时间戳。点击保存后，图片留在本机。
4. 再打开自己有权查看的 JSONL 文件，至少要有两条带用量数据的请求。检查器无需安装、登录、联网或填写 API 密钥。

| 客户端 | Windows | macOS 或 Linux |
| --- | --- | --- |
| Codex | `%USERPROFILE%\.codex\sessions` | `~/.codex/sessions` |
| Claude Code | `%USERPROFILE%\.claude\projects` | `~/.claude/projects` |

## 核对读数

Codex 的输入已包含缓存读取。Claude Code 需要把新输入、缓存写入和缓存读取相加，得到总输入。用缓存读取除以总输入，就能算出命中率。更换模型或上下文发生变化时，前后两次请求未必可比。

免费版每份日志展示一条结果。先找间隔至少一小时、前一次输入至少两万个 token 的请求，优先从可比记录中选出未命中输入最大的一条。没有符合条件的间隔时，会检查全部相邻记录。缺少下一条可比请求时，命中率留空，不按零计算。

## 手里只有计数，能不能复算？

两次请求的缓存命中率分别为 90% 和 0%，合起来就是 45% 吗？这得看两次请求各有多少输入。

下载仓库源码，在仓库根目录选一行运行。下面是两种客户端的模拟计数。[计算脚本](skills/cache-read-check/scripts/read_rate.py)只需 Python 3.8 或更高版本，无需联网或安装额外的包。

```text
python skills/cache-read-check/scripts/read_rate.py claude 600,9000,400 100,0,0
python skills/cache-read-check/scripts/read_rate.py codex 10000,9000 100,0
```

两种写法都会得到相同的结果。两次请求共输入 10,100 个 token，其中 9,000 个来自缓存，合计命中率为 **89.11%**。

用 Claude Code 时，也可以把[技能目录](skills/cache-read-check)复制到自己项目的 `.claude/skills/cache-read-check/`，再用 `/cache-read-check` 试算上面的例子。发到聊天框的数字会交给聊天服务商。需要保密的计数请用本地脚本或浏览器版核对。v1.0 的发布包里是浏览器版，技能可从本仓库源码获取。

## 隐私与版本

HTML 内含解析器和界面。文件只在浏览器内存中读取，对话不会发给 ColdTurn 或模型。检查完清除文件或关闭页面即可。打开演示、原帖等外部链接需要联网。请勿把原始日志公开贴到问题区，反馈问题时建议只提供计数和模拟示例。

仓库中的浏览器检查器和技能都可以免费使用。[个人版](https://coldturn.loftydahlia2.chatgpt.site/zh?src=github#personal)定价 9 美元，一次买断，增加批量核对、短间隔对照、CSV 和脱敏工单导出。ColdTurn 是独立软件，与 OpenAI 和 Anthropic 均无隶属关系。
