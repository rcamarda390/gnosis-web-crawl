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
  - by-subject/archify/docs/archify-docs-designdoc-code-analysis-java-jdt-core-alignment-2.md
  - by-subject/archify/docs/archify-docs-designdoc-code-analysis-java-jdt-core-alignment-4.md
---

# JDT Core 测试逐项对照

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/designDoc/code-analysis-java-jdt-core-alignment.md · Verified against: archify@aff5c2b (2026-11-26) · Last reviewed: 2026-11-25 · Task: Use JDT Core 测试逐项对照: [ResolveTests](https://github.com/eclipse-jdt/eclipse.jdt.core/blob/dd2c87485ce2f01b4fc88167f1db701dd65.

## [ResolveTests](https://github.com/eclipse-jdt/eclipse.jdt.core/blob/dd2c87485ce2f01b4fc88167f1db701dd6540b35/org.eclipse.jdt.core.tests.model/src/org/eclipse/jdt/core/tests/model/ResolveTests.java) (cont. 2)

| 行 | 测试 | 对照结论 |
| ---: | --- | --- |
| 1058 | testMethodDeclarationInAnonymous2 | 界外：任意实例方法、匿名类或错误恢复的代码选择。 |
| 1071 | testMethodDeclarationInAnonymous3 | 界外：任意实例方法、匿名类或错误恢复的代码选择。 |
| 1084 | testMethodDeclarationInAnonymous4 | 界外：任意实例方法、匿名类或错误恢复的代码选择。 |
| 1096 | testMethodWithIncorrectParameter | 界外：任意实例方法、匿名类或错误恢复的代码选择。 |
| 1106 | testMethodWithIncorrectParameter2 | 界外：任意实例方法、匿名类或错误恢复的代码选择。 |
| 1133 | testMethodWithInnerTypeInClassFile | 界外：JDK 或 jar 二进制类型源码解析。 |
| 1145 | testMethodWithInnerTypeInClassFile2 | 界外：JDK 或 jar 二进制类型源码解析。 |
| 1165 | testNegativeResolveUnicode | 已知缺口：改变 token 边界的 Unicode 转义保留 parse error。 |
| 1177 | testPackage | 界外：包符号代码选择。 |
| 1189 | testPartiallyQualifiedType | 界外：JDK 或 jar 二进制类型源码解析。 |
| 1201 | testQualifiedType | 界外：JDK 或 jar 二进制类型源码解析。 |
| 1213 | testStaticClassConstructor | 界外：构造器调用或声明的代码选择。 |
| 1225 | testTypeDeclaration | 界外：声明自身的光标选择。 |
| 1237 | testTypeInComment | 已验：注释文本不产生类型依赖。 |
| 1249 | testUnicode | 已知缺口：改变 token 边界的 Unicode 转义保留 parse error。 |
| 1259 | testUnicode2 | 已知缺口：改变 token 边界的 Unicode 转义保留 parse error。 |
| 1282 | testUnicode3 | 已知缺口：改变 token 边界的 Unicode 转义保留 parse error。 |
| 1305 | testLocalNameForClassFile | 界外：JDK 或 jar 二进制类型源码解析。 |
| 1367 | testMethodDeclarationInInterface | 界外：任意实例方法、匿名类或错误恢复的代码选择。 |
| 1377 | testMethodInAnonymous1 | 界外：任意实例方法、匿名类或错误恢复的代码选择。 |
| 1415 | testEndOfFile | 界外：光标范围、工作副本顺序或位置校验。 |
| 1425 | testDuplicateLocals1 | 界外：局部变量或参数符号代码选择。 |
| 1464 | testDuplicateLocals2 | 界外：局部变量或参数符号代码选择。 |
| 1506 | testDuplicateLocals3 | 界外：局部变量或参数符号代码选择。 |
| 1545 | testDuplicateLocals4 | 界外：局部变量或参数符号代码选择。 |
| 1586 | testDuplicateLocals5 | 界外：局部变量或参数符号代码选择。 |
| 1627 | testDuplicateLocalsType1 | 界外：局部变量或参数符号代码选择。 |
| 1672 | testDuplicateLocalsType2 | 界外：局部变量或参数符号代码选择。 |
| 1723 | testDuplicateMethodDeclaration | 保守：重复方法声明不作为唯一调用目标；无声明光标选择。 |
| 1740 | testDuplicateMethodDeclaration2 | 保守：重复方法声明不作为唯一调用目标；无声明光标选择。 |
| 1754 | testDuplicateMethodDeclaration3 | 保守：重复方法声明不作为唯一调用目标；无声明光标选择。 |
