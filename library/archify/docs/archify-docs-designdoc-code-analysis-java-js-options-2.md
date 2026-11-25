---
title: "Java 源码提取：JS 开源方案与所需语义: 固定源码试跑"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/designDoc/code-analysis-java-js-options.md
last_reviewed: 2026-11-25
verified_against: "archify@aff5c2b (2026-11-26)"
task: "Use Java 源码提取：JS 开源方案与所需语义: 固定源码试跑."
relates_to:
  - by-subject/archify/docs/archify-docs-designdoc-code-analysis-java-js-options.md
  - by-subject/archify/docs/archify-docs-designdoc-code-analysis-java-js-options-3.md
---

# Java 源码提取：JS 开源方案与所需语义

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/designDoc/code-analysis-java-js-options.md · Verified against: archify@aff5c2b (2026-11-26) · Last reviewed: 2026-11-25 · Task: Use Java 源码提取：JS 开源方案与所需语义: 固定源码试跑.

## 固定源码试跑

只计 parse 阶段：同一个 Node 20.20.2 进程预先读取源码、按固定顺序各解析一遍，没有包含 Archify 的 facts/索引/项目证据，也未做重复采样或清缓存。Tree-sitter 0.21.1 + Java grammar 0.23.5 的 Node API 对大文件要显式设置 bufferSize: source.length + 1024；默认值在本次 Commons Lang 的 66 个大文件上抛出 Invalid argument，这属于调用配置，不计作语法失败。

| 固定输入 | java-parser@3.0.1 | Tree-sitter Java | java-ast@0.4.1 |
| --- | --- | --- | --- |
| Spring Petclinic，50 个 .java | 156 ms，0 失败 | 11 ms，0 错误节点 | 401 ms，0 异常 |
| Apache Commons Lang，638 个 .java | 2,289 ms，0 失败 | 461 ms，1 个文件有错误节点 | 12,215 ms，0 异常；stderr 为空 |

Tree-sitter 的一处错误节点位于 ClassUtilsOssFuzzTest.java 的长 Unicode escape fuzz 字符串；它与 java-parser 的成功结果存在差异，但此实验没有核对该源码在目标 JDK 下的编译结论。java-ast 的“0 异常”只表示调用未抛错，不等于 parser 没有恢复过语法错误。速度只说明解析器阶段，不预测整体提取耗时或正确性。

先前的 JDT LS 实验在相同固定项目上对七组 raw facts 做了逐字段对照：Petclinic 约 0.9 秒→5.6 秒，Commons Lang 约 43.8 秒→73.5 秒；它没有带来这两份输入上的事实增量。这个单次实验也不证明 Java 语言服务一般无价值，只说明当前产品范围不值得保留该运行时成本。

## 本轮处理的现有问题

1. Maven 模块的 main 源码可借同模块 src/test/java 的祖先来证明继承 qualifier，进而给出不应存在的调用目标。现在 main→test 的证据被拒绝。
2. 子 POM 用 ${project.groupId} 等属性声明与父 POM 相同的依赖键时，原逻辑先按原始文本合并，展开后可能留下两条路线并让父项获得错误的优先级。现在在有效坐标上再次合并，子项覆盖父项；同一个有效层级内的碰撞保守报未知。[Maven 的依赖机制](https://maven.apache.org/guides/introduction/introduction-to-dependency-mechanism.html#dependency-management)明确当前 POM 的管理项优先于父 POM。
3. 对 hashCode 等 Object 方法名的一律拒绝，是原文档明确写出的覆盖限制，但也会漏掉合法的本类 static hashCode(int) 重载。本轮将这处已确认的覆盖缺口缩小：仍要求唯一、固定实参数量和原有源码证据，但不按名称排除；[JLS 的方法声明规则](https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html)允许不同签名的重载。
4. main 源码直接调用同一 Maven 模块 src/test/java 中唯一的静态方法时，旧的全局类型索引仍给出可导航目标，import/type 依赖也错误指向测试文件。现在只拒绝该 main→test 绑定；test→main 和通过其他模块显式 compile-scope test-jar 引入测试源码的路径保留。main/test 中重复声明的同名类型继续保持歧义。
5. Maven archetype 的 src/main/resources/archetype-resources/pom.xml 原会被当作独立项目和保存导航的构建输入。现在模板 POM 不再仅因其位置成为 Java 模块边界或解析输入；修改未被显式引用的模板不会使无关的已保存调用导航失效。
6. JDT Core testInterfaceX 的已捕获父类有受保护成员接口，子类的 implements 位置原只得到 unknown。现在只有完整继承链中唯一的 public/protected 源码成员类型能落到声明文件；私有、包内、重复声明和不完整继承链仍不猜目标。

这些修复均有公开提取入口的回归用例。迁移到 Labs 457d71b9 并补齐下述 JDT 启发的边界用例后，Java 与相关共享行为的 14 个聚焦及集成测试文件共 147 项，其中 141 项通过、6 项因未配置外部 jscpd 可执行文件而跳过。打包安装检查 8 项通过（官方 Node 22.23.2）；适配器修订从 11 升到 12，以防新旧捕获误作同一 producer 比较。

原基线 197980b7 与修复初版的真实项目 facts 对照：Petclinic（50 文件、1,609 调用）所有检查的原始事实组一致；Commons Lang（638 文件、83,141 调用）只有 calls 改变。具体是 23 个原本因 Object 同名而未知的调用得到本类静态目标，包括 AnnotationUtils.equals(Annotation, Annotation)、ObjectUtils.clone(T) 等不同签名重载；另外 61 个仍无目标，只把原因从一般的 no-local-function-binding 细分为 ambiguous-binding。其余文件、import、符号、函数、项目范围和 unresolved 统计保持一致。

继承成员类型扩展前的 Labs 457d71b9 工作树也重新提取了两份真实源码，并与保存的 JDT LS 试跑 JSON 逐组比对：Petclinic 的 files、imports、symbols、functions、calls、unresolved 全相同；Commons Lang 的这些组中仅 calls 有上述 84 项差异，10,944 条 imports 不变，两份输入均无 parse error。旧 JSON 的 languageScope.jdtls 是试跑元数据，因此项目范围对象不能直接等同比较。这是跨修订快照核对，不将它误写成只针对 main→test 修复的受控前后实验。

## 本轮处理的现有问题 (cont. 1)

针对本轮 archetype marker 修复，还把修复前同一 Labs 工作树留下的两份 JSON 与修复后重新提取结果对比：Petclinic 50 文件、Commons Lang 638 文件的 files、packageMarkers、imports、symbols、functions、calls、unresolved、languageScope 八组均逐字段一致，parse error 均为零。这个对照验证真实项目未受该特殊模板路径规则影响；实际修复收益由 archetype 模板 fixture 的红灯与绿灯提供。

针对继承成员类型扩展，用同一 Labs 工作树的扩展前后 JSON 对照：Petclinic 50 文件的八组 facts 全同；Commons Lang 638 文件的 files、packageMarkers、symbols、functions、calls、languageScope 全同，59 个原 unknown 类型引用变成指向已捕获祖先声明文件的依赖边，18 个原 unknown 的同文件引用不再作为跨文件边，新增 0 条无目标引用，原已解析边无回退。人工抽查 AbstractReflection.AbstractBuilder、AbstractCircuitBreaker.State 等声明与引用；这是对实际增量的证据，不代替完整 classpath 语义验证。
