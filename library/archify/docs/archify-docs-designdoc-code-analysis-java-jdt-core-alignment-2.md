---
title: "JDT Core 测试逐项对照: [ResolveTests](https://github.com/eclipse-jdt/eclipse.jdt.core/blob/dd2c87485ce2f01b4fc88167f1db701dd65"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/designDoc/code-analysis-java-jdt-core-alignment.md
last_reviewed: 2026-11-25
verified_against: "archify@aff5c2b (2026-11-26)"
task: "Use JDT Core 测试逐项对照: [ResolveTests](https://github.com/eclipse-jdt/eclipse.jdt.core/blob/dd2c87485ce2f01b4fc88167f1db701dd65."
relates_to:
  - by-subject/archify/docs/archify-docs-designdoc-code-analysis-java-jdt-core-alignment.md
  - by-subject/archify/docs/archify-docs-designdoc-code-analysis-java-jdt-core-alignment-3.md
---

# JDT Core 测试逐项对照

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/designDoc/code-analysis-java-jdt-core-alignment.md · Verified against: archify@aff5c2b (2026-11-26) · Last reviewed: 2026-11-25 · Task: Use JDT Core 测试逐项对照: [ResolveTests](https://github.com/eclipse-jdt/eclipse.jdt.core/blob/dd2c87485ce2f01b4fc88167f1db701dd65.

## [ResolveTests](https://github.com/eclipse-jdt/eclipse.jdt.core/blob/dd2c87485ce2f01b4fc88167f1db701dd6540b35/org.eclipse.jdt.core.tests.model/src/org/eclipse/jdt/core/tests/model/ResolveTests.java) (cont. 1)

| 行 | 测试 | 对照结论 |
| ---: | --- | --- |
| 618 | testLocalClass1 | 边界：局部类型不进入跨文件索引；局部光标选择界外。 |
| 630 | testLocalClass2 | 边界：局部类型不进入跨文件索引；局部光标选择界外。 |
| 642 | testLocalClass3 | 边界：局部类型不进入跨文件索引；局部光标选择界外。 |
| 654 | testLocalClass4 | 边界：局部类型不进入跨文件索引；局部光标选择界外。 |
| 666 | testLocalClass5 | 边界：局部类型不进入跨文件索引；局部光标选择界外。 |
| 678 | testLocalClass6 | 边界：局部类型不进入跨文件索引；局部光标选择界外。 |
| 690 | testLocalClass7 | 边界：局部类型不进入跨文件索引；局部光标选择界外。 |
| 702 | testLocalClass8 | 边界：局部类型不进入跨文件索引；局部光标选择界外。 |
| 725 | testLocalClass9 | 边界：局部类型不进入跨文件索引；局部光标选择界外。 |
| 752 | testLocalConstructor | 界外：构造器调用或声明的代码选择。 |
| 764 | testLocalConstructorDeclaration | 界外：构造器调用或声明的代码选择。 |
| 776 | testLocalField | 界外：字段符号代码选择。 |
| 788 | testLocalField2 | 界外：字段符号代码选择。 |
| 800 | testLocalFieldDeclaration | 界外：字段符号代码选择。 |
| 812 | testLocalMemberTypeDeclaration | 边界：局部类型不进入跨文件索引；局部光标选择界外。 |
| 824 | testLocalMemberTypeDeclaration2 | 边界：局部类型不进入跨文件索引；局部光标选择界外。 |
| 836 | testLocalMethod | 界外：任意实例方法、匿名类或错误恢复的代码选择。 |
| 848 | testLocalMethod2 | 界外：任意实例方法、匿名类或错误恢复的代码选择。 |
| 860 | testLocalMethodDeclaration | 界外：任意实例方法、匿名类或错误恢复的代码选择。 |
| 872 | testLocalName1 | 界外：局部变量或参数符号代码选择。 |
| 884 | testLocalName2 | 界外：局部变量或参数符号代码选择。 |
| 896 | testLocalName3 | 界外：局部变量或参数符号代码选择。 |
| 908 | testLocalName4 | 界外：局部变量或参数符号代码选择。 |
| 920 | testLocalName5 | 界外：局部变量或参数符号代码选择。 |
| 932 | testLocalName6 | 界外：局部变量或参数符号代码选择。 |
| 944 | testLocalName7 | 界外：局部变量或参数符号代码选择。 |
| 957 | testLocalVarIsStructureKnown | 界外：局部变量或参数符号代码选择。 |
| 964 | testLocalVarTypeSignature1 | 界外：局部变量或参数符号代码选择。 |
| 974 | testLocalVarTypeSignature2 | 界外：局部变量或参数符号代码选择。 |
| 984 | testMemberTypeDeclaration | 部分：成员类型供跨文件索引；声明处代码选择界外。 |
| 996 | testMemberTypeDeclaration2 | 部分：成员类型供跨文件索引；声明处代码选择界外。 |
| 1008 | testMessageSendOnBaseType | 部分：调用点保留在 inventory，无法证明的目标不导航；光标选择界外。 |
| 1020 | testMethod | 界外：任意实例方法、匿名类或错误恢复的代码选择。 |
| 1032 | testMethodDeclaration | 界外：任意实例方法、匿名类或错误恢复的代码选择。 |
| 1045 | testMethodDeclarationInAnonymous | 界外：任意实例方法、匿名类或错误恢复的代码选择。 |
