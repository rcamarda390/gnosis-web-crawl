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
  - by-subject/archify/docs/archify-docs-designdoc-code-analysis-java-jdt-core-alignment-5.md
---

# JDT Core 测试逐项对照

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/designDoc/code-analysis-java-jdt-core-alignment.md · Verified against: archify@aff5c2b (2026-11-26) · Last reviewed: 2026-11-25 · Task: Use JDT Core 测试逐项对照: [ResolveTests](https://github.com/eclipse-jdt/eclipse.jdt.core/blob/dd2c87485ce2f01b4fc88167f1db701dd65.

## [ResolveTests](https://github.com/eclipse-jdt/eclipse.jdt.core/blob/dd2c87485ce2f01b4fc88167f1db701dd6540b35/org.eclipse.jdt.core.tests.model/src/org/eclipse/jdt/core/tests/model/ResolveTests.java) (cont. 3)

| 行 | 测试 | 对照结论 |
| ---: | --- | --- |
| 1768 | testDuplicateMethodDeclaration4 | 保守：重复方法声明不作为唯一调用目标；无声明光标选择。 |
| 1782 | testDuplicateMethodDeclaration5 | 保守：重复方法声明不作为唯一调用目标；无声明光标选择。 |
| 1796 | testDuplicateMethodDeclaration6 | 保守：重复方法声明不作为唯一调用目标；无声明光标选择。 |
| 1810 | testDuplicateMethodDeclaration7 | 保守：重复方法声明不作为唯一调用目标；无声明光标选择。 |
| 1824 | testDuplicateMethodDeclaration8 | 保守：重复方法声明不作为唯一调用目标；无声明光标选择。 |
| 1838 | testDuplicateMethodDeclaration9 | 保守：重复方法声明不作为唯一调用目标；无声明光标选择。 |
| 1852 | testDuplicateMethodDeclaration10 | 保守：重复方法声明不作为唯一调用目标；无声明光标选择。 |
| 1866 | testDuplicateMethodDeclaration11 | 保守：重复方法声明不作为唯一调用目标；无声明光标选择。 |
| 1880 | testDuplicateMethodDeclaration12 | 保守：重复方法声明不作为唯一调用目标；无声明光标选择。 |
| 1894 | testDuplicateFieldDeclaration | 界外：字段符号代码选择。 |
| 1908 | testDuplicateFieldDeclaration2 | 界外：字段符号代码选择。 |
| 1922 | testDuplicateFieldDeclaration3 | 界外：字段符号代码选择。 |
| 1936 | testDuplicateFieldDeclaration4 | 界外：字段符号代码选择。 |
| 1950 | testDuplicateTypeDeclaration | 保守：重复类型的全局候选不猜测；无声明光标选择。 |
| 1964 | testDuplicateTypeDeclaration2 | 保守：重复类型的全局候选不猜测；无声明光标选择。 |
| 1978 | testDuplicateTypeDeclaration3 | 保守：重复类型的全局候选不猜测；无声明光标选择。 |
| 1992 | testDuplicateTypeDeclaration4 | 保守：重复类型的全局候选不猜测；无声明光标选择。 |
| 2006 | testDuplicateTypeDeclaration5 | 保守：重复类型的全局候选不猜测；无声明光标选择。 |
| 2020 | testDuplicateTypeDeclaration6 | 保守：重复类型的全局候选不猜测；无声明光标选择。 |
| 2035 | testDuplicateTypeDeclaration7 | 界外：JDT 在同名二进制 jar 与源码工作副本之间选源码；当前没有二进制类路径。 |
| 2077 | testDuplicateTypeDeclaration8 | 已验：两个包内的同名类型凭完整限定名区分；本地类型索引按完整包名绑定。 |
| 2112 | testArrayParameterInsideParent1 | 界外：数组形参的局部符号代码选择。 |
| 2126 | testDeepLocalVariable | 界外：局部变量或参数符号代码选择。 |
| 2143 | testLocalVariable | 界外：局部变量或参数符号代码选择。 |
| 2155 | testQualifiedName1 | 部分：完整限定名可落到声明文件；整段光标选择不输出。 |
| 2169 | testQualifiedName2 | 部分：同一完整限定名可落到声明文件；从 qq 起选的范围不输出。 |
| 2183 | testQualifiedName3 | 部分：同一完整限定名可落到声明文件；从 XX 起选的范围不输出。 |
| 2197 | testQualifiedName4 | 部分：同一完整限定名可落到声明文件；从 YY 起选的范围不输出。 |
| 2211 | testQualifiedName5 | 界外：同文件成员类型的光标选择；当前 facts 不产生自文件依赖边。 |

## [ResolveTests](https://github.com/eclipse-jdt/eclipse.jdt.core/blob/dd2c87485ce2f01b4fc88167f1db701dd6540b35/org.eclipse.jdt.core.tests.model/src/org/eclipse/jdt/core/tests/model/ResolveTests.java) (cont. 4)

| 行 | 测试 | 对照结论 |
| ---: | --- | --- |
| 2223 | testTypeInsideConstructor | 界外：非法泛型声明中的工作副本光标恢复；Archify 只记录解析诊断。 |
| 2254 | testMemberTypeInImport | 已验：源码 import 或成员/次级类型映射到文件依赖。 |
| 2283 | testSingleNameInImport | 界外：包符号代码选择。 |
| 2314 | testSecondaryTypes | 已验：源码 import 或成员/次级类型映射到文件依赖。 |
| 2328 | testSelectOnCursor1 | 界外：光标范围、工作副本顺序或位置校验。 |
| 2350 | testSelectOnCursor2 | 界外：光标范围、工作副本顺序或位置校验。 |
| 2378 | testWorkingCopyOrder1 | 界外：光标范围、工作副本顺序或位置校验。 |
| 2404 | testWorkingCopyOrder2 | 界外：光标范围、工作副本顺序或位置校验。 |
| 2433 | testInvalidField1 | 界外：错误字段链中间字段的光标选择；当前无字段引用目标。 |
| 2456 | testInvalidField2 | 界外：错误字段链中间字段的光标选择；当前无字段引用目标。 |
| 2479 | testInvalidField3 | 部分：末尾 foo() 调用点可计入 inventory，但错误字段链不给导航目标；光标选择界外。 |
| 2502 | testInvalidField4 | 部分：末尾 foo() 调用点可计入 inventory，但错误字段链不给导航目标；光标选择界外。 |
| 2525 | testInvalidMethod1 | 部分：末尾 foo() 调用点可计入 inventory，但错误方法链不给导航目标；光标选择界外。 |
| 2548 | testInvalidMethod2 | 部分：末尾 foo() 调用点可计入 inventory，但错误方法链不给导航目标；光标选择界外。 |
| 2573 | testInterfaceX | 已验：显式父类的唯一受保护成员接口在 implements 处落到声明文件；通配 import 本身仍不展开。 |
| 2601 | test306078 | 界外：字段符号代码选择。 |
| 2623 | testCodeSelectInHybrid1415Projects | 界外：JDK 或 jar 二进制类型源码解析。 |
| 2662 | testMethodParameter | 界外：局部变量或参数符号代码选择。 |
| 2685 | testConstantInLocal | 界外：字段符号代码选择。 |
