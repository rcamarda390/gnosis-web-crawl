---
title: "Java 源码提取：JS 开源方案与所需语义: 上游测试对照（2026-11-16） (cont. 4)"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/designDoc/code-analysis-java-js-options.md
last_reviewed: 2026-11-25
verified_against: "archify@aff5c2b (2026-11-26)"
task: "Use Java 源码提取：JS 开源方案与所需语义: 上游测试对照（2026-11-16） (cont. 4)."
relates_to:
  - by-subject/archify/docs/archify-docs-designdoc-code-analysis-java-js-options.md
  - by-subject/archify/docs/archify-docs-designdoc-code-analysis-java-js-options-4.md
---

# Java 源码提取：JS 开源方案与所需语义

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/designDoc/code-analysis-java-js-options.md · Verified against: archify@aff5c2b (2026-11-26) · Last reviewed: 2026-11-25 · Task: Use Java 源码提取：JS 开源方案与所需语义: 上游测试对照（2026-11-16） (cont. 4).

## 上游测试对照（2026-11-16） (cont. 4)

| 上游用例 | 对当前契约的判断 | 本工作树的保护 |
| --- | --- | --- |
| [JDT Core 的 Unicode 转义标识符解析](https://github.com/eclipse-jdt/eclipse.jdt.core/blob/dd2c87485ce2f01b4fc88167f1db701dd6540b35/org.eclipse.jdt.core.tests.model/src/org/eclipse/jdt/core/tests/model/ResolveTests.java#L1259-L1299)。 | 当前解析器对会改变 token 边界的 Unicode 转义给 parse error；现有源码测试验证这一显式边界。Petclinic 无此转义，Commons Lang 的 32 个含转义文件均成功解析。 | 本轮无真实输入增量证据，不引入需要维护原始源码偏移映射的预处理层；保留诊断与后续独立验证条件。 |

JDT LS 的 Java 21–27 项目导入测试使用的 Test.java 基本是空类，验证的是项目语言级配置，不足以证明那些版本的新语法已被当前 java-parser 支持。因此不把导入测试数量当成语法覆盖率。

小范围消融验证：去掉构建证据中的 main/test 检查后，同模块测试父类重新让 main 调用获得错误目标；去掉 import 候选的可见性检查后，同模块 main→test 依赖边重新出现；去掉继承成员类型的可见性检查后，私有成员接口被错误地解析为已知目标。三处检查均已恢复。import 与调用共用一处候选过滤逻辑，POM 的有效坐标合并仍保留，以避免属性展开后的父子项碰撞。
