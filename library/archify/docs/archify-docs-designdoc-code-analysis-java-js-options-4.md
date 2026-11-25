---
title: "Java 源码提取：JS 开源方案与所需语义: 上游测试对照（2026-11-16） (cont. 2)"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/designDoc/code-analysis-java-js-options.md
last_reviewed: 2026-11-25
verified_against: "archify@aff5c2b (2026-11-26)"
task: "Use Java 源码提取：JS 开源方案与所需语义: 上游测试对照（2026-11-16） (cont. 2)."
relates_to:
  - by-subject/archify/docs/archify-docs-designdoc-code-analysis-java-js-options.md
  - by-subject/archify/docs/archify-docs-designdoc-code-analysis-java-js-options-3.md
  - by-subject/archify/docs/archify-docs-designdoc-code-analysis-java-js-options-5.md
---

# Java 源码提取：JS 开源方案与所需语义

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/designDoc/code-analysis-java-js-options.md · Verified against: archify@aff5c2b (2026-11-26) · Last reviewed: 2026-11-25 · Task: Use Java 源码提取：JS 开源方案与所需语义: 上游测试对照（2026-11-16） (cont. 2).

## 上游测试对照（2026-11-16） (cont. 2)

| 上游用例 | 对当前契约的判断 | 本工作树的保护 |
| --- | --- | --- |
| [JDT LS testNodeModules](https://github.com/eclipse-jdtls/eclipse.jdt.ls/blob/af3be304735d76d42fae8edf471944d2d6fbc744/org.eclipse.jdt.ls.tests/src/org/eclipse/jdt/ls/core/internal/managers/MavenProjectImporterTest.java#L108-L136)。 | node_modules 不应成为 Java 源码或模块 marker。 | 扩展现有 Java 捕获用例，验证两者均未进入公开 facts。 |
| [JDT LS call hierarchy 的多个调用范围](https://github.com/eclipse-jdtls/eclipse.jdt.ls/blob/af3be304735d76d42fae8edf471944d2d6fbc744/org.eclipse.jdt.ls.tests/src/org/eclipse/jdt/ls/core/internal/handlers/CallHierarchyHandlerTest.java#L107-L122)。 | 同一调用者里两次调用同一方法时，Java 变更调查不能把调用点合并成一个。 | 扩展现有 paired-reference 用例，在同一行放两个调用点，验证两侧都保留两条不同位置的可导航引用。 |
| [JDT LS references 的潜在匹配与搜索范围](https://github.com/eclipse-jdtls/eclipse.jdt.ls/blob/af3be304735d76d42fae8edf471944d2d6fbc744/org.eclipse.jdt.ls.tests/src/org/eclipse/jdt/ls/core/internal/handlers/ReferencesHandlerTest.java#L148-L210)，[JDT Core 模糊/重复方法选择](https://github.com/eclipse-jdt/eclipse.jdt.core/blob/dd2c87485ce2f01b4fc88167f1db701dd6540b35/org.eclipse.jdt.core.tests.model/src/org/eclipse/jdt/core/tests/model/ResolveTests.java#L85-L113)。 | 已有 Java 同参数量重载、重复类型和来源不确定时不给目标的回归；不做 JDT 的类型推断或项目级搜索。 | 复用 java-qualified-calls.test.mjs、extract-java.test.mjs，不增加同一路径的重复断言。 |
| [JDT Core testSecondaryTypes](https://github.com/eclipse-jdt/eclipse.jdt.core/blob/dd2c87485ce2f01b4fc88167f1db701dd6540b35/org.eclipse.jdt.core.tests.model/src/org/eclipse/jdt/core/tests/model/ResolveTests.java#L2311-L2327) 在文件名不同的源码中找到次级顶层类型。 | 属于当前类型依赖索引承诺的行为；实现已枚举同文件的全部顶层声明，但旧测试没有独立保护该结果。 | 新增公开提取入口用例，验证另一文件引用 Secondary 时依赖边指向 Primary.java。 |

## 上游测试对照（2026-11-16） (cont. 3)

| 上游用例 | 对当前契约的判断 | 本工作树的保护 |
| --- | --- | --- |
| [JDT Core testClass1–testClass6](https://github.com/eclipse-jdt/eclipse.jdt.core/blob/dd2c87485ce2f01b4fc88167f1db701dd6540b35/org.eclipse.jdt.core.tests.model/src/org/eclipse/jdt/core/tests/model/ResolveTests.java#L216-L286) 与 [catch 类型用例](https://github.com/eclipse-jdt/eclipse.jdt.core/blob/dd2c87485ce2f01b4fc88167f1db701dd6540b35/org.eclipse.jdt.core.tests.model/src/org/eclipse/jdt/core/tests/model/ResolveTests.java#L178-L201)。 | 字段、局部、数组创建、返回、参数、父类和 catch 类型引用均在现有依赖范围内。 | 用同一捕获目标逐个核对七种源码位置；全部在公开 facts 中落到声明文件。 |
| [JDT Core 重复方法和类型声明](https://github.com/eclipse-jdt/eclipse.jdt.core/blob/dd2c87485ce2f01b4fc88167f1db701dd6540b35/org.eclipse.jdt.core.tests.model/src/org/eclipse/jdt/core/tests/model/ResolveTests.java#L1723-L2033)。 | JDT 能在非法重复源码里按光标选中某个声明；Archify 的跨文件事实不能据此猜唯一目标。 | 新增同文件重复顶层类型与同签名静态方法回归，分别保持未解析依赖与 ambiguous-binding。 |
| [JDT Core testInterfaceX](https://github.com/eclipse-jdt/eclipse.jdt.core/blob/dd2c87485ce2f01b4fc88167f1db701dd6540b35/org.eclipse.jdt.core.tests.model/src/org/eclipse/jdt/core/tests/model/ResolveTests.java#L2573-L2600) 的受保护继承成员接口。 | 已捕获且完整的父类链能证明唯一的 public/protected 成员类型；implements 中的类型边应指向父类源码。 | 最小用例先红后绿；再验证私有、包内、重复和未知父链不生成目标。Commons Lang 中 59 个原 unknown 引用得到源码目标。 |
| [JDT LS definition](https://github.com/eclipse-jdtls/eclipse.jdt.ls/blob/af3be304735d76d42fae8edf471944d2d6fbc744/org.eclipse.jdt.ls.tests/src/org/eclipse/jdt/ls/core/internal/handlers/NavigateToDefinitionHandlerTest.java#L67-L156) 和 [call hierarchy](https://github.com/eclipse-jdtls/eclipse.jdt.ls/blob/af3be304735d76d42fae8edf471944d2d6fbc744/org.eclipse.jdt.ls.tests/src/org/eclipse/jdt/ls/core/internal/handlers/CallHierarchyHandlerTest.java#L88-L170) 覆盖附带源码、二进制/JDK、匿名类、构造器等。 | 属于当前 captured-source 静态方法模型之外；现有测试已验证这些调用可计入 inventory，但不声称可导航目标。 | 暂不移植行为断言；如后续 Java helper 试验取得增量收益，再用固定项目和查询比较。 |
