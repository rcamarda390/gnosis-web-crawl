---
title: "Java 源码提取与 JDT 测试逐项对照: 定义、类型定义、引用与调用层级 (cont. 1)"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/designDoc/code-analysis-java-jdt-test-alignment.md
last_reviewed: 2026-11-25
verified_against: "archify@aff5c2b (2026-11-26)"
task: "Use Java 源码提取与 JDT 测试逐项对照: 定义、类型定义、引用与调用层级 (cont. 1)."
relates_to:
  - by-subject/archify/docs/archify-docs-designdoc-code-analysis-java-jdt-test-alignment.md
  - by-subject/archify/docs/archify-docs-designdoc-code-analysis-java-jdt-test-alignment-2.md
---

# Java 源码提取与 JDT 测试逐项对照

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/designDoc/code-analysis-java-jdt-test-alignment.md · Verified against: archify@aff5c2b (2026-11-26) · Last reviewed: 2026-11-25 · Task: Use Java 源码提取与 JDT 测试逐项对照: 定义、类型定义、引用与调用层级 (cont. 1).

## 定义、类型定义、引用与调用层级 (cont. 1)

| 上游测试 | 断言与本地对齐结果 |
| --- | --- |
| NavigateToDefinitionHandlerTest.testGetEmptyDefinition | 不存在的文档位置返回空定义；界外，无任意光标位置的 LSP 查询。 |
| testAttachedSource | 二进制依赖的附带源码可导航；界外，只读捕获的 .java。 |
| testNoClassContentSupport | 客户端不支持 class-file 内容时不给二进制定义；界外，无客户端协议。 |
| testDisassembledSource | 反编译 JDK class-file 后给位置；界外，无反编译。 |
| testSourceVersion | 二进制 class-file 的源码版本位置；界外。 |
| testMethodInAnonymousClass | 二进制匿名类方法导航；界外，当前仅计入匿名类调用点而不给其目标。 |
| testMethodInAnonymousClass2 | 另一种二进制匿名类方法导航；界外，同上。 |
| testJdkClasses | JDK/二进制 class-file 定义；界外，无 JDK 类路径。 |
| testKotlin | 从 Java class-file 导航至 Kotlin 源；界外，当前 Java 源码提取不跨语言绑定。 |
| testBreakContinue | 光标处的 break/continue 跳转至标签；界外，facts 不含控制流标签定义。 |
| NavigateToTypeDefinitionHandlerTest.testGetEmptyDefinition | 不存在文档的类型定义请求返回空；界外，无 LSP 位置查询。 |
| testAttachedSource | 附带源码的类型定义；界外，无二进制依赖源码。 |
| testLocalVariable | 在 class-file 的局部变量位置找声明类型；界外，无变量符号绑定。 |
| testDisassembledSource | 在反编译 class-file 上找类型；界外。 |
| testClassField | 在 class-file 字段位置找类型；界外，无字段符号绑定。 |
| testExternalClassField | 外部字段声明类型；界外，同上。 |
| testNoClassContentSupport | 客户端不支持 class-file 时不给类型位置；界外。 |
| ReferencesHandlerTest.testEmpty | 无文档返回空引用；界外，无任意位置引用 API。 |
| testReference | 从源文件找另一个源文件的引用；当前只对唯一静态方法目标提供已知调用引用，通用符号引用界外。 |
| testIncludeAccessors | 偏好设置改变字段访问器引用数量；界外，无属性/访问器符号模型。 |
| testEnumInClassFile | 从二进制枚举搜索源与二进制引用；界外。 |
| testProjectOnlySearchScope | LSP 选择项目级搜索范围；界外，Archify 的捕获根与配置决定范围。 |
| testPotentialMatch | 潜在但不确定的搜索匹配不作真实引用；本地同参数量重载、重复类型和无构建证据的调用保留 unresolved，不进入已知引用。 |
| testDeclarationInReferences | LSP 可选择将声明自身列入引用结果；界外，已知引用只列调用点，定义单列。 |
| testReferencesInJRE | 搜索 JRE class-file 中的引用；界外。 |
| CallHierarchyHandlerTest.prepareCallHierarchy_noItemAtLocation | 无符号的光标位置不准备层级；界外，无 LSP 光标选择。 |
| prepareCallHierarchy | 字段可作为层级项；界外，调用 facts 不提供字段层级。 |
| prepareCallHierarchy_src_enclosing | 构造器区域定位外围项；界外，当前不绑定构造器调用。 |
| incomingCalls_src | 源码实例方法的构造器与方法调用者；界外，当前已知目标限于静态方法。 |
| testSelectionRange | 同一调用者到同一目标的两个源码范围均保留；本地配对引用测试在同一行验证两条不同位置的调用均可导航。LSP 的声明选择范围界外。 |

## 定义、类型定义、引用与调用层级 (cont. 2)

| 上游测试 | 断言与本地对齐结果 |
| --- | --- |
| outgoingCalls_src | 源码实例调用、构造器与 JDK 方法目标；界外，当前只列调用点 inventory。 |
| incomingCalls_maven | 附带源码的 jar 类型及构造器来电；界外，无二进制源码。 |
| outgoing_jar | jar 内源码方法的出向调用；界外。 |
| incomingCalls_projectOnly | 只在当前项目搜索 jar 方法调用者；界外，无 LSP 搜索范围。 |
| incomingCalls_searchScopeChanged | 动态切换搜索范围后结果变化；界外，无编辑器会话状态。 |
| incomingCalls_OnInterfaceMethod | 接口方法的层级返回零来电；界外，当前不绑定接口分派。 |
| incomingCalls_OnInterfaceMethodReturnType | 在接口方法返回类型处选择类型及其调用者；界外，无位置查询。 |

这 37 项已逐一判定。JDT 的 definition/references 是按工作区位置查询，Archify 则批量产生源码事实；相同的“可导航”字样不足以让二进制、光标选择或动态分派成为现有 facts 的隐含承诺。

JDT Core 的 173 个解析与 code-select 测试列在[逐项清单](by-subject/archify/docs/archify-docs-designdoc-code-analysis-java-jdt-core-alignment.md)。其中字段、局部变量、构造器、二进制源码和工作副本光标行为没有当前 facts 输出；源码类型位置、导入、歧义、继承成员类型与失效路径已在本工作树核对。改变 token 边界的 Unicode 转义标识符仍需独立的偏移证据。
