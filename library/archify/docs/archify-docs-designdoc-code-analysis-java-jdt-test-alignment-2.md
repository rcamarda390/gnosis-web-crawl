---
title: "Java 源码提取与 JDT 测试逐项对照: Maven 项目与 classpath (cont. 2)"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/designDoc/code-analysis-java-jdt-test-alignment.md
last_reviewed: 2026-11-25
verified_against: "archify@aff5c2b (2026-11-26)"
task: "Use Java 源码提取与 JDT 测试逐项对照: Maven 项目与 classpath (cont. 2)."
relates_to:
  - by-subject/archify/docs/archify-docs-designdoc-code-analysis-java-jdt-test-alignment.md
  - by-subject/archify/docs/archify-docs-designdoc-code-analysis-java-jdt-test-alignment-3.md
---

# Java 源码提取与 JDT 测试逐项对照

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/designDoc/code-analysis-java-jdt-test-alignment.md · Verified against: archify@aff5c2b (2026-11-26) · Last reviewed: 2026-11-25 · Task: Use Java 源码提取与 JDT 测试逐项对照: Maven 项目与 classpath (cont. 2).

## Maven 项目与 classpath (cont. 2)

| 上游测试 | 断言与本地对齐结果 |
| --- | --- |
| testJava26Project | Java 26 语言级及 preview 配置；界外，同上。 |
| testJava27Project | Java 27 语言级及 preview 配置；界外，同上。 |
| testAnnotationProcessing | 运行处理器并生成源码；界外，Archify 明确不执行项目代码或注解处理器。 |
| avoidImportDuplicatedProjects | Maven 与 Eclipse 双构建工具不重复导入；界外，无 Eclipse 项目导入。 |
| avoidImportDuplicatedProjects2 | 已导入双构建工具项目不重复导入；界外，同上。 |
| testNullAnalysisDisabled | 编译器空值诊断选项；界外，无编译诊断。 |
| testImportModulesWithSameArtifactId | 不同 groupId 的同名 artifact 是不同项目；本地直接路由正例。 |
| testDuplicateGroupIdArtifactId | 重复 GAV 不得到唯一项目；本地调用标为 unresolved，拒绝导航。 |
| testImportWithProjectNameTemplate | 同 groupId/artifactId、不同 version 的项目能分别命名；本地按完整 GAV 区分直接路由，UI 命名模板界外。 |
| testImportWithProjectNameTemplateByFolder | 按目录应用 Eclipse 项目名模板；界外。 |
| testInvalidProject | 无效项目不妨碍有效模块；本地无效兄弟 POM 进入 unknowns，有效直接路由保留。 |
| MavenBuildSupportTest.testUpdate | 手动更新 POM 后重建并刷新诊断；本地以捕获快照与 POM freshness 对应，后台编译界外。 |
| testCompileWithErrorProne | 非标准编译器插件可编译；界外，不运行 Maven 插件。 |
| testCompileWithEclipse | 非标准编译器插件可编译；界外，同上。 |
| testCompileWithEclipseTychoJdt | 非标准编译器插件可编译；界外，同上。 |
| testInvalidProjects | 无效模块不扩散为有效项目；本地无效兄弟 POM 隔离回归。 |
| testMultipleProjects | reactor 中的多个真实模块可枚举；本地显式 modules、唯一完整坐标和直接依赖构成路由。 |
| testIgnoreInnerPomChanges | archetype 模板 POM 不触发项目更新；先复现它被误列项目/输入，再过滤 marker 并验证模板修改不使保存导航失效。 |
| testBuildHelperSupport | build-helper 插件添加源码目录；当前只承认常规 main/test 布局，新目录不授予跨项目路由；插件执行界外。 |
| testDownloadSources | 获取二进制依赖附带源码；界外，Archify 不解析远端 artifact。 |
| testDownloadSourcesWhenSHA1SearchFails | SHA1 查询失败时仍可下载源码；界外，同上。 |
| testUpdateSnapshots | 更新 SNAPSHOT 后刷新工作区 classpath；界外，无依赖下载或后台 classpath。 |
| testBatchImport | 批量导入工作区项目；界外，无工作区导入过程。 |

Maven 组的 54 个测试方法均在表中。

## 定义、类型定义、引用与调用层级

来源：[NavigateToDefinitionHandlerTest](https://github.com/eclipse-jdtls/eclipse.jdt.ls/blob/af3be304735d76d42fae8edf471944d2d6fbc744/org.eclipse.jdt.ls.tests/src/org/eclipse/jdt/ls/core/internal/handlers/NavigateToDefinitionHandlerTest.java)、[NavigateToTypeDefinitionHandlerTest](https://github.com/eclipse-jdtls/eclipse.jdt.ls/blob/af3be304735d76d42fae8edf471944d2d6fbc744/org.eclipse.jdt.ls.tests/src/org/eclipse/jdt/ls/core/internal/handlers/NavigateToTypeDefinitionHandlerTest.java)、[ReferencesHandlerTest](https://github.com/eclipse-jdtls/eclipse.jdt.ls/blob/af3be304735d76d42fae8edf471944d2d6fbc744/org.eclipse.jdt.ls.tests/src/org/eclipse/jdt/ls/core/internal/handlers/ReferencesHandlerTest.java)、[CallHierarchyHandlerTest](https://github.com/eclipse-jdtls/eclipse.jdt.ls/blob/af3be304735d76d42fae8edf471944d2d6fbc744/org.eclipse.jdt.ls.tests/src/org/eclipse/jdt/ls/core/internal/handlers/CallHierarchyHandlerTest.java)。本组 37 个启用的 @Test；被注释掉的两个递归测试不计入。
