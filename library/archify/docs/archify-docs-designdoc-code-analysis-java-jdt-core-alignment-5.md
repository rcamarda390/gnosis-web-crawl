---
title: "JDT Core 测试逐项对照: [ResolveTests2](https://github.com/eclipse-jdt/eclipse.jdt.core/blob/dd2c87485ce2f01b4fc88167f1db701dd6"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/designDoc/code-analysis-java-jdt-core-alignment.md
last_reviewed: 2026-11-25
verified_against: "archify@aff5c2b (2026-11-26)"
task: "Use JDT Core 测试逐项对照: [ResolveTests2](https://github.com/eclipse-jdt/eclipse.jdt.core/blob/dd2c87485ce2f01b4fc88167f1db701dd6."
relates_to:
  - by-subject/archify/docs/archify-docs-designdoc-code-analysis-java-jdt-core-alignment.md
  - by-subject/archify/docs/archify-docs-designdoc-code-analysis-java-jdt-core-alignment-4.md
---

# JDT Core 测试逐项对照

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/designDoc/code-analysis-java-jdt-core-alignment.md · Verified against: archify@aff5c2b (2026-11-26) · Last reviewed: 2026-11-25 · Task: Use JDT Core 测试逐项对照: [ResolveTests2](https://github.com/eclipse-jdt/eclipse.jdt.core/blob/dd2c87485ce2f01b4fc88167f1db701dd6.

## [ResolveTests2](https://github.com/eclipse-jdt/eclipse.jdt.core/blob/dd2c87485ce2f01b4fc88167f1db701dd6540b35/org.eclipse.jdt.core.tests.model/src/org/eclipse/jdt/core/tests/model/ResolveTests2.java)

| 行 | 测试 | 对照结论 |
| ---: | --- | --- |
| 53 | testBug227822a | 界外：JDK 类型或不存在类型的代码选择。 |
| 92 | testBug227822b | 界外：JDK 类型或不存在类型的代码选择。 |
| 131 | testBug227822c | 界外：JDK 类型或不存在类型的代码选择。 |
| 170 | testBug227822d | 界外：JDK 类型或不存在类型的代码选择。 |
| 210 | testBug232880a | 界外：二进制 jar 的类路径解析。 |
| 280 | testBug232880b | 界外：二进制 jar 的类路径解析。 |
| 350 | testBug232880c | 界外：二进制 jar 的类路径解析。 |
| 429 | testBug232880d | 界外：二进制 jar 的类路径解析。 |
| 516 | testBug232880e | 界外：二进制 jar 的类路径解析。 |
| 619 | testBug232880f | 界外：二进制 jar 的类路径解析。 |
| 702 | testBug232880g | 界外：二进制 jar 的类路径解析。 |
| 784 | testBug232880h | 界外：二进制 jar 的类路径解析。 |
| 867 | testBug232880i | 界外：二进制 jar 的类路径解析。 |
| 952 | testBug232880j | 界外：二进制 jar 的类路径解析。 |
| 1032 | testBug249027a | 界外：不完整或错位包名下的编辑器恢复。 |
| 1078 | testBug249027b | 界外：不完整或错位包名下的编辑器恢复。 |
| 1124 | testBug343693 | 界外：构造器或局部类型的代码选择。 |
| 1166 | testBug349486 | 界外：JDK MethodHandle 二进制方法绑定。 |
| 1218 | testBug356325 | 界外：构造器或局部类型的代码选择。 |

## [ASTParserTest](https://github.com/eclipse-jdt/eclipse.jdt.core/blob/dd2c87485ce2f01b4fc88167f1db701dd6540b35/org.eclipse.jdt.core.tests.model/src/org/eclipse/jdt/core/tests/model/ASTParserTest.java)

| 行 | 测试 | 对照结论 |
| ---: | --- | --- |
| 74 | testKConstants | 界外：JDT AST 解析器常量或选项，无对应配置事实。 |
| 81 | testSetting | 界外：JDT AST 解析器常量或选项，无对应配置事实。 |

可执行的本地证据集中在 archify/modules/code-analysis/test/extract-java.test.mjs、calls-java.test.mjs、java-qualified-calls.test.mjs、java-projects.test.mjs。此清单不把 JDT 的非法源码光标恢复、二进制 class-file 解析或工作副本状态改写成 Archify 的事实契约。
