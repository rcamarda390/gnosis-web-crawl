---
title: "jscpd 额外复用与性能复核: 历史性能：5.4.2 优化前的固定输入"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/designDoc/code-analysis-jscpd-reuse.md
last_reviewed: 2026-11-25
verified_against: "archify@aff5c2b (2026-11-26)"
task: "Use jscpd 额外复用与性能复核: 历史性能：5.4.2 优化前的固定输入."
relates_to:
  - by-subject/archify/docs/archify-docs-designdoc-code-analysis-jscpd-reuse.md
---

# jscpd 额外复用与性能复核

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/designDoc/code-analysis-jscpd-reuse.md · Verified against: archify@aff5c2b (2026-11-26) · Last reviewed: 2026-11-25 · Task: Use jscpd 额外复用与性能复核: 历史性能：5.4.2 优化前的固定输入.

## 历史性能：5.4.2 优化前的固定输入

环境为 macOS arm64、Apple M2 Pro、16 GiB、Node 22.23.0、Python 3.14.3。每条件一次预热、五次串行新进程计时，另做三次独立内存采样，全部保留文件缓存。180 次调用均成功，既有 facts/graph/非 C6 findings 不变；原生与集成的精确范围、内容哈希、实际分析路径集合一致。下表为中位数，单位 ms：

| 范围 | C6 关闭 | C6 exact | C6 consistent | 原生 exact |
| --- | ---: | ---: | ---: | ---: |
| Flask 24 文件 / 9,202 行 | 827.7 | 908.8 | 952.2 | 31.0 |
| Archify 后端 40 文件 / 17,138 行 | 1,029.2 | 1,383.2 | 1,738.1 | 48.3 |
| Redux src 17 文件 / 1,565 行 | 665.3 | 707.2 | 698.4 | 15.8 |
| Archify runtime 189 文件 / 66,106 行 | 2,291.2 | 3,032.7 | 4,092.7 | 151.7 |

原生列只做检测和报告，不包含现有依赖解析、模块图、其他规则和证据，所以不能宣称它是整个分析器的替代速度。默认 exact 增量为 6.3%–34.4%。runtime 的 C6 只选中 152 文件、实际分析 129（省略 22 个 vendor、1 个原生 inventory 未报告的短文件），并非 189 文件全部完成 C6；其他范围覆盖分别为 23/24、40/40、14/17。各模式都使用同一 eligible 快照。

三次采样进程树 RSS 峰值的中位数，关闭 / exact 分别为 Flask 243.3/243.6 MiB、后端 262.5/303.8 MiB、Redux 227.3/235.0 MiB、runtime 457.7/565.5 MiB。RSS 相加会重复算共享页且可能漏瞬时峰值，不是精确物理内存。Redux 原生进程很短，部分采样不可用，没有填 0。未作冷盘、跨平台或大型 monorepo 推断。

函数替换另测了成本边界：Flask 已有 AST 上的 CC/范围/nesting pass 为 34.0 ms；真实 LSP 启动加诊断为 326.1 ms，初始索引后打开全部文件处理为 284.2 ms。二者职责与生命周期不同，不能当等价速度排名；仅换 CC 还需保留范围/深度，不能省掉整个现有 pass。

## 已接入的证据计数优化

初轮 5.4.2 候选的范围摘要原会为每个候选行窗口重新 SHA256，以计算同一片段的副本数量。当时的隔离消融保留最终摘要和副本数，仅用逐行比较确认候选窗口：runtime exact 的这一阶段从 578.6 ms 降到 23.4 ms，consistent 从 1,476.1 ms 降到 60.6 ms。四个范围、两模式的全部最终摘要一致，1/2/3 副本计数也一致。

上述是历史微基准。逐行窗口比较已接入 createRangeDigest 并随 C6 保留，每个引用范围仍计算最终 SHA256，并保留双侧、重叠副本及出现次数。没有引入缓存或第二份状态。异常 JSON 字符串的孤立 surrogate 保留旧哈希匹配回退：当时实际移除该分支后，等价 UTF-8 内容的次数从 3 变为 1，会改变证据合同，因此恢复并保留。

随后用冻结的优化前候选和优化后候选交替执行相同 CLI，四范围 × 三模式 × 两版本，每条件一次预热、五次计时、三次独立内存采样，共 216 次成功调用。同一样本、同模式的五类输出（facts、graph、findings、review、overview）逐字节一致；独立复核重新哈希了全部 1,080 个文件。共享同一产品依赖环境，冻结所列产品源码、工具、测量运行时、输入和配置；没有声称对全部 node_modules 逐文件冻结。

当时成对整条 CLI 的中位数如下，单位 ms。只应在这轮成对结果内比较，不能拿上一表不同时间的数值作优化基线，也不能将它视为 5.4.3 或六语言接入的测量。

| 范围 | exact 优化前 → 后 | 耗时减少 | consistent 优化前 → 后 | 耗时减少 |
| --- | ---: | ---: | ---: | ---: |
| Flask | 849.5 → 796.2 | 6.3% | 888.9 → 810.1 | 8.9% |
| Archify 后端 | 1,289.0 → 1,088.9 | 15.5% | 1,655.7 → 1,147.8 | 30.7% |
| Redux | 652.6 → 628.9 | 3.6% | 653.1 → 650.5 | 0.4% |
| Archify runtime | 2,814.8 → 2,319.0 | 17.6% | 3,733.6 → 2,559.4 | 31.5% |

C6 关闭的控制组耗时变化（后/前减一）依次为 +0.5%、+1.1%、−2.3%、+0.5%。Redux consistent 的收益很小，不能声称明显改善；没有做显著性检验。采样内存基本持平：runtime exact 为 565.4 → 564.3 MiB、consistent 为 573.3 → 577.2 MiB，没有宣称降低内存。

当时的新增回归覆盖重叠、整行匹配、Unicode、CRLF/EOF 和源字符串写入磁盘后的证据验证；该历史候选的 Code Analysis 套件在真实 jscpd 环境通过。其余全量证据沿用更早一轮：3,542 passed、143 skipped、1 个已在基线独立复现的 README showcase 来源哈希失败，不能称全仓全绿。当时另按规范工具链重建并验证了分发包。这些计数和包检查均不属于当前 #1301 + 5.4.3 组合的最终验证。

详细命令、原始输出、失败探针、范围签名和哈希记录由贡献者保留并在讨论中汇总。此结果由 Codex（GPT-6，含子代理）执行，尚未完成全量人工标注或对应平台 CI。
