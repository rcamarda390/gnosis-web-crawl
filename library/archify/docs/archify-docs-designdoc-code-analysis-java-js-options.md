---
title: "Java 源码提取：JS 开源方案与所需语义"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/designDoc/code-analysis-java-js-options.md
last_reviewed: 2026-11-25
verified_against: "archify@aff5c2b (2026-11-26)"
task: "Use Java 源码提取：JS 开源方案与所需语义."
relates_to:
  - by-subject/archify/docs/archify-docs-designdoc-code-analysis-java-js-options-2.md
---

# Java 源码提取：JS 开源方案与所需语义

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/designDoc/code-analysis-java-js-options.md · Verified against: archify@aff5c2b (2026-11-26) · Last reviewed: 2026-11-25 · Task: Use Java 源码提取：JS 开源方案与所需语义.

调查基线：origin/labs/code-analysis 的 197980b7（2026-11-12）；实验日期：2026-11-13，JDK 绑定对照更新于 2026-11-16。当前修复已迁移到 Labs 457d71b9（2026-11-15）。此文记录 Java 源码分析的库选型，不把编辑器语言服务的能力清单当作 Archify 的功能清单。默认产品仍用 java-parser@3.0.1 的 JavaScript CST 提取器；现有可选 JDK 绑定只补充已捕获源码的方法目标，JDT LS 的运行时接入实验已从本工作树移除。

## 先看产品实际需要什么

| Archify 所需结果 | 当前来源和缺口 | JS 库能直接提供什么 |
| --- | --- | --- |
| 源文件、声明、准确源码范围、函数复杂度 | parse.mjs 和 functions.mjs 已实现；java-parser 对空 record 有一处受控修正，Unicode escape 有明确拒绝边界。 | 语法树和 token 位置；复杂度规则仍由 Archify 定义。 |
| import 与类型依赖 | imports.mjs 用已捕获源码建立保守索引；外部类路径、通配 import、生成源码不能可靠归属。 | 解析 import/type 的语法形状；没有候选库声明提供完整项目类型绑定。 |
| 调用点与可导航目标 | calls.mjs 保留全部可解析方法调用点，只在唯一静态源码候选、限定继承和构建证据下给目标。重载参数类型、动态分派、方法引用等仍未知。 | 解析调用语法；跨文件语义仍需独立证据。 |
| Maven 源码可见性 | projects.mjs 只读捕获的 POM、父 POM、默认属性和直接依赖；不执行 Maven、profile 或插件。 | XML 解析器提供节点；effective POM、编译 source set 与依赖优先级不是普通 XML 解析功能。 |

这也限定了借鉴 [Go PR #1347](https://github.com/tt-a1i/archify/pull/1347) 的方式：固定上游实现和语义依据，按现有 facts 与证据契约挑选需要的行为，用真实输入与回归验证，避免仅因 JDT LS 提供某项 LSP 能力就增加服务器、工作区和逐点请求。JDT 的定义、继承、编译 source set 规则可作为语义参照；JavaScript 解析库主要负责语法层。

## 候选项目

| 项目 | 本轮核对的优点 | 对 Archify 的限制与结论 |
| --- | --- | --- |
| [JHipster java-parser](https://github.com/jhipster/prettier-java/tree/main/packages/java-parser) | 现有依赖；纯 JS、同步 CST/token API，现有提取链和 UTF-16 位置已按它验证。Apache-2.0。 | 不提供跨文件符号绑定。保留为默认语法前端，针对证实的语法缺口处理。 |
| [Tree-sitter Java](https://github.com/tree-sitter/tree-sitter-java) | Node 原生绑定解析快，错误节点与增量解析适合编辑器场景。MIT。 | 原生包增加跨平台构建/分发义务；[WebAssembly 版本](https://github.com/tree-sitter/tree-sitter/blob/master/lib/binding_web/README.md#running-wasm-in-nodejs)可避开原生绑定，但官方指出 Node 中明显更慢。仍没有项目符号绑定；暂不为解析速度替换现有事实提取器。 |
| [java-ast](https://github.com/pascalgn/java-ast) | antlr4ts 生成树和 visitor API 可参考遍历方式。MIT。 | npm 0.4.1 依赖 antlr4ts alpha；实测 malformed 源码从 parse() 返回树并把错误写到 stderr，调用方需另接错误监听。与现有 CST 替换成本大，未发现语义绑定收益。 |
| [java-model](https://github.com/pascalgn/java-model) | 在 java-ast 之上提供多文件类型遍历、限定名和属性 API，可参考类型索引组织。MIT。 | README 没有展示调用点到方法声明的绑定；体量和已验证行为不足以让现有类型索引整体迁移。 |
| [ANTLR Java grammar](https://github.com/antlr/grammars-v4/blob/master/java/java/README.md) + [TypeScript target](https://github.com/antlr/antlr4/blob/dev/doc/typescript-target.md) | 语法可生成 TS parser/visitor；官方仓库给出 Java 语法和测试。 | 是自建语法前端的材料，不是可直接用的 Java 项目解析器；其 README 也明确优化版不完全等同 JLS。当前没有为它重写提取器的收益证据。 |
| [node-pom-parser](https://github.com/intuit/node-pom-parser) | 把 POM XML 转为 JS 对象。MIT。 | 文档的功能是 XML 结构解析，没有父模型合并、profile 与有效依赖求值。不能代替 Archify 当前受限的项目证据模型。 |

“没有完整绑定”只指本次核对的这些项目及其公开 API，不能据此断言 JS 生态中绝对不存在其他实现。[JavaParser + JavaSymbolSolver](https://github.com/javaparser/javaparser/blob/master/doc/readme.md) 是真正提供声明关系的另一个候选，但它运行在 JVM，不属于这轮 JS 库选型。这里保留 java-parser 的结论，只适用于现阶段已证实的小缺口；它不是反对使用 Java 自身做下一阶段语义分析的结论。

## Java 自身的批量分析路线

Java 可直接使用 JDK 的 [Compiler Tree API](https://docs.oracle.com/en/java/javase/25/docs/api/jdk.compiler/module-summary.html)：JavacTask.parse()/analyze() 建立语法树和语义信息，Trees.getElement(TreePath) 与源码位置 API 可把调用映射到声明。另一个与 JDT 更贴近的选择是 [JDT Core ASTParser](https://help.eclipse.org/latest/topic/org.eclipse.jdt.doc.isv/reference/api/org/eclipse/jdt/core/dom/ASTParser.html)：显式给出环境后启用 resolveBinding，并能批量创建 AST。当前已把 JDK 批量 helper 做成可选源码目标增强；固定输入、原 JS 和增强模式的对照在 [JDK 绑定实验](https://github.com/tt-a1i/archify/blob/HEAD/benchmarks/java-binding-probe/README.md)。这里没有比较 JDT Core，也没有启用 JDT LS 协议。

版本成本需要拆开看：JDK 编译器支持的语言版本随运行 JDK 变化，--release 只覆盖当前及有限的既往版本，preview 功能还要求对应版本；JDT Core 则要升级并固定自己的解析器版本。无论选哪一条，绑定质量都依赖实际 source path、classpath、模块路径和目标项目的构建配置。JDT LS 之所以有 Maven/Gradle 支持，是因为它还集成了 M2Eclipse 与 Buildship；单独调用 JDT Core 或 javac 不会自动得到这些项目模型。[javac 文档](https://docs.oracle.com/en/java/javase/25/docs/specs/man/javac.html)还说明可用 -proc:none 禁用注解处理，符合本产品只读分析的约束。
