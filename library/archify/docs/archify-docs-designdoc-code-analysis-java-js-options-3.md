---
title: "Java 源码提取：JS 开源方案与所需语义: 选型与下一步证据"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/designDoc/code-analysis-java-js-options.md
last_reviewed: 2026-11-25
verified_against: "archify@aff5c2b (2026-11-26)"
task: "Use Java 源码提取：JS 开源方案与所需语义: 选型与下一步证据."
relates_to:
  - by-subject/archify/docs/archify-docs-designdoc-code-analysis-java-js-options.md
  - by-subject/archify/docs/archify-docs-designdoc-code-analysis-java-js-options-2.md
  - by-subject/archify/docs/archify-docs-designdoc-code-analysis-java-js-options-4.md
---

# Java 源码提取：JS 开源方案与所需语义

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/designDoc/code-analysis-java-js-options.md · Verified against: archify@aff5c2b (2026-11-26) · Last reviewed: 2026-11-25 · Task: Use Java 源码提取：JS 开源方案与所需语义: 选型与下一步证据.

## 选型与下一步证据

[#1347 的维护者结论](https://github.com/tt-a1i/archify/pull/1347#issuecomment-6859076080)将有直接收益、无需新工具链的 Go 修复经 [#1354](https://github.com/tt-a1i/archify/pull/1354) 合入 Labs；完整 loader 因现有证据仅显示持平，尚不足以抵偿 SDK 门槛、下载和维护成本而暂缓。这是价值与成本的取舍，并非否定使用语言自身做分析。对应地，Java 先交付本轮已复现的源码可见性、Maven 依赖优先级、继承成员类型和静态调用覆盖修复；不把 JDT LS 实验并入这组改动。

默认修复继续使用 java-parser。可选 JDK 增强已在 [固定绑定实验](https://github.com/tt-a1i/archify/blob/HEAD/benchmarks/java-binding-probe/README.md) 中核对：Commons Lang 的 9,922 个两边同位置调用中，JDK 对 5,135 个给出项目内源码声明；上游 Labs 基线已给 1,334 个，候选版默认 JS 修复后给 1,357 个，增强模式再补齐剩余 3,778 个。全部已知目标与 JDK 的文件、声明行和列均无冲突。受控双模块 Maven fixture 的两条实例调用也得到源码目标，但它不是实际多模块项目。移除 fixture 的直接依赖后，独立 JDK oracle 仍可绑定全部调用；增强模式的项目证据检查撤销候选版 JS 的两条跨模块静态目标，说明语义绑定和 Maven 可见性必须分别证明。

下一阶段需用固定的真实多模块及外部依赖项目量化可选模式的可用率、误绑定、解析失败、完整 facts 差异、整体耗时、包体、版本及离线成本。增强路径已经按 captured source set 与直接依赖分组、在写入目标时再核验构建证据；没有证据的跨模块静态候选也会撤销。只有跨更多项目的重复收益足以抵偿兼容和分发成本时，才考虑默认启用或扩展 classpath。Tree-sitter 值得在解析器本身成为瓶颈或 java-parser 出现无法受控处理的语法缺口时重新评估；其解析速度本身还不足以触发替换。

本次没有验证 Gradle、完整 Maven effective model、JPMS、外部依赖类型、生成源码、构造器或虚调用分派。这些能力仍按 [Java 产品边界](https://github.com/tt-a1i/archify/blob/HEAD/archify/modules/code-analysis/docs/JAVA.md) 标为未知，不以这份解析器试跑宣称修复。

## 上游测试对照（2026-11-16）

以 [JDT LS af3be304](https://github.com/eclipse-jdtls/eclipse.jdt.ls/tree/af3be304735d76d42fae8edf471944d2d6fbc744) 与 [JDT Core dd2c874](https://github.com/eclipse-jdt/eclipse.jdt.core/tree/dd2c87485ce2f01b4fc88167f1db701dd6540b35) 的固定提交为参照，按 Archify 已承诺的源码导航边界取舍，不照搬语言服务器的全套测试。

逐项记录见 [JDT LS 91 个启用测试清单](by-subject/archify/docs/archify-docs-designdoc-code-analysis-java-jdt-test-alignment.md)与 [JDT Core 173 个测试清单](by-subject/archify/docs/archify-docs-designdoc-code-analysis-java-jdt-core-alignment.md)；下表保留直接影响这次实现的对照结论。

## 上游测试对照（2026-11-16） (cont. 1)

| 上游用例 | 对当前契约的判断 | 本工作树的保护 |
| --- | --- | --- |
| [JDT LS MavenClasspathTest.testMain/testTest](https://github.com/eclipse-jdtls/eclipse.jdt.ls/blob/af3be304735d76d42fae8edf471944d2d6fbc744/org.eclipse.jdt.ls.tests/src/org/eclipse/jdt/ls/core/internal/managers/MavenClasspathTest.java#L58-L84) 将 test 依赖隔离在测试源码 classpath。 | 这是我们 Maven 直接依赖路由和同模块 main/test 源码可见性的实际边界；旧用例把测试父类和目标依赖混在一起，不能单独识别 scope 错误。 | 新增同一目标在 test/runtime scope 下的 main/test 调用者矩阵；再用公开提取入口覆盖同模块 main→test 的调用与类型依赖、重复声明、test→main，以及跨模块 compile-scope test-jar 正例。 |
| [JDT LS 同名 artifact 与重复坐标用例](https://github.com/eclipse-jdtls/eclipse.jdt.ls/blob/af3be304735d76d42fae8edf471944d2d6fbc744/org.eclipse.jdt.ls.tests/src/org/eclipse/jdt/ls/core/internal/managers/MavenProjectImporterTest.java#L529-L555)。 | 完整坐标应区分同名模块；重复 reactor 坐标不能证明唯一源码目标。Archify 的结果是保守拒绝导航，不模拟 JDT 的项目导入 UI。 | 新增同 artifactId、不同 groupId 的正例和重复 GAV 的拒绝例；取消唯一性检查时回归失败。 |
| [JDT LS 对 archetype 内层 POM 的更新保护](https://github.com/eclipse-jdtls/eclipse.jdt.ls/blob/af3be304735d76d42fae8edf471944d2d6fbc744/org.eclipse.jdt.ls.tests/src/org/eclipse/jdt/ls/core/internal/managers/MavenBuildSupportTest.java#L130-L156)。 | 内层模板不是构建模块。旧实现会把它列入 languageScope.projects/metadata，模板变化还会让已保存的调用失效。 | 新增红灯复现后在 Java 捕获入口过滤该模板 marker；公开输出验证不生成项目、元数据或失效导航。 |
| [JDT LS 无效项目隔离](https://github.com/eclipse-jdtls/eclipse.jdt.ls/blob/af3be304735d76d42fae8edf471944d2d6fbc744/org.eclipse.jdt.ls.tests/src/org/eclipse/jdt/ls/core/internal/managers/MavenBuildSupportTest.java#L109-L129) 与 [MavenProjectImporterTest.testInvalidProject](https://github.com/eclipse-jdtls/eclipse.jdt.ls/blob/af3be304735d76d42fae8edf471944d2d6fbc744/org.eclipse.jdt.ls.tests/src/org/eclipse/jdt/ls/core/internal/managers/MavenProjectImporterTest.java#L587-L605)。 | 无效兄弟 POM 应被记录为不可用，而不抹去其他已证明的直接项目路由。 | 新增公开提取入口回归；无效 POM 进入 unknowns，有效模块的调用目标保留。 |
