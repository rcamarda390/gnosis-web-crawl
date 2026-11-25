---
title: "Managing Java Projects in VS Code: Lightweight Mode"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/java/java-project.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Managing Java Projects in VS Code: Lightweight Mode."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-java-java-project.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-java-java-project-2.md
---

# Managing Java Projects in VS Code

> Source: https://code.visualstudio.com/docs/java/java-project.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Managing Java Projects in VS Code: Lightweight Mode.

## Lightweight Mode

VS Code for Java supports two modes, lightweight and standard. With lightweight mode, only source files and JDK are resolved by the language server; with standard mode, imported dependencies are resolved and the project is built by the language server. Lightweight mode works best when you need a quick-start and lightweight environment to work with your source files, for example, reading source code, navigating among source code and JDK, viewing outline and Javadoc, and detecting and fixing syntax errors. Also, code completion is supported within the scope of source files and JDK.

Lightweight mode doesn't resolve imported dependencies nor build the project, so it does not support running, debugging, refactoring, linting, or detecting semantic errors. For these features to be available, you need to switch your workspace from lightweight mode to standard mode.

You can control which mode to launch with by configuring java.server.launchMode with the options below:

- Hybrid (default) - Firstly, a workspace is opened with lightweight mode. You will be asked whether to switch to standard mode if your workspace contains unresolved Java projects. If you choose Later, it will stay in lightweight mode. You can click the language status item on the Status bar to manually switch to standard mode.
- Standard - A workspace is opened with standard mode.
- LightWeight - A workspace is opened with lightweight mode. You can click the language status item on the Status bar to manually switch to standard mode.

The language status item indicates which mode the current workspace is in using different icons.

<div id="codicon-listing">

- <i class="codicon codicon-bracket-dot"></i> - workspace opened with lightweight mode.
- <i class="codicon codicon-sync"></i> - workspace in the process of being opened with standard mode.
- <i class="codicon codicon-symbol-namespace"></i> - workspace opened with standard mode.

</div>

Clicking the language status item switches to standard mode.

## Lightweight Mode (cont. 1)

Switch to Standard

## Build Status

When you edit Java source code in Visual Studio Code, the Java language server is building your workspace to provide you with the necessary language features. You can see the detailed build task status and watch what is happening behind the scene by clicking the language status item in the Status bar. You can also select the check details link when a notification shows the language server is opening Java projects to see the build task status.

<video src="images/java-project/java.build.status.mp4" autoplay loop muted playsinline controls title="Build status for the Java project">
</video>

### Additional resources

There are several Visual Studio Code extensions to support different build systems for Java. Below are extensions for several popular build systems.

- [Maven for Java](https://marketplace.visualstudio.com/items?itemName=vscjava.vscode-maven)
- [Gradle for Java](https://marketplace.visualstudio.com/items?itemName=vscjava.vscode-gradle)
- [Bazel for Java](https://marketplace.visualstudio.com/items?itemName=sfdc.bazel-vscode-java) ([Bazel](https://marketplace.visualstudio.com/items?itemName=BazelBuild.vscode-bazel) is for BUILD files, without Java integration))

If you run into any problems when using the features above, you can contact us by filing an [issue](https://github.com/microsoft/vscode-java-pack/issues).

## Next steps

Read on to find out more about:

- [Java editing](by-subject/vscode-docs/docs/vscode-docs-docs-java-java-editing.md) - Explore the editing features for Java in VS Code.
- [Java debugging](by-subject/vscode-docs/docs/vscode-docs-docs-java-java-debugging.md) - Find out how to debug your Java project with VS Code.
- [Java testing](by-subject/vscode-docs/docs/vscode-docs-docs-java-java-testing.md) - Use VS Code for your JUnit and TestNG cases.
- [Java extensions](by-subject/vscode-docs/docs/vscode-docs-docs-java-extensions.md) - Learn about more useful Java extensions for VS Code.
