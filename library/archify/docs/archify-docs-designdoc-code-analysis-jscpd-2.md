---
title: "C6：jscpd 后端接入: 后端接入时的 C6 成本（5.4.3）"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/designDoc/code-analysis-jscpd.md
last_reviewed: 2026-11-25
verified_against: "archify@aff5c2b (2026-11-26)"
task: "Use C6：jscpd 后端接入: 后端接入时的 C6 成本（5.4.3）."
relates_to:
  - by-subject/archify/docs/archify-docs-designdoc-code-analysis-jscpd.md
---

# C6：jscpd 后端接入

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/designDoc/code-analysis-jscpd.md · Verified against: archify@aff5c2b (2026-11-26) · Last reviewed: 2026-11-25 · Task: Use C6：jscpd 后端接入: 后端接入时的 C6 成本（5.4.3）.

## 后端接入时的 C6 成本（5.4.3）

以下测量属于提交 1ceace958d96a0d69f8050c2787291356d5a14fd，不代表后续页面高亮版本的新测量。固定Flask 24文件、Archify后端40文件及辅助配置，同一版本CLI、一次预热加五次串行计时，off/exact/consistent顺序轮换，共36次调用。每次核对源码、图和非C6诊断保持一致；计时包含启动和产物写入，不含安装/构建。中位数如下，单位ms：

| 范围 | C6关闭 | exact | exact增量 | consistent | consistent增量 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Flask 24文件 | 1,053.9 | 1,110.3 | 5.4% | 1,113.6 | 5.7% |
| Archify后端40文件 | 1,206.7 | 1,325.0 | 9.8% | 1,374.1 | 13.9% |

Flask实际analyzed为23/24，短 __main__.py 标为not-reported-by-engine；后端为40/40。没有采样内存或作显著性检验，不外推到所有仓库，也不与下面5.4.2不同轮次的数据比较提速。完整命令、原始产物、冻结输入和核验由贡献者保留，PR/CI应引用对应组合版本的回执。

### 现有页面核验

页面以 Duplicate code 命名 C6，并在列表保留两端路径与行号、匹配 tokens 和行数。问题页先显示两端代码：底纹与细下划线沿用页面强调色，在浅色与深色下使用柔和的青绿色；两端同色，按一基 UTF-16 列坐标标记，末端不包含 endColumn；同一行中范围外的名称和提示文字不着色。短片段完整显示，长片段显示首尾并说明省略数量；打开完整源码及返回时保留同一精确范围。缺少列坐标的旧结果明确提示，不能把整行伪装成精确匹配。

真实 Chrome 的单会话回归覆盖同文件同一行的两处匹配、emoji 与 CRLF、HTML 转义、长短范围、缺列坐标，以及完整源码/返回和旧复杂度导航；整浏览器文件4项通过，无失败或跳过。隔离副本将精确切分替换为整行标色后，同一回归因把不同上下文标入匹配而失败。删除 C6 的重复标题标签后仍通过，保留较短的证据入口。复用同一真实分析的前后页面，finding 内容与检测参数不变；浅色、深色桌面及窄屏实查标记可见、无代码横向溢出。静态任务仍只声明分析时快照。

当前仍为上下排列，未交付并排比较、重复结果分页或 C6 覆盖统计面板。组件指标尚未纳入 C6，只有 C6 warning 时状态环可能仍为绿色；不能把片段高亮描述为已完成全部 U7 或图上告警。匹配范围按 token 检测，忽略的空白和注释可在范围内部不同，仍需结合调用者与业务判断是否共享实现。

## 历史校准：5.4.2 的闭环与固定源码范围

以下记录属于 5.4.2 初轮：macOS arm64、Node 22.23.0、Python 3.14.3。真实 CLI 闭环使用可控的手写重复函数：首次检测 → 接受基线 → 导出双侧任务 → 前置注释仍有效 → 等价改写其中一侧 → 旧证据失效 → 同配置重新分析不再检测到原 finding。改写前后用 42 组输入验证该手写函数行为。这只证明当时的闭环，不证明任意重复代码都可安全合并，也不是 5.4.3 六语言集成结果。

当时同一参数下各运行 exact 和 consistent，通过实际 Archify check --json 入口读取源码，不执行被分析项目。运行范围、计数与源码阅读结论同步至讨论 #1230；表中计数为原生 pair，不是缺陷数。

| 输入与范围 | 已分析 / 选中 | exact pairs | consistent pairs |
| --- | ---: | ---: | ---: |
| Flask 2c1b30d0503cfb064f1cb252e6614a06915a362a，src/flask | 23 / 24 | 23 | 55 |
| Archify bf0a29e7664f52973d06a8e6a608df2db1ecbd39，CLI 与分析后端 40 文件 | 40 / 40 | 17 | 38 |
| Redux 61ebf8596654cf3c4b197e426e302fcb3c2bc13e，src | 14 / 17 | 8 | 6 |

六次运行共 147 个 pair、294 侧，其坐标、片段哈希、相同片段数量与聚合哈希经过独立检查。Flask 的 __main__.py 和 Redux 的三个短工具文件不在引擎 analyzed inventory 中，明确记为 not-reported-by-engine，两者覆盖不完整。Archify 40/40 只适用于所选后端范围。

选取六个候选阅读上下文后，看到了 Python docstring、公开重导出、TS 类型重载、暂存目录准备代码和两处 BFS 实现。前几类不能直接要求提取公共函数；BFS 可以进一步评估共享，但仍要保留邻接表和缺省值的差别。这是定向源码阅读，没有建立完整人工标注集或测量总体 precision / recall。

## 历史消融与保留的成本（5.4.2）

1. 去掉可选 consistent 归一化后，Flask/Archify 的候选减少，Redux 的候选反而从 6 增至 8。两种策略会改变边界和配对，不能用“更多”证明更准确；因此保留 exact 默认。
2. 接入只使用原生 JSON，移除了 SARIF 联表及额外 fingerprint 字段；同文件双侧、稳定身份和完整任务闭环仍成立，不引入第二份报告状态。
3. 尝试省掉相同证据片段的数量检查，会把删除掉的副本误认为仍存活的副本，造成证据假有效；保留这一检查及针对删除副本的回归。
4. 不建立通用检测器注册框架、自动安装器或新报告数据库，使用现有 evaluator、任务与服务失败保留机制。
5. 证据创建改为逐行比较候选窗口，避免为每个窗口重复计算 SHA256，保留最终哈希和副本数量。对孤立 surrogate 移除兼容回退会改变数量，因此保留；[成对 CLI 复测](by-subject/archify/docs/archify-docs-designdoc-code-analysis-jscpd-reuse.md)验证了输出不变及实际耗时收益。

初轮只覆盖 Python 与 JS/TS，未验收其他语言；本轮将 C6 接入六语言，需单独保留相应验证结果。文档字符串、重导出、类型声明等候选的实际维护价值仍需人工判断。自动安装、全仓性能排名及前端对照不在本轮实现范围内。Windows/Linux 原生包和远端 CI 应在对应平台验证，历史 macOS 结果不能代替这些检查。
