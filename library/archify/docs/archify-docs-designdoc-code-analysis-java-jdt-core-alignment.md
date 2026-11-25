---
title: "JDT Core 测试逐项对照"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/designDoc/code-analysis-java-jdt-core-alignment.md
last_reviewed: 2026-11-25
verified_against: "archify@aff5c2b (2026-11-26)"
task: "Use JDT Core 测试逐项对照."
relates_to:
  - by-subject/archify/docs/archify-docs-designdoc-code-analysis-java-jdt-core-alignment-2.md
---

# JDT Core 测试逐项对照

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/designDoc/code-analysis-java-jdt-core-alignment.md · Verified against: archify@aff5c2b (2026-11-26) · Last reviewed: 2026-11-25 · Task: Use JDT Core 测试逐项对照.

固定源码：[JDT Core dd2c874](https://github.com/eclipse-jdt/eclipse.jdt.core/tree/dd2c87485ce2f01b4fc88167f1db701dd6540b35)。本表逐项记录 ResolveTests、ResolveTests2 和 ASTParserTest 的 173 个测试方法。分类按上游断言相对 Archify 默认 JS v5 source-only 基线的关系：已验 是已用公开输出核对；保守 是 JDT 的光标选择比 Archify 全局唯一性更细；边界 是明确不产全局事实；部分 只保留跨文件依赖；已知缺口 需要额外语义或偏移证据；界外 没有基线产品输出。每项行号对应该固定提交。可选 JDK v6 的项目内方法目标覆盖另见[固定绑定实验](https://github.com/tt-a1i/archify/blob/HEAD/benchmarks/java-binding-probe/README.md)；本表未逐项重判 v6。

## [ResolveTests](https://github.com/eclipse-jdt/eclipse.jdt.core/blob/dd2c87485ce2f01b4fc88167f1db701dd6540b35/org.eclipse.jdt.core.tests.model/src/org/eclipse/jdt/core/tests/model/ResolveTests.java)

| 行 | 测试 | 对照结论 |
| ---: | --- | --- |
| 75 | testAbstractMethod | 边界：无方法体的签名不产函数测量；无声明光标选择。 |
| 85 | testAmbiguousMethod1 | 已验：歧义方法不生成已知调用目标。 |
| 117 | testArgumentName1 | 界外：局部变量或参数符号代码选择。 |
| 129 | testArgumentName2 | 界外：局部变量或参数符号代码选择。 |
| 141 | testArrayLength | 界外：字段符号代码选择。 |
| 154 | testCatchArgumentName1 | 界外：局部变量或参数符号代码选择。 |
| 166 | testCatchArgumentName2 | 界外：局部变量或参数符号代码选择。 |
| 178 | testCatchArgumentType1 | 已验：源码类型位置映射到文件依赖。 |
| 190 | testCatchArgumentType2 | 已验：源码类型位置映射到文件依赖。 |
| 202 | testCatchArgumentType3 | 界外：局部变量或参数符号代码选择。 |
| 216 | testClass1 | 已验：源码类型位置映射到文件依赖。 |
| 228 | testClass2 | 已验：源码类型位置映射到文件依赖。 |
| 240 | testClass3 | 已验：源码类型位置映射到文件依赖。 |
| 252 | testClass4 | 已验：源码类型位置映射到文件依赖。 |
| 264 | testClass5 | 已验：源码类型位置映射到文件依赖。 |
| 276 | testClass6 | 已验：源码类型位置映射到文件依赖。 |
| 288 | testConstructor | 界外：构造器调用或声明的代码选择。 |
| 300 | testConstructor2 | 界外：构造器调用或声明的代码选择。 |
| 312 | testConstructor3 | 界外：构造器调用或声明的代码选择。 |
| 335 | testConstructor4 | 界外：构造器调用或声明的代码选择。 |
| 360 | testConstructor5 | 界外：构造器调用或声明的代码选择。 |
| 382 | testConstructor6 | 界外：构造器调用或声明的代码选择。 |
| 403 | testConstructorCallOfMemberType | 界外：构造器调用或声明的代码选择。 |
| 428 | testConstructorDeclaration | 界外：构造器调用或声明的代码选择。 |
| 440 | testEmptyCU1 | 界外：非法工作副本中未知标识符的光标选择；Archify 只记录解析诊断。 |
| 459 | testEmptySelection | 界外：光标范围、工作副本顺序或位置校验。 |
| 471 | testEmptySelection2 | 界外：光标范围、工作副本顺序或位置校验。 |
| 483 | testEmptySelectionOnMethod | 界外：光标范围、工作副本顺序或位置校验。 |
| 495 | testExplicitSuperConstructorCall | 界外：构造器调用或声明的代码选择。 |
| 507 | testExplicitThisConstructorCall | 界外：构造器调用或声明的代码选择。 |
| 519 | testField | 界外：字段符号代码选择。 |
| 531 | testFieldDeclaration | 界外：字段符号代码选择。 |
| 543 | testImport | 已验：源码 import 或成员/次级类型映射到文件依赖。 |
| 555 | testInClassFileWithoutSource | 界外：JDK 或 jar 二进制类型源码解析。 |
| 570 | testInClassFileWithSource | 界外：JDK 或 jar 二进制类型源码解析。 |
| 582 | testInnerClassAsParamater | 界外：依据内部类实参类型选择实例方法重载。 |
| 594 | testInterface | 已验：源码 import 或成员/次级类型映射到文件依赖。 |
| 606 | testInvalidResolve | 界外：光标范围、工作副本顺序或位置校验。 |
